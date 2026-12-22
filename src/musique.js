'use strict';

// Moteur musical (Web Audio) : batterie, basse, accords, arpège et mélodie sont
// synthétisés en direct à partir des banques (data/banques-musicales.js).
// L’arrangement suit le jeu : plus l’allure, la série et la difficulté montent,
// plus les couches s’empilent ; un palier de difficulté franchi déclenche une
// montée puis un drop de huit mesures. Les mélodies écrites changent toutes les
// quatre mesures et reviennent en variantes (réponse transposée, rétrograde, octave).

const hz = (midi) => 440 * 2 ** ((midi - 69) / 12);
const scaleNote = (bank, degree) =>
  bank.key + bank.scale[((degree % 7) + 7) % 7] + 12 * Math.floor(degree / 7);
const isNote = (char) => /[0-9a-ez]/.test(char);
const stepDegree = (char) => (char === 'z' ? -1 : parseInt(char, 36));
const compactPattern = (text) => text.replace(/ /g, '');
function melodyVariant(text, variant) {
  const steps = [...compactPattern(text)];
  if (variant === 1)
    return steps.map((char, i) => (i >= 16 && isNote(char) ? (stepDegree(char) + 2).toString(36) : char));
  if (variant === 2) {
    const first = steps.slice(0, 16);
    const notes = first.filter(isNote).reverse();
    let k = 0;
    return [...first.map((char) => (isNote(char) ? notes[k++] : char)), ...steps.slice(16)];
  }
  return steps;
}
// Nombre de pas tenus après une note (« - »), dans un motif circulaire.
function heldSteps(pattern, index) {
  let held = 0;
  while (held < pattern.length - 1 && pattern[(index + held + 1) % pattern.length] === '-') held++;
  return held;
}
function prepareBank(bank) {
  if (bank.compiled) return bank.compiled;
  bank.compiled = {
    kick: compactPattern(bank.kick),
    snare: compactPattern(bank.snare),
    hat: compactPattern(bank.hat),
    bass: compactPattern(bank.bass.pattern),
    melodies: bank.melodies.map((melody) => [0, 1, 2].map((variant) => melodyVariant(melody, variant))),
  };
  return bank.compiled;
}

