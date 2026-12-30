"""Estime la probabilité qu'un item ou un objectif du programme soit évalué aux EDN.

Entrées
  data/annales.txt      codage des sujets officiels 2023-2026 (CNG)
  data/referentiel.json items et objectifs du programme (rang, rubrique)
Sortie
  data/modele.json      probabilités par item et par objectif, part de la LCA

Méthode
  1. Masse observée : chaque cas pèse selon son format (QI 1 question,
     KFP et TCS 3, DP 6). Le premier item du cas reçoit 65 % de la masse,
     les items suivants se partagent le reste.
     La LCA reçoit 2 × son nombre de questions (pondération double au concours).
  2. A priori « concepteur » (data/apriori-expert.txt) : chaque item est noté
     de 0 à 3 sur la médecine générale (G), l'urgence ou la gravité (U),
     l'utilité pour un interne (I) et la densité de notions questionnables (Q).
     Score = 1 + G + U + 0,7 I + 1,2 Q, élevé au carré pour séparer les
     items majeurs des items descriptifs, puis multiplié par
     (nA + 0,35 nB) ** 0,35 : un gros item n'est pas proportionnellement plus testé.
  3. Estimation bayésienne : p_item = (observé + κ · a priori) / (total + κ),
     κ équivalant à 4 années de sujets : quatre sessions observées restent
     un petit échantillon, l'a priori pèse donc autant qu'elles.
  4. Répartition dans l'item : rang A = 1, rang B = 0,35, multiplié par
     un coefficient de rubrique (le diagnostic et la prise en charge sont
     plus souvent testés que l'épidémiologie).
  5. Chance de tomber (indicateur affiché sur le site) : probabilité qu'au moins
     un cas de la prochaine session porte sur l'item. On compte ici les cas, pas
     leur masse : nombre attendu l = (cas observés + 4 · a priori) / (années + 4),
     puis chance = 1 - exp(-a · l ** b). a et b sont réglés en cachant chaque
     session à son tour et en la prédisant avec les autres : sans ce recalage, les
     items favoris étaient annoncés trop sûrs et les autres trop improbables.
"""

from collections import defaultdict
import json
import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "data"
FORMAT_WEIGHT = {"": 1.0, "K": 3.0, "T": 3.0, "D": 6.0}
RANK_WEIGHT = {"A": 1.0, "B": 0.35, None: 0.6}
PRIOR_YEARS = 4.0


def category_weight(label):
    key = (label or "").casefold()
    rules = [
        ("urgence", 1.4),
        ("prise en", 1.3),
        ("diagnostic", 1.25),
        ("examen", 1.15),
        ("étiolog", 1.0),
        ("etiolog", 1.0),
        ("multimédia", 0.9),
        ("définition", 0.9),
        ("suivi", 0.8),
        ("pronostic", 0.8),
        ("physiopath", 0.6),
        ("éléments physio", 0.6),
        ("epidémio", 0.5),
        ("épidémio", 0.5),
        ("prévalence", 0.5),
    ]
    for needle, weight in rules:
        if needle in key:
            return weight
    return 0.9


def parse_annales(path):
    observed = defaultdict(float)
    papers = []
    lca = {}
    current = None
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("LCA|"):
            _, year, count, _url = line.split("|")
            lca[int(year)] = int(count)
            continue
        if re.match(r"^\d{4}\|", line):
            year, paper, url = line.split("|")
            current = dict(year=int(year), paper=paper, url=url, cases=0, mass=0.0)
            papers.append(current)
            continue
        for case in line.split(";"):
            head, items = case.split(":")
            kind = re.sub(r"\d", "", head)
            weight = FORMAT_WEIGHT[kind]
            ids = [int(i) for i in items.split(",")]
            shares = [1.0] if len(ids) == 1 else [0.65] + [0.35 / (len(ids) - 1)] * (len(ids) - 1)
            for item, share in zip(ids, shares):
                observed[item] += weight * share
            current["cases"] += 1
            current["mass"] += weight
    return observed, papers, lca


def appearances(path):
    """Nombre de cas qui portent sur chaque item, par année."""
    counts = defaultdict(lambda: defaultdict(int))
    year = None
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith(("#", "LCA|")):
            continue
        if re.match(r"^\d{4}\|", line):
            year = int(line[:4])
            continue
        for case in line.split(";"):
            for item in case.split(":")[1].split(","):
                counts[year][int(item)] += 1
    return counts


def expected_cases(counts, years, share):
    """Nombre de cas attendus par session pour chaque item (observé et a priori)."""
    mean = sum(sum(counts[y].values()) for y in years) / len(years)
    return {
        item: (sum(counts[y][item] for y in years) + PRIOR_YEARS * p * mean) / (len(years) + PRIOR_YEARS)
        for item, p in share.items()
    }


