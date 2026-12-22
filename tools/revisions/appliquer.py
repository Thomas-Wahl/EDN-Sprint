"""Applique un ou plusieurs lots de cartes révisées à la banque (data/relations.json).

Pour chaque item du lot :
  - les anciennes cartes de l'item sont retirées avec leurs indices, liens et combos ;
  - l'identifiant d'historique d'une ancienne carte est repris quand une nouvelle carte
    la remplace (champ « historique »), sinon il rejoint data/retirees.json pour que
    les sauvegardes restent importables ;
  - les nouvelles cartes, leurs indices, leurs notions et leurs combos sont ajoutés.
Relancer ensuite python3 tools/build_content.py.
"""

import importlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2] / "data"
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from build_content import NOTION_KINDS, en_parties, lire_relations  # noqa: E402


def load(name):
    if name == "relations.json":
        return lire_relations(ROOT)
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


def save(name, value):
    if name != "relations.json":
        (ROOT / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        return
    # Banque écrite sans indentation et en plusieurs fichiers (limite de copie : 25 Mo par
    # fichier) : relations.json garde les premières cartes et le reste de la structure,
    # relations-2.json, relations-3.json… les suivantes ; indices et liens sont à part.
    def ecrire(nom, texte):
        (ROOT / nom).write_text(texte + "\n", encoding="utf-8")

    def compact(v):
        return json.dumps(v, ensure_ascii=False, separators=(",", ":"))

    ecrire("relations-indices.json", compact(value["clueEdges"]))
    ecrire("relations-cues.json", compact(value["cues"]))
    parties = en_parties(value["concepts"])
    reste = {k: v for k, v in value.items() if k not in ("clueEdges", "cues", "concepts")}
    ecrire("relations.json", compact(reste)[:-1] + ',"concepts":' + parties[0] + "}")
    for n, partie in enumerate(parties[1:], 2):
        ecrire(f"relations-{n}.json", partie)
    n = len(parties) + 1
    while (ROOT / f"relations-{n}.json").exists():
        (ROOT / f"relations-{n}.json").unlink()
        n += 1


def apply(lot, seed, notions, retired):
    base = load("referentiel.json")
    item_by_goal = {o["id"]: o["item"] for o in base["objectives"]}
    goals = {o["id"] for o in base["objectives"]}
    items = set(lot.items)

    old = [c for c in seed["concepts"] if item_by_goal[c["objective"]] in items]
    old_ids = {c["id"] for c in old}
    old_histories = {c["history"] for c in old}
    explicit = {c.historique for c in lot.cartes if c.historique}
    # Une carte retirée par erreur peut retrouver son historique : il quitte alors retirees.json.
    revived = explicit & set(retired) - old_histories
    assert explicit <= old_histories | revived, explicit - old_histories - revived
    for history in revived:
        retired.remove(history)
    # Réappliquer un lot conserve l’historique des cartes révisées déjà publiées.
    reused = explicit | ({"r61-" + c.id for c in lot.cartes if not c.historique} & old_histories)
    retired.extend(sorted(old_histories - reused - set(retired)))

    seed["concepts"] = [c for c in seed["concepts"] if c["id"] not in old_ids]
    seed["clueEdges"] = [e for e in seed["clueEdges"] if e["target"] not in old_ids]
    used = {e["source"] for e in seed["clueEdges"]}
    seed["cues"] = [c for c in seed["cues"] if c["id"] in used]
    seed["transitions"] = [t for t in seed["transitions"] if t[0] not in old_ids and t[1] not in old_ids]
    for cid in old_ids:
        notions["concepts"].pop(cid, None)

    ids = {c["id"] for c in seed["concepts"]}
    histories = {c["history"] for c in seed["concepts"]} | set(retired)
    for carte in lot.cartes:
        cid = "r61-" + carte.id
        assert cid not in ids, cid
        objective = carte.objectif if carte.objectif.startswith("jo") else "jo2023-%03d-%s" % (
            int(carte.objectif.split("-")[0]),
            carte.objectif.split("-")[1],
        )
        assert objective in goals and item_by_goal[objective] in items, (cid, objective)
        assert carte.case in NOTION_KINDS, (cid, carte.case)
        item = item_by_goal[objective]
        history = carte.historique or cid
        assert history not in histories or history in reused, (cid, history)
        histories.add(history)
        ids.add(cid)
        concept = {
            "id": cid,
            "history": history,
            "objective": objective,
            "theme": lot.theme[item],
            "category": carte.categorie,
            "answers": list(carte.reponses),
            "detail": carte.correction,
            "source": list(carte.source),
            "opening": {"label": carte.etiquette or lot.etiquette[item], "context": carte.enonce},
            "difficulty": carte.difficulte,
            "revised": True,
        }
        if carte.saisie:
            concept["input"] = carte.saisie
        if carte.precisions:
            concept["precisions"] = carte.precisions
        seed["concepts"].append(concept)
        assert 2 <= len(carte.signes) <= 8, cid
        for index, text in enumerate(carte.signes, 1):
            cue = f"{cid}:s{index}"
            seed["cues"].append({"id": cue, "forms": [text], "icon": lot.icone[item]})
            seed["clueEdges"].append({"source": cue, "target": cid, "relation": "signe"})
        cue = f"{cid}:d"
        seed["cues"].append({"id": cue, "forms": [carte.discriminant], "icon": lot.icone[item]})
        seed["clueEdges"].append({"source": cue, "target": cid, "relation": "discriminant"})
        notions["concepts"][cid] = [carte.case, carte.notion]

    for label, chain in lot.combos:
        for a, b in zip(chain, chain[1:]):
            assert "r61-" + a in ids and "r61-" + b in ids, (label, a, b)
            seed["transitions"].append(["r61-" + a, "r61-" + b, label])
    return len(old), len(lot.cartes)


def attach_precisions(table, seed):
    """Ajoute des précisions bonus (identifiant de carte → étapes) à des cartes existantes."""
    by_id = {c["id"]: c for c in seed["concepts"]}
    for cid, steps in table.items():
        assert "r61-" + cid in by_id, cid
        by_id["r61-" + cid]["precisions"] = steps
    return len(table)


def main():
    seed, notions, retired = load("relations.json"), load("notions.json"), load("retirees.json")
    for name in sys.argv[1:]:
        module = importlib.import_module(name)
        if hasattr(module, "LOT"):
            lot = module.LOT
            removed, added = apply(lot, seed, notions, retired)
            print(f"{name}: items {lot.items}, {removed} cartes retirées, {added} cartes ajoutées")
        if hasattr(module, "PRECISIONS"):
            print(f"{name}: {attach_precisions(module.PRECISIONS, seed)} cartes avec précisions bonus")
    save("relations.json", seed)
    save("notions.json", notions)
    save("retirees.json", retired)


if __name__ == "__main__":
    main()