class SprintMusic {
  constructor(audio) {
    this.audio = audio;
    this.bus = audio.createGain();
    this.bus.gain.value = 0.62;
    const compressor = audio.createDynamicsCompressor();
    compressor.threshold.value = -16;
    compressor.ratio.value = 5;
    // Limiteur final : aucune pointe au-delà de 0 dBFS, même au drop.
    const limiter = audio.createDynamicsCompressor();
    limiter.threshold.value = -2;
    limiter.knee.value = 0;
    limiter.ratio.value = 20;
    limiter.attack.value = 0.002;
    limiter.release.value = 0.12;
    this.bus.connect(compressor).connect(limiter).connect(audio.destination);
    // La pompe baisse basse, accords et mélodie à chaque grosse caisse.
    this.pump = audio.createGain();
    this.pump.connect(this.bus);
    this.channels = {};
    for (const [name, volume, pumped] of [
      ['drums', 0.88, false],
      ['bass', 0.84, true],
      ['lead', 0.69, true],
      ['pad', 0.32, true],
      ['fx', 0.64, false],
    ]) {
      const channel = audio.createGain();
      channel.gain.value = volume;
      channel.connect(pumped ? this.pump : this.bus);
      this.channels[name] = channel;
    }
    // Écho rythmé (trois doubles croches) pour la mélodie et l’arpège.
    this.echoSend = audio.createGain();
    this.echoSend.gain.value = 0.2;
    this.echo = audio.createDelay(1.5);
    this.echo.delayTime.value = 0.3;
    const feedback = audio.createGain();
    feedback.gain.value = 0.34;
    const damp = audio.createBiquadFilter();
    damp.frequency.value = 2800;
    this.echoSend.connect(this.echo).connect(damp).connect(feedback).connect(this.echo);
    damp.connect(this.pump);
    this.padVoices = new Map();
    this.upperVoice = null;
    this.noise = audio.createBuffer(1, Math.ceil(audio.sampleRate * 1.1), audio.sampleRate);
    const data = this.noise.getChannelData(0);
    for (let i = 0; i < data.length; i++) data[i] = Math.random() * 2 - 1;
    this.pulseWaves = {};
    this.drive = audio.createWaveShaper();
    const curve = new Float32Array(1024);
    for (let i = 0; i < curve.length; i++) {
      const x = (i / (curve.length - 1)) * 2 - 1;
      curve[i] = Math.tanh(x * 4.5);
    }
    this.drive.curve = curve;
    const driveLevel = audio.createGain();
    driveLevel.gain.value = 0.34;
    this.drive.connect(driveLevel).connect(this.channels.drums);
    this.resetArrangement();
  }
  resetArrangement() {
    this.releasePad();
    this.theme = null;
    this.tier = 0;
    this.buildBar = null;
    this.dropBar = null;
    this.peakLevel = null;
    this.resultQueue = null;
    this.harmony = null;
    this.bankId = null;
  }
  // Onde carrée à rapport cyclique réglable, pour les sons de console 8 bits.
  pulseWave(duty) {
    if (!this.pulseWaves[duty]) {
      const size = 48;
      const real = new Float32Array(size);
      const imag = new Float32Array(size);
      for (let n = 1; n < size; n++) {
        real[n] = Math.sin(2 * Math.PI * n * duty) / (n * Math.PI);
        imag[n] = (1 - Math.cos(2 * Math.PI * n * duty)) / (n * Math.PI);
      }
      this.pulseWaves[duty] = this.audio.createPeriodicWave(real, imag);
    }
    return this.pulseWaves[duty];
  }
  // Voix générique : un ou plusieurs oscillateurs, filtre passe-bas (avec
  // enveloppe facultative), enveloppe de volume, envoi facultatif vers l’écho.
  tone({ midi, t, duration, volume, waves = ['sawtooth'], detune = [0], cutoff = 2600, cutoffEnd = cutoff, q = 0.8, attack = 0.008, channel = 'lead', slide = midi, echo = false, sustain = 0 }) {
    const audio = this.audio;
    const filter = audio.createBiquadFilter();
    const gain = audio.createGain();
    filter.Q.value = q;
    filter.frequency.setValueAtTime(cutoff, t);
    if (cutoffEnd !== cutoff) filter.frequency.exponentialRampToValueAtTime(Math.max(60, cutoffEnd), t + duration * 0.85);
    gain.gain.setValueAtTime(0.0001, t);
    gain.gain.exponentialRampToValueAtTime(volume, t + Math.min(duration * 0.5, attack));
    if (sustain > 0) gain.gain.setValueAtTime(volume, t + duration * sustain);
    gain.gain.exponentialRampToValueAtTime(0.0001, t + duration);
    filter.connect(gain).connect(this.channels[channel]);
    if (echo) gain.connect(this.echoSend);
    waves.forEach((wave, index) => {
      const osc = audio.createOscillator();
      if (wave.startsWith('pulse')) osc.setPeriodicWave(this.pulseWave(Number(wave.slice(5)) / 100));
      else osc.type = wave;
      osc.frequency.setValueAtTime(hz(midi), t);
      if (slide !== midi) osc.frequency.exponentialRampToValueAtTime(hz(slide), t + duration * 0.64);
      osc.detune.value = detune[index % detune.length];
      osc.connect(filter);
      osc.start(t);
      osc.stop(t + duration + 0.02);
    });
    return { filter, gain };
  }
  // Ancienne signature, gardée pour les effets sonores des réponses.
  voice(midi, duration, volume, wave, t, cutoff = 2700, slide = midi, attack = 0.012, duck = 0, sustain = 0, channel = 'lead') {
    this.tone({ midi, t, duration, volume, waves: [wave], cutoff, slide, attack: attack + duck, sustain, channel });
  }
  // Timbres des banques. « volume » est le niveau d’une note isolée.
  synth(kind, midi, t, duration, volume, channel = 'lead', bright = 5000, echo = false) {
    switch (kind) {
      case 'supersaw':
        return this.tone({ midi, t, duration, volume: volume * 0.55, waves: ['sawtooth', 'sawtooth', 'sawtooth'], detune: [-16, 0, 15], cutoff: bright, channel, echo });
      case 'saw':
        return this.tone({ midi, t, duration, volume, cutoff: bright * 0.5, channel, echo });
      case 'square':
        return this.tone({ midi, t, duration, volume: volume * 0.8, waves: ['square'], cutoff: bright * 0.55, channel, echo });
      case 'chip':
        return this.tone({ midi, t, duration, volume: volume * 0.7, waves: ['pulse25'], cutoff: 12000, attack: 0.002, channel, echo });
      case 'triangle':
        return this.tone({ midi, t, duration, volume: volume * 1.3, waves: ['triangle'], cutoff: 6000, channel, echo });
      case 'pluck':
        return this.tone({ midi, t, duration: Math.min(duration, 0.4), volume, cutoff: bright, cutoffEnd: 320, attack: 0.003, channel, echo });
      case 'bell':
        return this.bell(midi, t, duration, volume, channel, echo);
      case 'piano':
        return this.piano(midi, t, duration, volume, channel, echo);
      case 'reese':
        return this.tone({ midi, t, duration, volume: volume * 0.7, waves: ['sawtooth', 'sawtooth'], detune: [-19, 19], cutoff: 620, q: 2.5, attack: 0.012, channel });
      case 'sub':
        return this.tone({ midi, t, duration, volume: volume * 1.4, waves: ['sine'], cutoff: 900, attack: 0.01, channel });
      default:
        return this.tone({ midi, t, duration, volume, cutoff: bright * 0.4, channel, echo });
    }
  }
  // Cloche FM : un modulateur au rapport 3,5 dont l’indice décroît vite.
  bell(midi, t, duration, volume, channel, echo) {
    const audio = this.audio;
    const carrier = audio.createOscillator();
    const modulator = audio.createOscillator();
    const depth = audio.createGain();
    const gain = audio.createGain();
    const f = hz(midi);
    carrier.frequency.value = f;
    modulator.frequency.value = f * 3.5;
    depth.gain.setValueAtTime(f * 2.4, t);
    depth.gain.exponentialRampToValueAtTime(f * 0.05, t + 0.45);
    gain.gain.setValueAtTime(0.0001, t);
    gain.gain.exponentialRampToValueAtTime(volume * 1.2, t + 0.004);
    gain.gain.exponentialRampToValueAtTime(0.0001, t + duration + 0.35);
    modulator.connect(depth).connect(carrier.frequency);
    carrier.connect(gain).connect(this.channels[channel]);
    if (echo) gain.connect(this.echoSend);
    for (const osc of [carrier, modulator]) {
      osc.start(t);
      osc.stop(t + duration + 0.4);
    }
  }
  // Piano : deux cordes légèrement désaccordées, attaque marteau, extinction longue.
  piano(midi, t, duration, volume, channel, echo) {
    const ring = Math.max(0.6, Math.min(2.4, duration * 2 + 0.5)) * (midi < 48 ? 1.4 : 1);
    this.tone({ midi, t, duration: ring, volume: volume * 0.9, waves: ['triangle', 'triangle', 'sine'], detune: [-4, 4, 1200], cutoff: 4200, cutoffEnd: 900, attack: 0.003, channel, echo });
    this.hit(t, 2400, 0.03, volume * 0.25, 0.001, 2400, channel === 'bass' ? 'bass' : 'fx');
  }
  // Basse « wobble » : filtre résonant modulé par un LFO calé sur le tempo.
  wobble(midi, t, duration, volume, rate) {
    const { filter } = this.tone({ midi, t, duration, volume: volume * 0.75, waves: ['sawtooth', 'square'], detune: [0, -1200], cutoff: 520, q: 9, attack: 0.01, channel: 'bass' });
    const lfo = this.audio.createOscillator();
    const amount = this.audio.createGain();
    lfo.frequency.value = rate;
    amount.gain.value = 1300;
    lfo.connect(amount).connect(filter.frequency);
    lfo.start(t);
    lfo.stop(t + duration + 0.02);
  }
  hit(t, cutoff, duration, volume, rise = 0.006, endCutoff = cutoff, channel = 'drums') {
    const audio = this.audio;
    const source = audio.createBufferSource(),
      tone = audio.createBiquadFilter(),
      gain = audio.createGain();
    source.buffer = this.noise;
    tone.type = 'highpass';
    tone.frequency.setValueAtTime(cutoff, t);
    if (endCutoff !== cutoff)
      tone.frequency.exponentialRampToValueAtTime(endCutoff, t + duration * 0.9);
    gain.gain.setValueAtTime(0.0001, t);
    gain.gain.exponentialRampToValueAtTime(volume, t + rise);
    gain.gain.exponentialRampToValueAtTime(0.0001, t + duration);
    source.connect(tone).connect(gain).connect(this.channels[channel]);
    source.start(t);
    source.stop(t + duration);
  }
  kick(t, volume, hard = false) {
    const audio = this.audio;
    const osc = audio.createOscillator();
    const gain = audio.createGain();
    osc.type = 'sine';
    osc.frequency.setValueAtTime(hard ? 230 : 165, t);
    osc.frequency.exponentialRampToValueAtTime(hard ? 54 : 46, t + (hard ? 0.06 : 0.1));
    gain.gain.setValueAtTime(0.0001, t);
    gain.gain.exponentialRampToValueAtTime(volume, t + 0.003);
    gain.gain.exponentialRampToValueAtTime(0.0001, t + (hard ? 0.42 : 0.3));
    osc.connect(gain).connect(hard ? this.drive : this.channels.drums);
    osc.start(t);
    osc.stop(t + 0.45);
    this.hit(t, 2600, 0.014, volume * 0.22, 0.001);
  }
  snare(t, volume) {
    this.hit(t, 1300, 0.17, volume);
    this.tone({ midi: 54, slide: 47, t, duration: 0.1, volume: volume * 0.8, waves: ['triangle'], cutoff: 3000, attack: 0.002, channel: 'drums' });
  }
  clap(t, volume) {
    for (let i = 0; i < 3; i++) this.hit(t + i * 0.011, 1100, 0.03, volume * 0.7, 0.001);
    this.hit(t + 0.033, 1100, 0.16, volume * 0.6, 0.002);
  }
  riser(t, duration) {
    const audio = this.audio;
    const source = audio.createBufferSource();
    const filter = audio.createBiquadFilter();
    const gain = audio.createGain();
    source.buffer = this.noise;
    source.loop = true;
    filter.type = 'bandpass';
    filter.Q.value = 3;
    filter.frequency.setValueAtTime(350, t);
    filter.frequency.exponentialRampToValueAtTime(7500, t + duration);
    gain.gain.setValueAtTime(0.0001, t);
    gain.gain.exponentialRampToValueAtTime(0.13, t + duration);
    gain.gain.exponentialRampToValueAtTime(0.0001, t + duration + 0.05);
    source.connect(filter).connect(gain).connect(this.channels.fx);
    source.start(t);
    source.stop(t + duration + 0.06);
  }
  // Pompe : la grosse caisse creuse le reste du mix, qui remonte sur un temps.
  sidechain(t, depth, seconds) {
    const gain = this.pump.gain;
    gain.cancelScheduledValues(t);
    gain.setValueAtTime(1 - depth, t);
    gain.linearRampToValueAtTime(1, t + seconds * 3.2);
  }
  releasePad(t = this.audio.currentTime) {
    this.setPad([], 0, t);
    if (this.upperVoice) {
      const { osc, gain } = this.upperVoice;
      gain.gain.cancelScheduledValues(t);
      gain.gain.setTargetAtTime(0, t, 0.085);
      osc.stop(t + 0.55);
      this.upperVoice = null;
    }
  }
  setPad(pitches, level, t) {
    const audio = this.audio;
    const wanted = new Set(pitches);
    for (const [pitch, voice] of this.padVoices) {
      if (wanted.has(pitch)) {
        if (level !== voice.level) {
          voice.gain.gain.setTargetAtTime(level, t, 0.12);
          voice.level = level;
        }
        wanted.delete(pitch);
        continue;
      }
      voice.gain.gain.cancelScheduledValues(t);
      voice.gain.gain.setTargetAtTime(0, t, 0.075);
      voice.osc.stop(t + 0.48);
      this.padVoices.delete(pitch);
    }
    for (const pitch of wanted) {
      const osc = audio.createOscillator(),
        filter = audio.createBiquadFilter(),
        gain = audio.createGain();
      osc.type = 'sawtooth';
      osc.detune.value = (pitch % 3) * 6 - 6;
      osc.frequency.value = hz(pitch);
      filter.type = 'lowpass';
      filter.frequency.value = 900;
      gain.gain.value = 0;
      gain.gain.setTargetAtTime(level, t, 0.085);
      osc.connect(filter).connect(gain).connect(this.channels.pad);
      osc.start(t);
      this.padVoices.set(pitch, { osc, gain, level });
    }
  }
  // Programme un pas (double croche) à une date Web Audio précise. « layer »
  // (0-4) vient du jeu : allure, intensité de la série et combo en cours.
  pulse(step, seconds, layer, theme, bank, level, t) {
    const beat = step % 16,
      bar = Math.floor(step / 16);
    const song = prepareBank(bank);
    const tier = level >= 11 ? 3 : level >= 7 ? 2 : level >= 4 ? 1 : 0;
    if (this.peakLevel === null || this.bankId !== bank.id) {
      this.peakLevel = level;
      this.tier = tier;
      this.bankId = bank.id;
    }
    if (beat === 0 || !this.theme) this.theme = theme;
    if (beat === 0) {
      this.peakLevel = Math.max(this.peakLevel, level);
      this.echo.delayTime.setValueAtTime(Math.min(1.4, seconds * 3), t);
      // Un palier franchi : une mesure de montée, puis huit mesures de drop.
      if (tier > this.tier) {
        this.tier = tier;
        this.buildBar = bar;
        this.dropBar = bar + 1;
      }
    }
    if (bank.swing && beat % 2) t += seconds * bank.swing;
    const build = this.buildBar === bar;
    const dropping = this.dropBar !== null && bar >= this.dropBar && bar < this.dropBar + 8;
    const drop = this.dropBar === bar && beat === 0;
    const energy = build ? Math.max(2, layer) : dropping ? 4 : layer;
    const brake = build && beat >= 14;
    // Un roulement annonce chaque phrase de huit mesures.
    const fill = bar % 8 === 7 && beat >= 12 && !build;
    const progression = bank.chords[Math.floor(bar / 8) % bank.chords.length];
    const degree = progression[bar % 4];
    const root = scaleNote(bank, degree);
    const third = scaleNote(bank, degree + 2);
    const fifth = scaleNote(bank, degree + 4);
    const chord = [root, third, fifth, root + 12];
    const bright = bank.bright * (0.55 + 0.11 * energy);

    // Batterie.
    const kick = !brake && !(fill && beat >= 14) && (drop || (song.kick[beat] === 'x' && (energy >= 1 || beat % 8 === 0)));
    if (kick) {
      this.kick(t, drop ? 0.62 : 0.46, bank.hardKick);
      if (energy >= 1) this.sidechain(t, 0.22 + 0.1 * energy, seconds);
    }
    if (!brake && song.snare[beat] === 'x' && energy >= 2) {
      this.snare(t, 0.15);
      if (energy >= 3) this.clap(t, 0.1);
    }
    if (fill && !kick) this.snare(t, 0.07 + (beat - 12) * 0.025);
    if (build) {
      if (beat === 0) this.riser(t, seconds * 15);
      if (beat >= 8 && (beat % 2 === 0 || beat >= 12)) this.snare(t, 0.05 + (beat - 8) * 0.014);
    }
    if (!brake && energy >= 1) {
      if (song.hat[beat] === 'x') this.hit(t, bank.bright * 1.3, 0.045, beat % 4 === 2 ? 0.05 : 0.032);
      else if (energy >= 3 && !bank.halftime) this.hit(t, bank.bright * 1.5, 0.03, 0.014);
      if (energy >= 4 && beat % 4 === 2) this.hit(t, 6500, 0.22, 0.035);
    }
    if (drop || (energy >= 3 && beat === 0 && bar % 8 === 0)) this.hit(t, 4200, 1.6, drop ? 0.2 : 0.1, 0.005, 9000, 'fx');

    // Basse.
    const bassChar = song.bass[beat];
    if (!brake && energy >= 1 && isNote(bassChar)) {
      const pitch = scaleNote(bank, degree + stepDegree(bassChar)) - 12;
      const length = (1 + heldSteps(song.bass, beat)) * seconds;
      if (bank.bass.synth === 'wobble') {
        const rates = bank.bass.rates ?? [2];
        // Oscillations par temps (2 = croches, 3 = triolets, 4 = doubles croches).
        const rate = rates[(bar + Math.floor(beat / 4)) % rates.length] / (seconds * 4);
        this.wobble(pitch, t, length * 0.97, 0.22, rate * (energy >= 4 ? 1.5 : 1));
      } else this.synth(bank.bass.synth, pitch, t, length * 0.92, 0.2, 'bass', 1400);
      if (energy >= 4 && bank.bass.synth !== 'sub') this.synth('sub', pitch - 12, t, length * 0.9, 0.12, 'bass');
    }

    // Accords tenus, puis accords plaqués en rythme quand l’énergie monte.
    if (beat === 0 || this.padVoices.size === 0) {
      const voicing = [root, third, fifth].map((pitch) => 55 + ((pitch - 55 + 24) % 12));
      this.setPad(voicing, energy >= 3 ? 0.05 : 0.035, t);
    }
    // Banque piano : l’accord est plaqué au piano à chaque demi-mesure.
    if (bank.pianoChords && (beat === 0 || (energy >= 2 && beat === 8)))
      chord.forEach((pitch, i) => this.piano(pitch + 12, t + i * 0.012, seconds * 7, 0.05, 'pad', false));
    if (bank.stabs && energy >= 3 && [0, 3, 6, 10, 12].includes(beat))
      chord.forEach((pitch) => this.synth('supersaw', pitch + 12, t, seconds * 1.6, 0.03, 'pad', bright));

    // Arpège : son ordre vient de la matière en cours (motif du thème).
    const arpEvery = energy >= 4 && !bank.halftime ? 1 : 2;
    if (!brake && energy >= 2 && beat % arpEvery === 0) {
      const motif = energy >= 4 ? this.theme.drive : this.theme.motif;
      const pitch = chord[motif[Math.floor(beat / 2) % motif.length]] + 24;
      this.synth(bank.arp, pitch, t, seconds * 0.9, energy >= 4 ? 0.045 : 0.035, 'lead', bright, true);
    }

    // Mélodie : quatre mesures par mélodie, puis la suivante ; les variantes reviennent ensuite.
    if (!brake && energy >= 3) {
      const phrase = Math.floor(bar / 4);
      const melodies = song.melodies;
      const melody = melodies[phrase % melodies.length][Math.floor(phrase / melodies.length) % 3];
      const index = (bar % 2) * 16 + beat;
      const char = melody[index];
      if (isNote(char)) {
        const pitch = scaleNote(bank, degree + stepDegree(char)) + 12;
        const length = (1 + heldSteps(melody, index)) * seconds;
        this.synth(bank.lead, pitch, t, length * 0.95, 0.075, 'lead', bright, true);
        if (energy >= 4) this.synth(bank.lead === 'chip' ? 'chip' : 'square', pitch + 12, t, length * 0.8, 0.025, 'lead', bright);
        this.lastLead = pitch;
      } else if (char === '-' && bank.gate && energy >= 4 && this.lastLead) {
        // Trance : la note tenue est hachée en doubles croches.
        this.synth(bank.lead, this.lastLead, t, seconds * 0.6, 0.05, 'lead', bright);
      }
    }
    this.harmony = [root, third, fifth];
    return {
      kick,
      drop,
      phase: build ? 'build' : dropping ? 'drop' : energy >= 3 ? 'drive' : energy >= 1 ? 'groove' : 'intro',
    };
  }

