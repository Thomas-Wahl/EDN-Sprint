"""Valide la banque de questions et produit le script hors ligne et le CSV de couverture."""

from collections import defaultdict
import csv
import json
import math
import re
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fuites import titre_neutre  # noqa: E402
from gabarits import mots_max, valide  # noqa: E402


# Les 14 cases du menu de progression, dans l’ordre d’affichage.
NOTION_KINDS = {
    "maladies": "Maladies et syndromes",
    "etiologies": "Étiologies et facteurs de risque",
    "complications": "Complications",
    "signes": "Signes et sémiologie",
    "scores": "Scores, critères et classifications",
    "biologie": "Biologie",
    "imagerie": "Imagerie et explorations",
    "medicaments": "Médicaments",
    "prises-en-charge": "Prises en charge et gestes",
    "germes": "Germes, parasites et toxiques",
    "seuils": "Seuils et valeurs",
    "mecanismes": "Anatomie et mécanismes",
    "sante-publique": "Santé publique, droit et éthique",
    "methodologie": "Méthodologie et LCA",
}


def compact_json(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def check_control(control, cid):
    """Vérifie la cohérence d’une modalité de réponse autre que la saisie libre."""
    if control["mode"] == "range":
        assert control["fields"]
        for field in control["fields"]:
            assert field["step"] > 0 and field["min"] <= field["value"] <= field["max"]
            assert math.isclose(
                (field["value"] - field["min"]) / field["step"],
                round((field["value"] - field["min"]) / field["step"]),
            )
            assert field["label"] and field["unit"]
    elif control["mode"] in ("single", "multi"):
        options = control["options"]
        assert len({o["label"] for o in options}) == len(options)
        count = sum(o["correct"] for o in options)
        assert count == 1 if control["mode"] == "single" else 1 < count < len(options)
    elif control["mode"] == "order":
        assert len(control["steps"]) >= 3 and len(set(control["steps"])) == len(
            control["steps"]
        )
    elif control["mode"] == "match":
        pairs = control["pairs"]
        assert 3 <= len(pairs) <= 6 and all(len(p) == 2 and p[0] and p[1] for p in pairs), cid
        assert len({p[0] for p in pairs}) == len({p[1] for p in pairs}) == len(pairs), cid
    elif control["mode"] == "sort":
        assert len(control["columns"]) == 2 and 4 <= len(control["items"]) <= 8, cid
        assert {col for _, col in control["items"]} == {0, 1}, cid
    elif control["mode"] == "truefalse":
        statements = control["statements"]
        assert 3 <= len(statements) <= 6 and all(isinstance(s[1], bool) for s in statements), cid
        # Troisième élément facultatif : l'affirmation de vérité opposée.
        assert all(len(s) in (2, 3) and s[0] and (len(s) == 2 or (s[2] and s[2] != s[0])) for s in statements), cid
    elif control["mode"] == "interval":
        f = control["field"]
        assert f["label"] and f["unit"] and f["min"] <= f["low"] < f["high"] <= f["max"] and f["step"] > 0, cid
        for bound in (f["low"], f["high"]):
            assert math.isclose((bound - f["min"]) / f["step"], round((bound - f["min"]) / f["step"])), cid
    else:
        raise ValueError(control["mode"])


# Taille visée par fichier (limite de copie vers le PC : 25 Mo par fichier).
TAILLE_PARTIE = 18_000_000


def lire_relations(root):
    """Banque complète : relations.json, ses suites relations-2.json, relations-3.json…,
    les indices (relations-cues.json) et leurs liens (relations-indices.json)."""
    seed = json.loads((root / "relations.json").read_text(encoding="utf-8"))
    n = 2
    while (root / f"relations-{n}.json").exists():
        seed["concepts"] += json.loads((root / f"relations-{n}.json").read_text(encoding="utf-8"))
        n += 1
    for champ, nom in (("clueEdges", "relations-indices.json"), ("cues", "relations-cues.json")):
        if champ not in seed:
            seed[champ] = json.loads((root / nom).read_text(encoding="utf-8"))
    return seed


def lire_banque_jeu(root):
    """Cartes telles que le jeu les charge (offline-data.js et ses suites)."""
    cartes = []
    for nom, repere in (("offline-data.js", "const ednGraph="), ("offline-data-2.js", "for(const c of "),
                        ("offline-data-3.js", "for(const c of ")):
        if (root / nom).exists():
            texte = (root / nom).read_text(encoding="utf-8")
            valeur, _ = json.JSONDecoder().raw_decode(texte, texte.index(repere) + len(repere))
            cartes += valeur["concepts"] if isinstance(valeur, dict) else valeur
    return cartes


def en_parties(cartes, taille=TAILLE_PARTIE):
    """Découpe la liste de cartes en listes JSON d’au plus « taille » octets."""
    parties, courante, poids = [], [], 0
    for carte in cartes:
        texte = compact_json(carte)
        octets = len(texte.encode()) + 1
        if courante and poids + octets > taille:
            parties.append("[" + ",".join(courante) + "]")
            courante, poids = [], 0
        courante.append(texte)
        poids += octets
    return parties + ["[" + ",".join(courante) + "]"]


def build_graph(base, seed):
    nodes = []
    edges = []


    def node(id_, kind, label, **metadata):
        nodes.append(dict(id=id_, kind=kind, label=label, **metadata))


    def edge(source, relation, target, provenance):
        edges.append(
            dict(source=source, relation=relation, target=target, provenance=provenance)
        )


    for section in base["sections"]:
        node("section:" + section["id"], "section", section["title"], page=section["page"])
    for item in base["items"]:
        id_ = "item:" + str(item["id"])
        node(id_, "item", item["title"], page=item["page"], weight=item["frequency_weight"])
        edge("section:" + item["section"], "contient", id_, "JO 2023")
    for objective in base["objectives"]:
        id_ = objective["id"]
        node(
            id_,
            "objectif",
            objective["title"],
            rank=objective["rank"],
            category=objective["category"],
            page=objective["page"],
        )
        edge("item:" + str(objective["item"]), "contient", id_, "JO 2023")
    legacy_nodes = {id_: (label, kind) for id_, label, kind in seed["nodes"]}
    goals = {n["id"] for n in nodes if n["kind"] == "objectif"}
    targets = {c["id"] for c in seed["concepts"]}
    for id_, (label, kind) in legacy_nodes.items():
        if id_ not in targets:
            node(id_, kind, label)
    assert len(targets) == len(seed["concepts"])
    assert len({c["history"] for c in seed["concepts"]}) == len(targets)
    for c in seed["concepts"]:
        assert c["objective"] in goals, c["id"]
        assert c["detail"].strip() and all(a.strip() for a in c["answers"]), c["id"]
        assert c["answers"] and all(c["opening"].get(k) for k in ("label", "context")), c[
            "id"
        ]
        assert (
            len(c["source"]) == 2
            and c["source"][0]
            and c["source"][1].startswith("https://")
        ), c["id"]
        assert 1 <= c.get("difficulty", 3) <= 12
        for step in c.get("precisions", []):
            assert step["prompt"].strip() and len(step["prompt"].split()) <= 15, c["id"]
            assert step.get("answers") or step.get("input"), c["id"]
            if step.get("input"):
                check_control(step["input"], c["id"])
        control = c.get("input", {"mode": "text"})
        if control["mode"] == "text":
            assert c["category"] in seed["lexicon"]
        else:
            check_control(control, c["id"])
        node(
            c["id"],
            "concept",
            c["answers"][0],
            theme=c["theme"],
            category=c["category"],
            aliases=c["answers"],
            source=c["source"],
            correction=c["detail"],
            opening=c["opening"],
            input=control,
        )
        edge(c["id"], "évalue", c["objective"], "EDN-Sprint")
    for cue in seed["cues"]:
        assert cue["forms"] and all(cue["forms"])
        node(cue["id"], "indice", cue["forms"][0], variants=cue["forms"], icon=cue["icon"])
    for source, relation, target, provenance in seed["relations"]:
        edge(source, relation, target, provenance)
    anchors = set()
    incoming_by_target = defaultdict(list)
    cue_ids = {cue["id"] for cue in seed["cues"]}
    for link in seed["clueEdges"]:
        assert link["target"] in targets and link["source"] in cue_ids, link
        assert link["relation"] in ("signe", "discriminant"), link
        incoming_by_target[link["target"]].append(link)
    for c in seed["concepts"]:
        incoming = incoming_by_target[c["id"]]
        assert len({e["source"] for e in incoming}) == len(incoming)
        decisive = [e["source"] for e in incoming if e["relation"] == "discriminant"]
        assert len(decisive) == 1
        signature = (c["category"], decisive[0])
        assert signature not in anchors, f"Duplicate anchor: {signature}"
        anchors.add(signature)
        signs = sum(e["relation"] == "signe" for e in incoming)
        assert 2 <= signs <= 8, (c["id"], signs)
        # Énoncé à gabarit (mini-cas) : c'est la formulation la plus longue qui compte.
        assert valide(c["opening"]["context"]), (c["id"], "gabarit mal formé")
        words = mots_max(c["opening"]["context"])
        assert words <= 15, (c["id"], words)
        assert len(c["answers"][0].split()) <= 6 or c.get("input"), c["id"]
        for e in incoming:
            edge(e["source"], e["relation"], e["target"], c["source"][1])
    for source, target, _ in seed["transitions"]:
        assert source in targets and target in targets
        edge(source, "enchaînement_pédagogique", target, "EDN-Sprint")
    ids = {n["id"] for n in nodes}
    assert len(ids) == len(nodes)
    assert all(e["source"] in ids and e["target"] in ids for e in edges)
    return dict(version=2, sources=base["sources"], nodes=nodes, edges=edges)


def build_bundle(base, seed, notion_seed, model, retired):
    runtime = {
        key: seed[key]
        for key in ("concepts", "cues", "clueEdges", "lexicon", "transitions")
    }
    priority = {}
    for entry in base["frequency_observations"]:
        item = entry["item"]
        priority[item] = max(priority.get(item, 0), entry["questions"])
    # Les notions sont associées explicitement aux cartes. Un indice seul ne compte pas.
    notion_kinds = set(NOTION_KINDS)
    item_by_goal = {o["id"]: o["item"] for o in base["objectives"]}
    valid_items = {i["id"] for i in base["items"]}
    assert notion_seed["concepts"].keys() <= {c["id"] for c in seed["concepts"]}
    notions = {}


    def notion(kind, label, item, card=None):
        assert (
            kind in notion_kinds
            and label
            and item in valid_items
        )
        key = kind + "|" + label.casefold()
        record = notions.setdefault(
            key, {"id": key, "kind": kind, "label": label, "items": [], "cards": []}
        )
        if item not in record["items"]:
            record["items"].append(item)
        if card:
            record["cards"].append(card)


    for kind, label, item in notion_seed["watchlist"]:
        notion(kind, label, item)
    for c in seed["concepts"]:
        entry = notion_seed["concepts"].get(c["id"])
        if entry is not None:
            kind, label = entry
            notion(kind, label, item_by_goal[c["objective"]], c["history"])
    notes = notion_seed.get("notes", {})
    assert notes.keys() <= {record["label"] for record in notions.values()}
    for record in notions.values():
        if record["label"] in notes:
            note = notes[record["label"]]
            assert note["detail"].strip()
            assert "source" not in note or note["source"][1].startswith("https://")
            record["note"] = note
    program = {
        "items": {i["id"]: [i["title"], i["section"], i["page"]] for i in base["items"]},
        "sections": {s["id"]: s["title"] for s in base["sections"]},
        "objectives": [
            [o["id"], o["item"], o["rank"], o["title"]] for o in base["objectives"]
        ],
        "priority": priority,
        "notions": list(notions.values()),
        "kinds": list(NOTION_KINDS.items()),
        "itemP": {k: v["p"] for k, v in model["items"].items()},
        "objectiveP": model["objectives"],
        "retired": retired,
    }
    return runtime, program


def write_coverage(destination, base, seed):
    links = {}
    for card in seed["concepts"]:
        links.setdefault(card["objective"], []).append(card["id"])
    with destination.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.writer(handle, delimiter=";")
        writer.writerow(
            ("Objectif", "Item", "Rang", "Rubrique", "Intitulé", "Cartes")
        )
        for objective in base["objectives"]:
            writer.writerow(
                [objective[k] for k in ("id", "item", "rank", "category", "title")]
                + [", ".join(links.get(objective["id"], []))]
            )
    return len(links)


def expand_answer_aliases(seed, abbreviations):
    pattern = re.compile(
        r"(?<!\w)(?:" + "|".join(map(re.escape, sorted(abbreviations, key=len, reverse=True))) + r")(?!\w)"
    )
    for card in seed["concepts"]:
        # « IV » est un chiffre romain dans le type d’hypersensibilité.
        def replace(match):
            term = match.group()
            if term == "IV" and card["id"] == "edn-187-contact-type-iv":
                return term
            if term == "IV" and match.string.startswith(("Thrombolyse ", "Perfusion ")):
                return "intraveineuse"
            # « CCP » désigne aussi le concentré de complexe prothrombinique.
            if term == "CCP" and "vitamine K" in match.string:
                return "concentré de complexe prothrombinique"
            return abbreviations[term]

        expanded = (pattern.sub(replace, answer) for answer in card["answers"])
        card["answers"] = list(dict.fromkeys([*card["answers"], *expanded]))


def main():
    root = Path(__file__).resolve().parent.parent / "data"
    base = json.loads((root / "referentiel.json").read_text(encoding="utf-8"))
    seed = lire_relations(root)
    notion_seed = json.loads((root / "notions.json").read_text(encoding="utf-8"))

    abbreviations = json.loads((root / "sigles.json").read_text(encoding="utf-8"))
    expand_answer_aliases(seed, abbreviations)
    # Titre qui trahit la réponse (ex. « Endocardite infectieuse » pour « quelle infection
    # touche l’endocarde ? ») : la carte affiche la matière à la place (tools/fuites.py).
    matieres = dict(re.findall(r"(\w+): \{\s*label: '([^']+)'",
                               (root / "themes.js").read_text(encoding="utf-8")))
    neutres = sum(titre_neutre(c, matieres) for c in seed["concepts"])
    print(f"{neutres} titres neutralisés (ils donnaient la réponse)")
    # Le graphe sert uniquement à valider la cohérence des cartes, indices et liens.
    graph = build_graph(base, seed)
    model = json.loads((root / "modele.json").read_text(encoding="utf-8"))
    retired_path = root / "retirees.json"
    retired = json.loads(retired_path.read_text(encoding="utf-8")) if retired_path.exists() else []
    assert not set(retired) & {c["history"] for c in seed["concepts"]}
    runtime, program = build_bundle(base, seed, notion_seed, model, retired)
    program["abbreviations"] = abbreviations
    # Le script classique rend les données accessibles depuis file://.
    # Pour rester sous la limite de taille de synchronisation, les sources sont
    # dédoublonnées dans une table et les liens indice → carte, déductibles des
    # identifiants d'indices, sont reconstruits au chargement.
    sources, source_index = [], {}
    for concept in runtime["concepts"]:
        key = compact_json(concept["source"])
        if key not in source_index:
            source_index[key] = len(sources)
            sources.append(concept["source"])
        concept["source"] = source_index[key]
    edges = runtime.pop("clueEdges")
    assert len(edges) == len(runtime["cues"]) and all(
        e["source"] == c["id"]
        and e["target"] == c["id"].rsplit(":", 1)[0]
        and e["relation"] == ("discriminant" if c["id"].rsplit(":", 1)[1] == "d" else "signe")
        for e, c in zip(edges, runtime["cues"])
    ), "liens d’indices non déductibles"
    # Compaction (V26) : les indices sont rangés dans leur carte (k = [icône,
    # formes s1…sN, formes d]), history est omis quand il vaut id, revised
    # quand il vaut true ; le script final reconstruit ednGraph.cues à l’identique.
    cues = runtime.pop("cues")
    position = 0
    for concept in runtime["concepts"]:
        assert "history" in concept and "revised" in concept
        block = []
        while position < len(cues) and cues[position]["id"].rsplit(":", 1)[0] == concept["id"]:
            block.append(cues[position])
            position += 1
        suffixes = [c["id"].rsplit(":", 1)[1] for c in block]
        assert suffixes == [f"s{j}" for j in range(1, len(block))] + ["d"], concept["id"]
        assert len({c["icon"] for c in block}) == 1 and all(set(c) == {"id", "forms", "icon"} for c in block)
        concept["k"] = [block[0]["icon"]] + [c["forms"] for c in block]
        if concept["history"] == concept["id"]:
            del concept["history"]
        if concept["revised"] is True:
            del concept["revised"]
    assert position == len(cues), "indices hors de l’ordre des cartes"
    # Les cartes sont réparties en trois fichiers, tous chargés par index.html
    # (offline-data.js, -2 et -3 ; les derniers peuvent être vides).
    parties = en_parties(runtime.pop("concepts"))
    assert len(parties) <= 3, "banque trop grosse : ajouter un offline-data-4.js dans index.html"
    reste = compact_json(runtime)
    (root / "offline-data.js").write_text(
        "// Produit par tools/build_content.py à partir des sources JSON.\n"
        + 'const ednGraph={"concepts":' + parties[0] + "," + reste[1:] + ";\n",
        encoding="utf-8",
    )
    for n in (2, 3):
        suite = parties[n - 1] if len(parties) >= n else "[]"
        (root / f"offline-data-{n}.js").write_text(
            "// Produit par tools/build_content.py, à charger après offline-data.js.\n"
            + "for(const c of " + suite + ")ednGraph.concepts.push(c);\n",
            encoding="utf-8",
        )
    # offline-programme.js, chargé juste après, porte le programme, les sources et la reconstruction.
    (root / "offline-programme.js").write_text(
        "// Produit par tools/build_content.py, à charger après offline-data-3.js.\n"
        + "const ednProgramme=" + compact_json(program) + ";\n"
        + "(function(sources){const cues=[];for(const c of ednGraph.concepts){c.source=sources[c.source];"
        + "if(!(\"history\" in c))c.history=c.id;if(!(\"revised\" in c))c.revised=true;"
        + "const k=c.k,icon=k[0],n=k.length-1;delete c.k;"
        + "for(let j=1;j<n;j++)cues.push({id:c.id+\":s\"+j,forms:k[j],icon});"
        + "cues.push({id:c.id+\":d\",forms:k[n],icon});}ednGraph.cues=cues;"
        + "ednGraph.clueEdges=ednGraph.cues.map(c=>{const i=c.id.lastIndexOf(\":\");"
        + "return{source:c.id,target:c.id.slice(0,i),relation:c.id.slice(i+1)===\"d\"?\"discriminant\":\"signe\"}});})("
        + compact_json(sources) + ");\n",
        encoding="utf-8",
    )
    covered = write_coverage(root / "couverture.csv", base, seed)
    print(f"{len(seed['concepts'])} cartes sur {covered} / {len(base['objectives'])} objectifs")
    print(f"graphe validé : {len(graph['nodes'])} nœuds, {len(graph['edges'])} liens")


if __name__ == "__main__":
    main()