def item_rates(counts, share):
    """Taux par item, tel que chance = 1 - exp(-taux), et contrôle du recalage."""
    years = sorted(counts)
    trials = []
    for hidden in years:
        guess = expected_cases(counts, [y for y in years if y != hidden], share)
        trials += [(guess[item], counts[hidden][item] > 0) for item in share]

    def loss(a, b):
        total = 0.0
        for cases, seen in trials:
            rate = a * cases ** b
            total += rate if not seen else -math.log(1 - math.exp(-rate))
        return total

    _, a, b = min((loss(a / 50, b / 20), a / 50, b / 20) for a in range(20, 80) for b in range(4, 24))
    bands = defaultdict(list)
    for cases, seen in trials:
        chance = 1 - math.exp(-a * cases ** b)
        bands[min(4, int(chance * 5))].append((chance, seen))
    check = [
        dict(items=len(l), announced=round(sum(c for c, _ in l) / len(l), 2), observed=round(sum(s for _, s in l) / len(l), 2))
        for _, l in sorted(bands.items())
    ]
    guess = expected_cases(counts, years, share)
    return {item: a * guess[item] ** b for item in share}, dict(a=a, b=b, bands=check)


def main():
    base = json.loads((ROOT / "referentiel.json").read_text(encoding="utf-8"))
    observed, papers, lca = parse_annales(ROOT / "annales.txt")
    years = sorted({p["year"] for p in papers})
    clinical_mass = sum(p["mass"] for p in papers)
    lca_mass = 2.0 * sum(lca.values())
    total_mass = clinical_mass + lca_mass

    objectives_by_item = defaultdict(list)
    for o in base["objectives"]:
        objectives_by_item[o["item"]].append(o)

    clinical_items = [i["id"] for i in base["items"] if i["id"] != "lca"]
    expert = {}
    for raw in (ROOT / "apriori-expert.txt").read_text(encoding="utf-8").splitlines():
        if raw.strip() and not raw.startswith("#"):
            for entry in raw.split():
                item, notes = entry.split(":")
                expert[int(item)] = [int(n) for n in notes]
    assert set(expert) == set(clinical_items), set(clinical_items) ^ set(expert)
    prior = {}
    for item in clinical_items:
        objs = objectives_by_item[item]
        size = sum(RANK_WEIGHT.get(o["rank"], 0.6) for o in objs) or 0.5
        g, u, i, q = expert[item]
        score = 1 + g + u + 0.7 * i + 1.2 * q
        prior[item] = score ** 2 * size ** 0.35
    prior_total = sum(prior.values())
    kappa = clinical_mass / len(years) * PRIOR_YEARS
    clinical_share = clinical_mass / total_mass

    item_p = {}
    for item in clinical_items:
        prior_mass = kappa * prior[item] / prior_total
        item_p[item] = clinical_share * (observed.get(item, 0.0) + prior_mass) / (clinical_mass + kappa)
    item_p["lca"] = lca_mass / total_mass

    objective_p = {}
    for item, p in item_p.items():
        objs = objectives_by_item[item]
        weights = [RANK_WEIGHT.get(o["rank"], 0.6) * category_weight(o["category"]) for o in objs]
        total = sum(weights)
        for o, w in zip(objs, weights):
            objective_p[o["id"]] = p * w / total

    counts = appearances(ROOT / "annales.txt")
    rates, calibration = item_rates(counts, {item: prior[item] / prior_total for item in clinical_items})

    result = dict(
        version=1,
        method=__doc__.strip(),
        years=years,
        papers=[{k: p[k] for k in ("year", "paper", "url", "cases", "mass")} for p in papers],
        lca_questions=lca,
        calibration=calibration,
        clinical_mass=clinical_mass,
        lca_mass=lca_mass,
        items={
            str(item): dict(
                p=round(item_p[item], 6),
                observed=round(observed.get(item, 0.0) / (len(years)), 2) if item != "lca" else round(lca_mass / len(years), 2),
                prior=round(prior.get(item, 0.0) / prior_total, 6) if item != "lca" else None,
                rate=round(rates[item], 4) if item != "lca" else None,
                seen=[y for y in years if item == "lca" or counts[y][item]],
            )
            for item in item_p
        },
        objectives={k: round(v, 7) for k, v in objective_p.items()},
    )
    (ROOT / "modele.json").write_text(json.dumps(result, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{len(papers)} épreuves, {sum(p['cases'] for p in papers)} cas, masse clinique {clinical_mass:.0f}, LCA {lca_mass:.0f} ({item_p['lca']:.1%})")
    for band in calibration["bands"]:
        print("chance annoncée {announced:.0%}, observée {observed:.0%} ({items} essais)".format(**band))
    print(f"somme des probabilités : {sum(item_p.values()):.4f}, objectifs : {sum(objective_p.values()):.4f}")


if __name__ == "__main__":
    main()