  // Signal de changement de régime, joué sur le bus des effets et sur
  // l’accord courant pour rester audible sans perturber la pulsation.
  reactorPace(pace, active) {
    const now = this.audio.currentTime;
    if (!this.reactor && active) {
      const source = this.audio.createBufferSource();
      const buffer = this.audio.createBuffer(1, this.audio.sampleRate * 2, this.audio.sampleRate);
      const samples = buffer.getChannelData(0);
      // Maintien d’échantillons et quantification grossière, comme sur un
      // canal bruit rétro. La fondamentale grave reste audible à bas régime.
      let register = 0x4d35;
      let grain = 0;
      const stride = Math.round(this.audio.sampleRate / 1200);
      for (let i = 0; i < samples.length; i++) {
        const seconds = i / this.audio.sampleRate;
        if (i % stride === 0) {
          const bit = (register ^ (register >> 1)) & 1;
          register = (register >> 1) | (bit << 14);
          grain = (register & 7) / 3.5 - 1;
        }
        const pulse = (seconds * 46) % 1 < 0.36 ? 0.55 : -0.31;
        samples[i] = pulse * (0.73 + 0.18 * Math.cos(seconds * 16 * Math.PI)) + grain * 0.41;
      }
      // Raccord progressif du tampon pour éviter le clic au rebouclage.
      for (let i = 0; i < 128; i++) samples[samples.length - 128 + i] *= 1 - i / 127;
      for (let i = 0; i < 128; i++) samples[i] *= i / 127;
      source.buffer = buffer;
      source.loop = true;
      const filter = this.audio.createBiquadFilter();
      filter.type = 'lowpass';
      const gain = this.audio.createGain();
      gain.gain.value = 0;
      source.connect(filter).connect(gain).connect(this.channels.fx);
      source.start();
      this.reactor = { source, filter, gain };
    }
    if (!this.reactor) return;
    this.reactor.gain.gain.setTargetAtTime(active ? 0.091 * pace : 0, now, 0.09);
    this.reactor.filter.frequency.setTargetAtTime(470 + 330 * pace, now, 0.1);
    this.reactor.source.playbackRate.setTargetAtTime(0.82 + 0.21 * pace, now, 0.1);
  }

  result(outcome, accent, steps = 0) {
    const now = this.audio.currentTime + 0.008;
    if (outcome !== 'correct') {
      const pitch = outcome === 'timeout' ? 52 : 57;
      this.voice(
        pitch,
        0.17,
        0.21,
        'triangle',
        now,
        1000,
        pitch - 7,
        0.008,
        0,
        0,
        'fx',
      );
      return;
    }
    const [root, third, fifth] = this.harmony || [45, 48, 52];
    const big = accent === 'combo' || accent === 'level';
    const relayLadder = [root, third, fifth, root + 12, third + 12, fifth + 12, root + 24, third + 24, fifth + 24, root + 36];
    const notes =
      accent === 'combo'
        ? [
            root + 12,
            third + 12,
            fifth + 12,
            root + 24,
            fifth + 24,
            ...[third + 24, fifth + 24, root + 36, third + 36, fifth + 36, root + 48].slice(
              0,
              Math.max(0, steps - 2),
            ),
          ]
        : accent === 'level'
          ? [third + 12, fifth + 12, root + 24]
          : accent === 'step'
            ? // Relais de combo : l’arpège monte d’un degré à chaque étape franchie.
              [0, 1, 2, 3]
                .map((degree) => relayLadder[Math.min(relayLadder.length - 1, degree + Math.max(0, steps - 1))] + 12)
                .slice(0, steps > 1 ? 4 : 3)
            : accent === 'fast'
              ? [fifth + 12, root + 24]
              : [root + 24];
    for (const channel of ['pad', 'lead']) {
      const gain = this.channels[channel].gain;
      const base = channel === 'pad' ? 0.32 : 0.69;
      gain.cancelScheduledValues(now);
      gain.setTargetAtTime(base * 0.55, now, 0.017);
      gain.setTargetAtTime(base, now + (big ? 0.34 : 0.17), 0.09);
    }
    if (big) this.hit(now, 2600, 0.34, 0.16, 0.01, 800, 'fx');
    if (accent === 'combo' && steps >= 4) this.hit(now + 0.28, 3800, 0.3, 0.12, 0.008, 1250, 'fx');
    if (accent === 'combo' && steps >= 6) this.hit(now + 0.52, 5200, 0.34, 0.14, 0.008, 1600, 'fx');
    if (accent === 'combo' && steps >= 8) this.hit(now + 0.76, 6400, 0.38, 0.16, 0.008, 2000, 'fx');
    if (accent === 'combo') {
      // Chaque taille de combo a sa signature : une basse franche (sans glissando,
      // toujours dans l’accord), plus grave à partir de ×5, et un accord tenu
      // de plus en plus riche au-delà de ×4.
      const bass = steps >= 5 ? root - 24 : root - 12;
      this.voice(bass, 0.34, 0.2, 'triangle', now, 1400, bass, 0.004, 0, 0, 'fx');
      this.voice(bass + 12, 0.22, 0.08, 'square', now, 900, bass + 12, 0.004, 0, 0, 'fx');
      const end = now + notes.length * 0.068;
      const chord = [root + 36, third + 36, fifth + 36, root + 48].slice(0, Math.max(0, steps - 4));
      chord.forEach((pitch) =>
        this.voice(pitch, 0.45 + steps * 0.05, 0.045, 'triangle', end, 5000, pitch, 0.006, 0, 0, 'fx'),
      );
    }
    notes.forEach((pitch, index) => {
      this.voice(
        pitch,
        big ? 0.32 : 0.18,
        big ? 0.29 : 0.23,
        'triangle',
        now + index * 0.068,
        3400,
        pitch,
        0.007,
        0,
        0,
        'fx',
      );
      if (big)
        this.voice(
          pitch + 12,
          0.15,
          0.052,
          'sine',
          now + index * 0.068,
          3800,
          pitch + 12,
          0.012,
          0,
          0,
          'fx',
        );
    });
  }

  // Jingle de grade global : fanfare de deux mesures, roulement et accord final.
  jingle(kind, tier = 0) {
    const now = this.audio.currentTime + 0.02;
    const root = 48 + tier;
    for (const [channel, base] of Object.entries({ drums: 0.88, bass: 0.84, lead: 0.69, pad: 0.32 })) {
      const gain = this.channels[channel].gain;
      gain.cancelScheduledValues(now);
      gain.setTargetAtTime(base * 0.2, now, 0.03);
      gain.setTargetAtTime(base, now + (kind === 'promote' ? 2.6 : 1.4), 0.3);
    }
    if (kind === 'secret') {
      // Secret : gamme par tons entiers qui monte en spirale, souffle inversé, impact grave.
      this.riser(now, 1.1);
      [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 24].forEach((interval, i) => {
        const t = now + i * 0.075;
        this.bell(root + 12 + interval, t, 0.5, 0.05, 'fx', true);
        this.voice(root + interval, 0.2, 0.04, 'square', t, 2200, root + interval, 0.004, 0, 0, 'fx');
      });
      const end = now + 1.1;
      this.kick(end, 0.7, true);
      this.hit(end, 3000, 2, 0.18, 0.005, 9000, 'fx');
      [0, 6, 10, 16].forEach((interval) => this.synth('supersaw', root + interval, end, 1.6, 0.06, 'fx', 4000));
      return;
    }
    if (kind !== 'promote') {
      this.sfx('demote', tier);
      return;
    }
    const beat = 0.13;
    const fanfare = [0, 4, 7, 12, 7, 12, 16, 19];
    fanfare.forEach((interval, i) => {
      const t = now + i * beat;
      this.voice(root + interval, beat * 1.6, 0.13, 'square', t, 3600, root + interval, 0.004, 0, 0, 'fx');
      this.voice(root + interval + 12, beat * 1.2, 0.05, 'sawtooth', t, 5200, root + interval + 12, 0.004, 0, 0, 'fx');
      this.hit(t, 6000, 0.05, 0.05, 0.002, 8000, 'fx');
    });
    // Roulement de caisse claire qui accélère.
    for (let i = 0; i < 12; i++) this.hit(now + 8 * beat + i * beat * (0.5 - i * 0.025), 1800, 0.08, 0.06 + i * 0.012, 0.003, 1800, 'fx');
    const end = now + 8 * beat + 12 * beat * 0.36;
    this.voice(root - 24, 1.4, 0.3, 'sine', end, 400, root - 36, 0.004, 0, 0, 'fx');
    this.hit(end, 120, 0.6, 0.3, 0.004, 60, 'fx');
    this.hit(end, 4800, 1.6, 0.16, 0.01, 9000, 'fx');
    [0, 4, 7, 11, 14, 19].forEach((interval, i) => {
      this.voice(root + 12 + interval, 1.8, 0.06, 'sawtooth', end + i * 0.015, 3000, root + 12 + interval, 0.02, 0, 0.6, 'fx');
      this.voice(root + 24 + interval, 0.5, 0.04, 'sine', end + 0.2 + i * 0.08, 7000, root + 24 + interval, 0.004, 0, 0, 'fx');
    });
  }

  // Effets sonores des réponses, accordés sur l’harmonie en cours.
  // index et total situent un clic dans une série (QCM, rafale, révélation).
  sfx(kind, index = 0, total = 1) {
    const now = this.audio.currentTime + 0.005;
    const [root, third, fifth] = this.harmony || [45, 48, 52];
    const ladder = [root, third, fifth, root + 12, third + 12, fifth + 12, root + 24, third + 24];
    const step = ladder[Math.min(index, ladder.length - 1)] + 24;
    const sparkle = (pitch, at, volume = 0.05) =>
      this.voice(pitch + 12, 0.22, volume, 'sine', at, 5200, pitch + 12, 0.004, 0, 0, 'fx');
    if (kind === 'right' || kind === 'tf-right') {
      // Note montante : plus la série avance, plus elle monte.
      this.voice(step, 0.16, 0.24, 'triangle', now, 3600, step, 0.004, 0, 0, 'fx');
      this.voice(step + 7, 0.12, 0.1, 'square', now + 0.045, 2400, step + 7, 0.004, 0, 0, 'fx');
      sparkle(step + 12, now + 0.07);
      this.hit(now, 5200, 0.06, 0.05, 0.002, 7000, 'fx');
      if (index + 1 === total) {
        // Série complète : petit accord final.
        [root + 36, third + 36, fifth + 36].forEach((pitch, i) =>
          this.voice(pitch, 0.3, 0.12, 'triangle', now + 0.12 + i * 0.05, 4200, pitch, 0.006, 0, 0, 'fx'),
        );
        this.hit(now + 0.12, 3000, 0.28, 0.1, 0.01, 900, 'fx');
      }
    } else if (kind === 'wrong') {
      this.voice(root + 7, 0.26, 0.2, 'sawtooth', now, 900, root - 5, 0.004, 0, 0, 'fx');
      this.voice(root + 6, 0.26, 0.12, 'square', now, 700, root - 6, 0.004, 0, 0, 'fx');
      this.hit(now, 140, 0.18, 0.2, 0.003, 90, 'fx');
    } else if (kind === 'select') {
      this.voice(root + 31 + (index % 5), 0.06, 0.1, 'triangle', now, 3000, root + 31, 0.002, 0, 0, 'fx');
    } else if (kind === 'precision') {
      // Carillon doré pour une précision réussie.
      [fifth + 24, root + 36, third + 36, fifth + 36].forEach((pitch, i) => {
        this.voice(pitch, 0.34, 0.11, 'sine', now + i * 0.055, 6000, pitch, 0.003, 0, 0, 'fx');
        sparkle(pitch, now + i * 0.055 + 0.02, 0.035);
      });
      this.hit(now, 6000, 0.4, 0.06, 0.004, 9000, 'fx');
    } else if (kind === 'reveal') {
      this.voice(step, 0.1, 0.13, 'triangle', now, 3200, step + 2, 0.003, 0, 0, 'fx');
      sparkle(step, now + 0.03, 0.03);
    } else if (kind === 'bonus') {
      // Annonce d’une précision bonus : fanfare montante, plus haute à chaque précision.
      const lift = index * 2;
      [root + 24, third + 24, fifth + 24, root + 36].forEach((pitch, i) =>
        this.voice(pitch + lift, 0.16, 0.12, 'square', now + i * 0.045, 3000, pitch + lift, 0.004, 0, 0, 'fx'),
      );
      this.voice(root + 48 + lift, 0.4, 0.06, 'sine', now + 0.2, 7000, root + 48 + lift, 0.004, 0, 0, 'fx');
      this.hit(now + 0.18, 4500, 0.3, 0.07, 0.004, 9000, 'fx');
    } else if (kind === 'miss') {
      // Précision ratée : deux notes qui retombent doucement, sans punition.
      this.voice(fifth + 24, 0.16, 0.13, 'triangle', now, 2200, fifth + 24, 0.006, 0, 0, 'fx');
      this.voice(third + 24, 0.24, 0.11, 'triangle', now + 0.12, 2000, root + 22, 0.006, 0, 0, 'fx');
    } else if (kind === 'combo-start') {
      // Départ de combo : une montée dont la longueur annonce celle du combo.
      for (let i = 0; i < Math.min(8, total); i++) {
        const pitch = ladder[i] + 24;
        this.voice(pitch, 0.09, 0.09 + i * 0.01, 'sawtooth', now + i * 0.04, 2600 + i * 300, pitch, 0.003, 0, 0, 'fx');
      }
      this.hit(now, 900, 0.35, 0.08, 0.02, 5000, 'fx');
    } else if (kind === 'promote') {
      // Promotion : montée en arpège, accord majeur tenu, éclat aigu ; plus haut à chaque grade.
      const lift = index * 2;
      [root, third, fifth, root + 12, third + 12, fifth + 12].forEach((pitch, i) =>
        this.voice(pitch + 12 + lift, 0.18, 0.12, 'square', now + i * 0.06, 3200, pitch + 12 + lift, 0.004, 0, 0, 'fx'),
      );
      [root + 24, root + 28, root + 31, root + 36].forEach((pitch) =>
        this.voice(pitch + lift, 1.2, 0.07, 'sawtooth', now + 0.38, 2600, pitch + lift, 0.02, 0, 0.55, 'fx'),
      );
      [root + 36, root + 40, root + 43, root + 48].forEach((pitch, i) => sparkle(pitch + lift, now + 0.42 + i * 0.07, 0.05));
      this.hit(now + 0.36, 160, 0.5, 0.22, 0.004, 70, 'fx');
      this.hit(now + 0.36, 5200, 0.6, 0.08, 0.01, 9000, 'fx');
    } else if (kind === 'demote') {
      // Rétrogradation : deux accords mineurs qui descendent, sans brutalité.
      [[fifth + 24, root + 27, root + 24], [third + 22, root + 22, root + 19]].forEach((chord, c) =>
        chord.forEach((pitch) =>
          this.voice(pitch, 0.5, 0.08, 'triangle', now + c * 0.32, 1800, pitch - 1, 0.01, 0, 0, 'fx'),
        ),
      );
      this.voice(root + 12, 0.9, 0.14, 'sawtooth', now + 0.3, 700, root, 0.01, 0, 0, 'fx');
      this.hit(now + 0.3, 120, 0.4, 0.16, 0.004, 60, 'fx');
    } else if (kind === 'subject-up') {
      // Montée dans une matière : trois notes claires, brèves.
      [root + 24, third + 24, fifth + 24].forEach((pitch, i) =>
        this.voice(pitch + index, 0.16, 0.12, 'triangle', now + i * 0.07, 4200, pitch + index, 0.004, 0, 0, 'fx'),
      );
      sparkle(root + 36 + index, now + 0.22, 0.05);
    } else if (kind === 'partial') {
      this.voice(root + 24, 0.18, 0.16, 'triangle', now, 2600, root + 24, 0.005, 0, 0, 'fx');
      this.voice(third + 24, 0.22, 0.14, 'triangle', now + 0.1, 2600, root + 22, 0.005, 0, 0, 'fx');
    }
  }
}
