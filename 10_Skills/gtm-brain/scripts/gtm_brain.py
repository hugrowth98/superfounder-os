#!/usr/bin/env python3
"""GTM Brain : calcul du tableau de bord et bilan de santé.

Usage :
  python3 gtm_brain.py init    <chemin du GTM-Brain>   (crée le squelette vide, n'écrase rien)
  python3 gtm_brain.py analyse <chemin du GTM-Brain>
  python3 gtm_brain.py sante   <chemin du GTM-Brain>
  python3 gtm_brain.py analyse <chemin> --dry-run   (affiche sans écrire)
  python3 gtm_brain.py releve  <chemin> <releve.json> [--creer] [--dry-run]
  python3 gtm_brain.py liens   <chemin>   (rétroliens en bas de chaque fiche)
  python3 gtm_brain.py carte   <chemin>   (Carte-GTM-Brain.html)

releve : applique un relevé JSON normalisé (chiffres lus dans les outils par
/gtm-gardener) aux vagues rattachées par (outil, id_outil), écrit
Resultats/Releves/Releve_<date>.md et liste les campagnes non rattachées
(--creer les ajoute dans Campagnes/A-rattacher/).

analyse : lit le frontmatter de toutes les fiches Vague_ et écrit les tableaux
entre les marqueurs <!-- gtm:debut --> et <!-- gtm:fin --> de
Resultats/Resultats.md, Resultats/Funnel.md, Messages/Messages.md et
Campagnes/Campagnes.md (seulement si les marqueurs existent).

sante : vérifie la structure (note au nom du dossier, _log.md), le frontmatter,
les liens, les vagues sans chiffres, les outils en panne, les propositions en
attente et les tirets cadratins. N'écrit rien.
"""
from __future__ import annotations

import datetime as dt
import re
import sys
from collections import defaultdict
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.exit("PyYAML manquant : pip install pyyaml")

DEBUT, FIN = "<!-- gtm:debut -->", "<!-- gtm:fin -->"
LIENS_DEBUT, LIENS_FIN = "<!-- gtm:liens -->", "<!-- gtm:liens-fin -->"
PREFIXES = ("ICP_", "Persona_", "Offre_", "Benefice_", "Concurrent_", "Influenceur_", "Douleur_", "Objection_", "Template_", "Signal_", "Mot-cle_",
            "Requete_", "Outil_", "Vague_", "Apprentissage_")
METRIQUES = ["contactes", "reponses", "positives", "rdv", "signes"]
LIEN = re.compile(r"\[\[([^\]]+)\]\]")
TIRETS = (chr(0x2014), chr(0x2013))  # tiret cadratin et demi-cadratin
AUJOURDHUI = dt.date.today()


# ---------- lecture ----------

def lire(path: Path) -> tuple[dict, str]:
    texte = path.read_text(encoding="utf-8")
    if texte.startswith("---"):
        fin = texte.find("\n---", 3)
        if fin != -1:
            try:
                meta = yaml.safe_load(texte[3:fin]) or {}
            except yaml.YAMLError as e:
                return {"_erreur_yaml": str(e)}, texte
            return (meta if isinstance(meta, dict) else {}), texte[fin + 4:]
    return {}, texte


def nom_lien(valeur) -> str:
    """'[[Persona_X|alias]]' -> 'Persona_X' ; texte simple renvoyé tel quel."""
    if valeur is None:
        return "(non renseigné)"
    if isinstance(valeur, list):
        valeur = valeur[0] if valeur else None
        return nom_lien(valeur)
    s = str(valeur).strip()
    m = LIEN.search(s)
    if m:
        s = m.group(1)
    s = s.replace("\\|", "|").split("|")[0].split("#")[0].strip().rstrip("\\")
    return Path(s).name or "(non renseigné)"


def nombre(v):
    if v is None or v == "":
        return None
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def fiches(brain: Path):
    for p in sorted(brain.rglob("*.md")):
        if any(part.startswith(".") for part in p.parts):
            continue
        yield p


# ---------- analyse ----------

def vagues(brain: Path):
    res = []
    for p in fiches(brain):
        if not p.name.startswith("Vague_"):
            continue
        meta, _ = lire(p)
        if meta.get("type") != "vague":
            continue
        meta["_fichier"] = p
        res.append(meta)
    return res


class Agregat:
    def __init__(self):
        self.vagues = 0
        self.sans_chiffres = 0
        self.m = defaultdict(float)
        self.connu = defaultdict(int)
        self.cout = 0.0

    def ajouter(self, resultats: dict, cout):
        self.vagues += 1
        vide = True
        for k in METRIQUES:
            n = nombre((resultats or {}).get(k))
            if n is not None:
                self.m[k] += n
                self.connu[k] += 1
                vide = False
        if vide:
            self.sans_chiffres += 1
        c = nombre(cout)
        if c:
            self.cout += c


def taux(num, den):
    if not den:
        return "-"
    return f"{100 * num / den:.1f} %"


def entier(x):
    return str(int(x)) if x == int(x) else f"{x:.1f}"


def joli(s: str) -> str:
    """Tier-1_CEO-20-200 -> Tier 1 · CEO 20-200 : les tirets entre chiffres restent."""
    s = re.sub(r"(?<!\d)-|-(?!\d)", " ", s)
    return re.sub(r"\s*_\s*", " · ", s).strip()


def affiche(nom: str) -> str:
    """Persona_Dirigeant-services-B2B -> [[Persona_Dirigeant-services-B2B|Dirigeant services B2B]]."""
    for pre in PREFIXES:
        if nom.startswith(pre):
            return f"[[{nom}\\|{joli(nom[len(pre):])}]]"
    if nom.startswith("(") or " " in nom:
        return nom
    return f"[[{nom}]]"


def tableau_agregats(titre: str, groupes: dict[str, Agregat], lier: bool = True) -> str:
    lignes = [f"### {titre}", "",
              "| | Vagues | Contactés | Réponses | Taux réponse | Positives | RDV | Taux RDV | Signés | Coût | Coût / RDV |",
              "|---|---|---|---|---|---|---|---|---|---|---|"]
    tri = sorted(groupes.items(), key=lambda kv: (-kv[1].m["rdv"], -kv[1].m["contactes"]))

    def val(a, k):
        if a.connu[k] == 0:
            return "?"
        partiel = "*" if a.connu[k] < a.vagues else ""
        return entier(a.m[k]) + partiel

    def tx(a, num, den):
        if a.connu[num] == 0 or a.connu[den] == 0:
            return "?"
        return taux(a.m[num], a.m[den])

    partiels = False
    for nom, a in tri:
        nom = affiche(nom) if lier else nom
        rdv = a.m["rdv"]
        cout = f"{a.cout:.0f} €" if a.cout else "?"
        cout_rdv = f"{a.cout / rdv:.0f} €" if rdv and a.cout else "?"
        vag = f"{a.vagues}" + (f" ({a.sans_chiffres} sans chiffres)" if a.sans_chiffres else "")
        cellules = [val(a, k) for k in METRIQUES]
        partiels = partiels or any(c.endswith("*") for c in cellules)
        lignes.append(
            f"| {nom} | {vag} | {cellules[0]} | {cellules[1]} | {tx(a, 'reponses', 'contactes')} | {cellules[2]} "
            f"| {cellules[3]} | {tx(a, 'rdv', 'contactes')} | {cellules[4]} | {cout} | {cout_rdv} |")
    if not groupes:
        lignes.append("| aucune vague | | | | | | | | | | |")
    lignes.append("")
    lignes.append("? : chiffre absent de toutes les vagues du groupe." + (" * : chiffre connu pour une partie des vagues seulement." if partiels else ""))
    return "\n".join(lignes)


def tableau_templates(stats: dict[str, dict]) -> str:
    lignes = ["### Par template (étapes des vagues)", "",
              "| Template | Étapes envoyées | Envoyés | Acceptés | Réponses | Taux réponse |",
              "|---|---|---|---|---|---|"]
    tri = sorted(stats.items(), key=lambda kv: -(kv[1]["reponses"] / kv[1]["envoyes"] if kv[1]["envoyes"] else 0))
    for nom, s in tri:
        acc = entier(s["acceptes"]) if s["acc_connu"] else "?"
        rep = entier(s["reponses"]) if s["rep_connu"] else "?"
        tx = taux(s["reponses"], s["envoyes"]) if s["rep_connu"] else "?"
        lignes.append(f"| [[{nom}]] | {s['n']} | {entier(s['envoyes'])} | {acc} | {rep} | {tx} |")
    if not stats:
        lignes.append("| aucun template utilisé | | | | | |")
    return "\n".join(lignes)


def analyser(brain: Path) -> dict[str, str]:
    vs = vagues(brain)
    groupes = {k: defaultdict(Agregat) for k in ["campagne", "signal", "persona", "canal", "mois"]}
    total = Agregat()
    tmpl = defaultdict(lambda: {"n": 0, "envoyes": 0.0, "acceptes": 0.0, "reponses": 0.0, "acc_connu": 0, "rep_connu": 0})
    campagnes = defaultdict(lambda: {"vagues": 0, "derniere": "", "statut": set()})

    for v in vs:
        res, cout = v.get("resultats") or {}, v.get("cout")
        total.ajouter(res, cout)
        camp = nom_lien(v.get("campagne"))
        groupes["campagne"][camp].ajouter(res, cout)
        groupes["signal"][nom_lien(v.get("signal"))].ajouter(res, cout)
        groupes["persona"][nom_lien(v.get("icp") or v.get("persona"))].ajouter(res, cout)
        lancement = str(v.get("lancement") or "")
        groupes["mois"][lancement[:7] or "(sans date)"].ajouter(res, cout)
        canaux = v.get("canaux") or ["(non renseigné)"]
        groupes["canal"][" + ".join(map(str, canaux))].ajouter(res, cout)
        c = campagnes[camp]
        c["vagues"] += 1
        c["derniere"] = max(c["derniere"], lancement)
        c["statut"].add(str(v.get("statut") or ""))
        for e in v.get("etapes") or []:
            if not isinstance(e, dict) or not e.get("template"):
                continue
            s = tmpl[nom_lien(e.get("template"))]
            s["n"] += 1
            for k in ("envoyes", "acceptes", "reponses"):
                s[k] += nombre(e.get(k)) or 0
            s["acc_connu"] += nombre(e.get("acceptes")) is not None
            s["rep_connu"] += nombre(e.get("reponses")) is not None

    date = AUJOURDHUI.isoformat()
    entete = f"_Calculé par gtm_brain.py le {date} sur {len(vs)} vague(s). Ne pas modifier à la main._"

    resultats = "\n\n".join([
        entete,
        tableau_agregats("Par campagne", groupes["campagne"]),
        tableau_agregats("Par signal", groupes["signal"]),
        tableau_agregats("Par tier d'ICP", groupes["persona"]),
        tableau_agregats("Par combinaison de canaux", groupes["canal"], lier=False),
        tableau_agregats("Par mois de lancement", groupes["mois"], lier=False),
        tableau_templates(tmpl),
    ])

    # Funnel : chaque passage d'étape se calcule sur les vagues qui connaissent les deux étapes.
    lignes_f = ["| Passage | Vagues utilisées | Volume avant | Volume après | Taux |", "|---|---|---|---|---|"]
    noms = {"contactes": "Contactés", "reponses": "Réponses", "positives": "Positives", "rdv": "RDV", "signes": "Signés"}
    ratio_rdv = None
    for a_, b_ in zip(METRIQUES, METRIQUES[1:]):
        paires = [(nombre((v.get("resultats") or {}).get(a_)), nombre((v.get("resultats") or {}).get(b_))) for v in vs]
        paires = [(x, y) for x, y in paires if x is not None and y is not None]
        if not paires:
            lignes_f.append(f"| {noms[a_]} vers {noms[b_]} | 0 | ? | ? | ? |")
            continue
        sa, sb = sum(x for x, _ in paires), sum(y for _, y in paires)
        lignes_f.append(f"| {noms[a_]} vers {noms[b_]} | {len(paires)} | {entier(sa)} | {entier(sb)} | {taux(sb, sa)} |")
    paires = [(nombre((v.get("resultats") or {}).get("contactes")), nombre((v.get("resultats") or {}).get("rdv"))) for v in vs]
    paires = [(x, y) for x, y in paires if x is not None and y is not None]
    if paires and sum(y for _, y in paires):
        ratio_rdv = sum(x for x, _ in paires) / sum(y for _, y in paires)
    funnel = "\n".join([
        entete, "",
        *lignes_f,
        "",
        (f"Pour 1 RDV, il faut environ {ratio_rdv:.0f} contacts (sur {len(paires)} vague(s) dont les RDV sont connus)." if ratio_rdv else
         "Aucune vague ne relie encore contacts et RDV : le ratio contacts par RDV n'est pas calculable."),
        (f"{total.sans_chiffres} vague(s) sans aucun chiffre ne comptent pas." if total.sans_chiffres else ""),
    ]).rstrip()

    messages = tableau_templates(tmpl).replace("### Par template (étapes des vagues)", "### Classement des templates")
    messages = entete + "\n\n" + messages

    lignes = ["| Campagne | Vagues | Dernier lancement | Statuts des vagues |", "|---|---|---|---|"]
    for nom, c2 in sorted(campagnes.items(), key=lambda kv: kv[1]["derniere"], reverse=True):
        lignes.append(f"| [[{nom}]] | {c2['vagues']} | {c2['derniere'] or '-'} | {', '.join(sorted(x for x in c2['statut'] if x)) or '-'} |")
    camps = entete + "\n\n" + "\n".join(lignes)

    # Objectifs : écart et volume nécessaire, au taux contacts -> RDV mesuré
    obj_meta, _ = lire(brain / "Resultats" / "Objectifs.md") if (brain / "Resultats" / "Objectifs.md").exists() else ({}, "")
    cible = obj_meta.get("objectifs") or {}
    reel = obj_meta.get("reel") or {}
    lignes_o = [entete, "", "| | Cible | Réel | Écart |", "|---|---|---|---|"]
    noms_o = {"rdv_semaine": "RDV par semaine", "signatures_promo": "Signatures par promo", "signatures_mois": "Signatures par mois", "ca_mensuel": "CA mensuel (€)"}
    for k, lib in noms_o.items():
        if k not in cible and k not in reel:
            continue
        c_, r_ = nombre(cible.get(k)), nombre(reel.get(k))
        ecart = f"{(r_ - c_):+g}" if c_ is not None and r_ is not None else "?"
        lignes_o.append(f"| {lib} | {entier(c_) if c_ is not None else '?'} | {entier(r_) if r_ is not None else '?'} | {ecart} |")
    obj_rdv = nombre(cible.get("rdv_semaine"))
    lignes_o.append("")
    if obj_rdv and ratio_rdv:
        lignes_o.append(f"Au taux mesuré (1 RDV pour {ratio_rdv:.0f} contacts, sur {len(paires)} vague(s) dont les RDV sont connus), tenir {entier(obj_rdv)} RDV par semaine demande environ "
                        f"**{obj_rdv * ratio_rdv:.0f} contacts par semaine**.")
        mx = nombre(cible.get("contacts_semaine_max"))
        if mx:
            lignes_o.append(f"Ta capacité est de {entier(mx)} contacts par semaine : " + ("ça passe." if mx >= obj_rdv * ratio_rdv else "il faut un meilleur taux de RDV ou plus de canaux."))
    else:
        lignes_o.append("Le volume nécessaire se calculera dès qu'une vague relie contacts et RDV.")
    objectifs_bloc = "\n".join(lignes_o)

    return {
        "Resultats/Objectifs.md": objectifs_bloc,
        "Resultats/Resultats.md": resultats,
        "Resultats/Funnel.md": funnel,
        "Messages/Templates.md": messages,
        "Campagnes/Campagnes.md": camps,
    }


def ecrire_bloc(path: Path, bloc: str) -> str:
    if not path.exists():
        return f"absent : {path.name}"
    texte = path.read_text(encoding="utf-8")
    if DEBUT not in texte or FIN not in texte:
        return f"pas de marqueurs : {path.name} (ignoré)"
    avant, reste = texte.split(DEBUT, 1)
    _, apres = reste.split(FIN, 1)
    path.write_text(f"{avant}{DEBUT}\n{bloc}\n{FIN}{apres}", encoding="utf-8")
    return f"écrit : {path.name}"


# ---------- santé ----------

def racine_workspace(brain: Path) -> Path:
    for p in [brain, *brain.parents]:
        if (p / "CLAUDE.md").exists() or (p / "10_Skills").exists():
            return p
    return brain


def sante(brain: Path) -> list[str]:
    alertes: list[str] = []
    ws = racine_workspace(brain)
    md_ws = [p for p in ws.rglob("*.md") if ".git" not in p.parts and "node_modules" not in p.parts]
    noms_ws = {p.stem for p in md_ws}
    chemins_ws = {"/" + p.relative_to(ws).with_suffix("").as_posix() for p in md_ws}
    dossiers_ws = {"/" + p.relative_to(ws).as_posix() for p in ws.rglob("*") if p.is_dir() and ".git" not in p.parts}

    def chemin_existe(cible: str) -> bool:
        c = "/" + cible.strip("/").removesuffix(".md")
        return any(x.endswith(c) for x in chemins_ws) or any(x.endswith(c) for x in dossiers_ws)

    # structure
    for d in [brain, *[x for x in brain.rglob("*") if x.is_dir() and not x.name.startswith(".")]]:
        if not (d / f"{d.name}.md").exists():
            alertes.append(f"STRUCTURE  note manquante : {d.relative_to(brain.parent)}/{d.name}.md")
        if not (d / "_log.md").exists():
            alertes.append(f"STRUCTURE  _log.md manquant : {d.relative_to(brain.parent)}/")

    prefixes = PREFIXES
    for p in fiches(brain):
        rel = p.relative_to(brain.parent)
        meta, corps = lire(p)
        texte = p.read_text(encoding="utf-8")
        if "_erreur_yaml" in meta:
            alertes.append(f"FRONTMATTER YAML invalide : {rel}")
        if p.name.startswith(prefixes):
            for champ in ("type", "hub", "source"):
                if not meta.get(champ):
                    alertes.append(f"FRONTMATTER champ '{champ}' absent : {rel}")
            if meta.get("a_verifier"):
                alertes.append(f"A VERIFIER {rel}")
        if any(t in texte for t in TIRETS):
            alertes.append(f"TIRET      tiret cadratin ou demi-cadratin : {rel}")
        for m in LIEN.finditer(texte):
            cible = m.group(1).replace("\\|", "|").split("|")[0].split("#")[0].strip().rstrip("\\")
            if not cible:
                continue
            if "/" in cible:
                if not chemin_existe(cible):
                    alertes.append(f"LIEN MORT  [[{cible}]] dans {rel}")
            elif cible not in noms_ws:
                alertes.append(f"LIEN MORT  [[{cible}]] dans {rel}")

        if meta.get("type") == "vague" and meta.get("statut") == "en-cours":
            lancement = meta.get("lancement")
            res = meta.get("resultats") or {}
            vide = all(nombre(res.get(k)) is None for k in METRIQUES)
            try:
                age = (AUJOURDHUI - dt.date.fromisoformat(str(lancement))).days
            except ValueError:
                age = None
            if vide and (age is None or age > 14):
                alertes.append(f"VAGUE      en cours sans chiffres depuis {age if age is not None else '?'} jours : {rel}")
        if meta.get("type") == "outil" and meta.get("etat") in ("a-sec", "casse", "a-brancher"):
            alertes.append(f"OUTIL      {p.stem} est '{meta.get('etat')}'")

    a_valider = brain / "Resultats" / "A-valider.md"
    if a_valider.exists():
        bloc = a_valider.read_text(encoding="utf-8").split("\n### ")
        for b in bloc[1:]:
            if "en attente" in b:
                titre = b.splitlines()[0]
                date = titre[:10]
                try:
                    age = (AUJOURDHUI - dt.date.fromisoformat(date)).days
                except ValueError:
                    age = 0
                marque = " (plus de 14 jours)" if age > 14 else ""
                alertes.append(f"A-VALIDER  en attente{marque} : {titre}")
    return alertes


# ---------- relevé des outils ----------

def cell(v) -> str:
    """Texte sûr dans une cellule de tableau markdown."""
    return str(v if v is not None else "").replace("|", "/").replace("\n", " ")


def ecrire_fiche(path: Path, meta: dict, corps: str) -> None:
    entete = yaml.safe_dump(meta, allow_unicode=True, sort_keys=False, width=1000)
    path.write_text(f"---\n{entete}---\n{corps if corps.startswith(chr(10)) else chr(10) + corps}", encoding="utf-8")


def assurer_dossier(d: Path, mission: str) -> None:
    d.mkdir(parents=True, exist_ok=True)
    note, log = d / f"{d.name}.md", d / "_log.md"
    if not note.exists():
        note.write_text(f"---\ntype: gtm-dossier\nmaj: {AUJOURDHUI}\n---\n\n# {d.name}\n\n## Mission\n\n{mission}\n\n"
                        f"## Cadre\n\nFichiers écrits par /gtm-gardener.\n\n## Contenu\n\n## Où on en est\n\n## Key Notes\n\n- [[Resultats]]\n",
                        encoding="utf-8")
    if not log.exists():
        log.write_text("# _log\n", encoding="utf-8")


def appliquer_releve(brain: Path, releve_path: Path, creer: bool, dry: bool) -> str:
    """Applique un relevé JSON normalisé aux vagues. Format dans references/gtm-brain-structure.md."""
    import json
    data = json.loads(releve_path.read_text(encoding="utf-8"))
    date = str(data.get("date") or AUJOURDHUI)
    index = {}
    for p in fiches(brain):
        if p.name.startswith("Vague_"):
            meta, corps = lire(p)
            if meta.get("outil") and meta.get("id_outil"):
                index[(str(meta["outil"]).lower(), str(meta["id_outil"]))] = (p, meta, corps)

    lignes, non_rattaches = [], []
    for r in data.get("releves", []):
        cle = (str(r.get("outil", "")).lower(), str(r.get("id", "")))
        s = r.get("stats") or {}
        if cle not in index:
            non_rattaches.append(r)
            continue
        p, meta, corps = index[cle]
        avant = dict(meta.get("resultats") or {})
        res = meta.setdefault("resultats", {})
        for k in ("contactes", "reponses", "positives", "rdv", "signes"):
            if s.get(k) is not None:
                res[k] = s[k]
        if s.get("cout") is not None:
            meta["cout"] = s["cout"]
        etapes = meta.get("etapes") or []
        inv = next((e for e in etapes if isinstance(e, dict) and e.get("canal") == "linkedin-invitation"), None)
        if inv is not None:
            if s.get("invitations_envoyees") is not None:
                inv["envoyes"] = s["invitations_envoyees"]
            if s.get("invitations_acceptees") is not None:
                inv["acceptes"] = s["invitations_acceptees"]
        msg = next((e for e in etapes if isinstance(e, dict) and e.get("canal") != "linkedin-invitation"), None)
        if msg is not None:
            envoyes = s.get("messages_envoyes", s.get("contactes"))
            if envoyes is not None:
                msg["envoyes"] = envoyes
            if s.get("reponses") is not None:
                msg["reponses"] = s["reponses"]
        etat = str(r.get("etat") or "").lower()
        if etat in ("ended", "archived", "terminee"):
            meta["statut"] = "terminee"
        elif etat in ("running", "en-cours") and meta.get("statut") == "brouillon":
            meta["statut"] = "en-cours"
        meta["maj_outil"] = date
        meta["maj"] = date
        diff = ", ".join(f"{k} {avant.get(k)} -> {res.get(k)}" for k in ("contactes", "reponses", "positives", "rdv")
                         if avant.get(k) != res.get(k)) or "inchangé"
        lien = p.relative_to(brain.parent).with_suffix("").as_posix()
        lignes.append(f"| [[{lien}\\|{p.parent.name} {p.stem[6:]}]] | {r.get('outil')} | {cell(r.get('nom', ''))} | {diff} |")
        if not dry:
            ecrire_fiche(p, meta, corps)

    crees = []
    if creer and not dry:
        for r in non_rattaches:
            camp_dir = brain / "Campagnes" / "A-rattacher"
            assurer_dossier(camp_dir, "Campagnes trouvées dans les outils et pas encore rattachées à une campagne du brain. /gtm-gardener ou Hugo les déplace.")
            lancement = str(r.get("lancement") or date)[:10]
            nom_f = f"Vague_{lancement}_{re.sub(r'[^A-Za-z0-9]+', '-', str(r.get('nom', 'sans-nom'))).strip('-')[:40]}.md"
            s = r.get("stats") or {}
            meta = {"type": "vague", "campagne": "[[A-rattacher]]", "code": "", "lancement": lancement,
                    "statut": "en-cours" if str(r.get("etat", "")).lower() == "running" else "terminee",
                    "outil": r.get("outil"), "id_outil": str(r.get("id")), "nom_outil": r.get("nom"),
                    "persona": None, "signal": None, "douleur": None, "source": f"relevé {date}", "canaux": ["linkedin"],
                    "volume": s.get("invitations_envoyees") or s.get("contactes"),
                    "etapes": [], "resultats": {k: s.get(k) for k in ("contactes", "reponses", "positives", "rdv", "signes")},
                    "cout": s.get("cout"), "a_verifier": True, "hub": "[[Campagnes]]", "maj_outil": date, "maj": date}
            ecrire_fiche(camp_dir / nom_f, meta, f"\n# {r.get('nom')}\n\nCréée par /gtm-gardener le {date} : à rattacher à une campagne, avec sa persona, son signal et son template.\n")
            crees.append(nom_f)

    rapport = [f"# Relevé du {date}", "", f"Source : `{releve_path.name}`. Écrit par gtm_brain.py.", "",
               "## Vagues mises à jour", "", "| Vague | Outil | Nom dans l'outil | Changements |", "|---|---|---|---|", *lignes]
    if non_rattaches:
        rapport += ["", "## Campagnes des outils non rattachées", "", "| Outil | ID | Nom | État | Contactés | Réponses |", "|---|---|---|---|---|---|"]
        for r in non_rattaches:
            s = r.get("stats") or {}
            rapport.append(f"| {r.get('outil')} | {r.get('id')} | {cell(r.get('nom'))} | {r.get('etat')} | {s.get('contactes')} | {s.get('reponses')} |")
        if crees:
            rapport += ["", f"{len(crees)} vague(s) créée(s) dans [[A-rattacher]]."]
    texte = "\n".join(rapport) + "\n"
    if not dry:
        rel_dir = brain / "Resultats" / "Releves"
        assurer_dossier(rel_dir, "Un relevé par passage de /gtm-gardener : ce que les outils ont renvoyé et ce qui a changé dans les vagues.")
        (rel_dir / f"Releve_{date}.md").write_text(texte, encoding="utf-8")
        log = rel_dir / "_log.md"
        log.write_text(log.read_text(encoding="utf-8").rstrip() + f"\n\n- {date} : {len(lignes)} vague(s) mise(s) à jour, {len(non_rattaches)} campagne(s) non rattachée(s)\n", encoding="utf-8")
    return texte


# ---------- graphe : liens et carte ----------

CATEGORIES = [
    # (clé, libellé, couleur, test sur (nom, meta, dossier))
    ("centre", "GTM Brain", "#f5f5f7"),
    ("dossier", "Dossiers", "#c9c9d1"),
    ("marche", "Marché", "#e8849f"),
    ("offre", "Offres", "#ff8fa3"),
    ("benefice", "Bénéfices", "#f0a3bd"),
    ("concurrent", "Concurrents", "#e3906d"),
    ("influenceur", "Influenceurs et experts", "#e2b85c"),
    ("cible", "Cibles", "#a58cf2"),
    ("icp", "ICP (tiers)", "#b9a2ff"),
    ("requete", "Requêtes booléennes", "#7aa2f7"),
    ("douleur", "Douleurs", "#8ab4f8"),
    ("objection", "Objections", "#6f7da3"),
    ("template", "Templates", "#5cc6c0"),
    ("message", "Messages", "#7ec8e3"),
    ("signal", "Signaux", "#d9b440"),
    ("motcle", "Mots-clés", "#a9c75a"),
    ("outil", "Outils", "#4fae96"),
    ("campagne", "Campagnes", "#f29e4c"),
    ("vague", "Vagues", "#c9783a"),
    ("resultat", "Résultats", "#a08a5a"),
    ("apprentissage", "Apprentissages", "#8f7b4e"),
]
PREFIXE_CAT = {"ICP_": "icp", "Offre_": "offre", "Benefice_": "benefice", "Persona_": "icp", "Concurrent_": "concurrent", "Influenceur_": "influenceur", "Douleur_": "douleur",
               "Objection_": "objection", "Template_": "template", "Signal_": "signal", "Mot-cle_": "motcle",
               "Requete_": "requete", "Outil_": "outil", "Vague_": "vague", "Apprentissage_": "apprentissage"}
DOSSIER_CAT = {"Offres": "offre", "Marche": "marche", "Cibles": "cible", "Messages": "message", "Signaux": "signal", "Outils": "outil",
               "Campagnes": "campagne", "Resultats": "resultat"}
LIBELLE_CAT = {k: lib for k, lib, _ in CATEGORIES}


def notes_du_brain(brain: Path):
    """Notes du graphe : tout sauf les _log et les relevés."""
    res = []
    for p in fiches(brain):
        if p.name == "_log.md" or "Releves" in p.parts:
            continue
        meta, corps = lire(p)
        res.append((p, meta, corps))
    return res


def categorie(p: Path, meta: dict, brain: Path) -> str:
    if p.stem == "GTM-Brain":
        return "centre"
    t = meta.get("type")
    if t == "gtm-dossier" and p.stem == p.parent.name and p.parent.parent == brain:
        return "dossier"
    if t == "campagne" or (t == "gtm-dossier" and p.parent.parent.name == "Campagnes"):
        return "campagne"
    for pre, cat in PREFIXE_CAT.items():
        if p.name.startswith(pre):
            return cat
    rel = p.relative_to(brain).parts
    return DOSSIER_CAT.get(rel[0], "dossier") if len(rel) > 1 else "dossier"


def resoudre(cible: str, par_stem: dict, par_chemin: dict):
    cible = cible.replace("\\|", "|").split("|")[0].split("#")[0].strip().rstrip("\\")
    if "/" in cible:
        c = "/" + cible.strip("/").removesuffix(".md")
        for k, v in par_chemin.items():
            if k.endswith(c):
                return v
        return None
    return par_stem.get(cible)


def graphe(brain: Path):
    notes = notes_du_brain(brain)
    par_stem, par_chemin, compte = {}, {}, defaultdict(int)
    for p, _, _ in notes:
        compte[p.stem] += 1
    for p, _, _ in notes:
        if compte[p.stem] == 1:
            par_stem[p.stem] = p
        par_chemin["/" + p.relative_to(brain.parent).with_suffix("").as_posix()] = p
    aretes = set()
    sortants = defaultdict(set)
    for p, meta, corps in notes:
        texte = p.read_text(encoding="utf-8")
        if LIENS_DEBUT in texte:  # ne pas compter le bloc de rétroliens écrit par le script
            avant, reste = texte.split(LIENS_DEBUT, 1)
            texte = avant + (reste.split(LIENS_FIN, 1)[1] if LIENS_FIN in reste else "")
        for m in LIEN.finditer(texte):
            q = resoudre(m.group(1), par_stem, par_chemin)
            if q and q != p:
                sortants[p].add(q)
                aretes.add(tuple(sorted((str(p), str(q)))))
    return notes, par_stem, sortants, aretes


def lien_vers(p: Path, brain: Path, par_stem: dict) -> str:
    if par_stem.get(p.stem) == p:
        return f"[[{p.stem}]]"
    rel = p.relative_to(brain.parent).with_suffix("").as_posix()
    return f"[[{rel}|{p.parent.name} {p.stem.replace('Vague_', '')}]]"


def ecrire_liens(brain: Path) -> str:
    notes, par_stem, sortants, _ = graphe(brain)
    cats = {p: categorie(p, meta, brain) for p, meta, _ in notes}
    entrants = defaultdict(set)
    for src, cibles in sortants.items():
        for c in cibles:
            entrants[c].add(src)
    ignorer = {"centre", "dossier"}
    n = 0
    for p, meta, _ in notes:
        if meta.get("type") in ("gtm-hub", "gtm-dossier", "gtm-brain") or cats[p] in ignorer:
            continue
        voisins = [q for q in (entrants[p] | sortants[p])
                   if cats.get(q) not in ignorer and lire(q)[0].get("type") not in ("gtm-hub", "gtm-dossier", "gtm-brain")]
        texte = p.read_text(encoding="utf-8")
        if LIENS_DEBUT in texte:
            avant, reste = texte.split(LIENS_DEBUT, 1)
            apres = reste.split(LIENS_FIN, 1)[1] if LIENS_FIN in reste else ""
            texte = avant.rstrip().removesuffix("## Liens").rstrip() + apres
        if not voisins:
            p.write_text(texte.rstrip() + "\n", encoding="utf-8")
            continue
        groupes = defaultdict(list)
        for q in voisins:
            groupes[LIBELLE_CAT.get(cats[q], "Autres")].append(lien_vers(q, brain, par_stem))
        lignes = [f"- **{g}** : " + ", ".join(sorted(v)) for g, v in sorted(groupes.items())]
        bloc = f"\n\n## Liens\n\n{LIENS_DEBUT}\n" + "\n".join(lignes) + f"\n{LIENS_FIN}\n"
        p.write_text(texte.rstrip() + bloc, encoding="utf-8")
        n += 1
    return f"liens : {n} fiche(s) mises à jour"


CARTE_HTML = r"""<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Carte du GTM Brain</title>
<style>
:root{--bg:#15171c;--panel:#1d2027;--line:#3a3f4b;--txt:#e9e9ee;--muted:#9a9fac}
*{box-sizing:border-box}html,body{margin:0;height:100%;background:var(--bg);color:var(--txt);font:14px/1.4 -apple-system,BlinkMacSystemFont,"Segoe UI",Inter,sans-serif}
#wrap{position:relative;height:100%;overflow:hidden}
svg{width:100%;height:100%;display:block;cursor:grab}
.pill{position:absolute;top:16px;right:16px;display:flex;align-items:center;gap:8px;padding:8px 14px;border:1px solid var(--line);border-radius:999px;background:var(--panel);color:var(--muted)}
.pill i{width:8px;height:8px;border-radius:50%;background:#9be29b;box-shadow:0 0 8px #9be29b}
.title{position:absolute;top:16px;left:16px;font-weight:600;font-size:16px}
.title small{display:block;color:var(--muted);font-weight:400;font-size:12px}
.legend{position:absolute;left:16px;bottom:16px;display:flex;flex-wrap:wrap;gap:6px;max-width:min(760px,calc(100% - 32px))}
.legend button{display:flex;align-items:center;gap:5px;border:1px solid var(--line);background:var(--panel);color:var(--txt);border-radius:999px;padding:3px 8px;font:inherit;font-size:11px;cursor:pointer;opacity:.9}
.legend button.off{opacity:.35}.legend b{width:9px;height:9px;border-radius:50%}
.tip{position:absolute;pointer-events:none;background:var(--panel);border:1px solid var(--line);border-radius:8px;padding:6px 10px;font-size:12px;opacity:0;transition:opacity .1s}
.tip em{color:var(--muted);font-style:normal;display:block}
text.leaf{font-size:10px;fill:#c9c9d1}
text{fill:var(--txt);font-size:11px;paint-order:stroke;stroke:var(--bg);stroke-width:3px;pointer-events:none}
@media (max-width:600px){.legend{display:none}}
</style></head><body><div id="wrap">
<svg id="g"></svg>
<div class="title">GTM Brain<small>__RESUME__</small></div>
<div class="pill"><i></i>Mis à jour le __DATE__</div>
<div class="legend" id="legend"></div>
<div class="tip" id="tip"></div>
</div>
<script src="https://cdnjs.cloudflare.com/ajax/libs/d3/7.8.5/d3.min.js"></script>
<script>
const DATA = __DATA__;
const svg = d3.select("#g"), W = () => innerWidth, H = () => innerHeight;
let showCross = false;
const root = svg.append("g");
svg.call(d3.zoom().scaleExtent([0.2, 4]).on("zoom", e => root.attr("transform", e.transform)));
const cats = Object.fromEntries(DATA.categories.map(c => [c.key, c]));
const deg = {}; DATA.links.forEach(l => { deg[l.source] = (deg[l.source]||0)+1; deg[l.target] = (deg[l.target]||0)+1; });
const R = n => n.cat === "centre" ? 16 : n.cat === "dossier" ? 11 : n.hub ? 8 : 4 + Math.min(4, Math.sqrt(deg[n.id]||1));
const TREE = DATA.links.filter(l => l.tree);
// placement radial : centre, dossiers en cercle, chaque fiche autour de son parent
const byId = Object.fromEntries(DATA.nodes.map(n => [n.id, n]));
const rootNode = DATA.nodes.find(n => n.cat === "centre");
const strat = d3.stratify().id(d => d.id).parentId(d => d.id === rootNode.id ? null : (byId[d.parent] ? d.parent : rootNode.id))(DATA.nodes);
const RAY = Math.min(W(), H() * 0.82) * 0.44, CY = H() * 0.44;
d3.tree().size([2 * Math.PI, RAY]).separation((a, b) => (a.parent === b.parent ? 1 : 2) / a.depth)(strat);
strat.each(h => { const n = h.data, a = h.x - Math.PI / 2, r = h.depth === 0 ? 0 : h.depth === 1 ? RAY * 0.32 : h.depth === 2 ? RAY * 0.62 : RAY * (0.62 + 0.38 * (h.depth - 2) / Math.max(1, strat.height - 2));
  n.tx = W() / 2 + r * Math.cos(a); n.ty = CY + r * Math.sin(a); n.x = n.tx; n.y = n.ty; });
const sim = d3.forceSimulation(DATA.nodes)
  .force("x", d3.forceX(d => d.tx).strength(.35))
  .force("y", d3.forceY(d => d.ty).strength(.35))
  .force("link", d3.forceLink(TREE).id(d => d.id).distance(l => { const c = [l.source.cat, l.target.cat]; return c.includes("centre") ? 150 : (l.source.hub||l.target.hub||c.includes("dossier")) ? 70 : 35; }).strength(.25))
  .force("cross", d3.forceLink(DATA.links.filter(l => !l.tree)).id(d => d.id).strength(0))
  .force("charge", d3.forceManyBody().strength(d => d.cat === "centre" ? -300 : d.hub ? -120 : -25))
  .force("collide", d3.forceCollide(d => R(d) + 3));
const link = root.append("g").selectAll("line").data(DATA.links).join("line")
  .attr("stroke", "#4a4f5c").attr("stroke-width", d => d.tree ? .9 : .6).attr("stroke-opacity", d => d.tree ? .75 : (showCross ? .18 : 0));
const node = root.append("g").selectAll("g").data(DATA.nodes).join("g")
  .call(d3.drag().on("start", (e,d)=>{ if(!e.active) sim.alphaTarget(.3).restart(); d.fx=d.x; d.fy=d.y; })
                 .on("drag", (e,d)=>{ d.fx=e.x; d.fy=e.y; })
                 .on("end", (e,d)=>{ if(!e.active) sim.alphaTarget(0); d.fx=null; d.fy=null; }));
node.append("circle").attr("r", R).attr("fill", d => cats[d.cat].color).attr("stroke", "#15171c").attr("stroke-width", 1.5);
const ETIQUETTE = new Set(["centre", "dossier", "icp", "offre", "campagne"]);
node.filter(d => ETIQUETTE.has(d.cat) || d.hub).append("text").attr("x", d => R(d) + 5).attr("y", 4)
  .attr("class", d => d.hub || d.cat === "centre" || d.cat === "dossier" ? "" : "leaf").text(d => d.label);
const tip = document.getElementById("tip");
node.on("mouseenter", (e, d) => {
  tip.innerHTML = `${d.label}<em>${cats[d.cat].label}${d.statut ? " · " + d.statut : ""}</em>`;
  tip.style.opacity = 1;
  const nb = new Set([d.id]); DATA.links.forEach(l => { if (l.source.id===d.id) nb.add(l.target.id); if (l.target.id===d.id) nb.add(l.source.id); });
  node.attr("opacity", n => nb.has(n.id) ? 1 : .15); link.attr("stroke-opacity", l => l.source.id===d.id||l.target.id===d.id ? 1 : .05).attr("stroke", l => l.source.id===d.id||l.target.id===d.id ? cats[d.cat].color : "#4a4f5c");
}).on("mousemove", e => { tip.style.left = (e.clientX + 14) + "px"; tip.style.top = (e.clientY + 10) + "px"; })
  .on("mouseleave", () => { tip.style.opacity = 0; applyFilter(); link.attr("stroke", "#4a4f5c"); })
  .on("click", (e, d) => { location.href = d.url; });
sim.on("tick", () => {
  link.attr("x1", d => d.source.x).attr("y1", d => d.source.y).attr("x2", d => d.target.x).attr("y2", d => d.target.y);
  node.attr("transform", d => `translate(${d.x},${d.y})`);
});
const off = new Set();
function applyFilter(){ node.attr("opacity", n => off.has(n.cat) ? .08 : 1); link.attr("stroke-opacity", l => off.has(l.source.cat)||off.has(l.target.cat) ? .03 : (l.tree ? .75 : (showCross ? .18 : 0))); }
const cb = document.createElement("button"); cb.textContent = "Liens croisés"; cb.classList.toggle("off", !showCross);
cb.onclick = () => { showCross = !showCross; cb.classList.toggle("off", !showCross); applyFilter(); };
const counts = {}; DATA.nodes.forEach(n => counts[n.cat] = (counts[n.cat]||0)+1);
const leg = document.getElementById("legend");
leg.appendChild(cb);
DATA.categories.filter(c => counts[c.key]).forEach(c => {
  const b = document.createElement("button"); b.innerHTML = `<b style="background:${c.color}"></b>${c.label} ${counts[c.key]}`;
  b.onclick = () => { off.has(c.key) ? off.delete(c.key) : off.add(c.key); b.classList.toggle("off"); applyFilter(); };
  leg.appendChild(b);
});

</script></body></html>
"""


def carte(brain: Path) -> str:
    import json
    from urllib.parse import quote
    notes, par_stem, sortants, aretes = graphe(brain)
    ws = racine_workspace(brain)
    par_chemin_carte = {"/" + p.relative_to(brain.parent).with_suffix("").as_posix(): p for p, _, _ in notes}
    nodes = []
    for p, meta, corps in notes:
        cat = categorie(p, meta, brain)
        m = re.search(r"^# (.+)$", corps, flags=re.M)
        label = p.stem
        for pre in PREFIXES:
            if label.startswith(pre):
                label = joli(label[len(pre):])
        if cat in ("centre", "dossier") or meta.get("type") == "gtm-hub":
            label = (m.group(1) if m else p.stem).strip()
        chemin = p.relative_to(ws).with_suffix("").as_posix()
        parent = None
        if cat == "dossier":
            parent = brain / "GTM-Brain.md"
        elif cat != "centre":
            ref = meta.get("campagne") if cat == "vague" and meta.get("campagne") else meta.get("hub")
            if ref:
                m2 = LIEN.search(str(ref))
                q = resoudre(m2.group(1), par_stem, par_chemin_carte) if m2 else None
                parent = q
            if parent is None:
                dossier = brain / p.relative_to(brain).parts[0]
                parent = dossier / f"{dossier.name}.md"
        nodes.append({"id": str(p), "parent": str(parent) if parent else None, "label": label, "cat": cat, "hub": meta.get("type") == "gtm-hub",
                      "statut": str(meta.get("statut") or ""),
                      "url": f"obsidian://open?vault={quote(ws.name)}&file={quote(chemin)}"})
    ids = {n["id"] for n in nodes}
    arbre = {tuple(sorted((n["id"], n["parent"]))) for n in nodes if n["parent"] in ids}
    links = [{"source": a, "target": b, "tree": True} for a, b in sorted(arbre)]
    links += [{"source": a, "target": b, "tree": False} for a, b in sorted(aretes) if (a, b) not in arbre]
    n_vagues = sum(1 for n in nodes if n["cat"] == "vague")
    resume = f"{len(nodes)} fiches, {len(links)} liens, {n_vagues} vagues"
    data = {"nodes": nodes, "links": links,
            "categories": [{"key": k, "label": lib, "color": c} for k, lib, c in CATEGORIES]}
    html = (CARTE_HTML.replace("__DATA__", json.dumps(data, ensure_ascii=False))
            .replace("__DATE__", AUJOURDHUI.isoformat()).replace("__RESUME__", resume))
    sortie = brain / "Carte-GTM-Brain.html"
    sortie.write_text(html, encoding="utf-8")
    return f"carte : {sortie.name} ({resume})"


# ---------- squelette d'un brain vide ----------

M_LIEN = "[[GTM-Brain/Messages/Messages|Messages]]"
DOSSIERS = [
    ("Offres", "Qu'est-ce que je vends, et qu'est-ce que j'offre pour y amener ?",
     "| Offre | Rôle | Prix | Pour qui | Statut |\n|---|---|---|---|---|\n\n- [[Benefices]]"),
    ("Marche", "Où je joue, et contre qui ? Les preuves, le positionnement et les vraies alternatives, le paysage, les concurrents, les influenceurs que la cible écoute.",
     "- [[Preuves]]\n- [[Positionnement]]\n- [[Paysage]]\n- [[Concurrents]]\n- [[Influenceurs]]"),
    ("Cibles", "À qui je vends ? Un ICP en trois tiers, les exclusions, les requêtes booléennes, le comité d'achat, les anti-personas, les segments jamais testés.",
     "- [[ICP]]\n- [[Exclusions]]\n- [[Requetes-booleennes]]\n- [[Comite-achat]]\n- [[Anti-personas]]\n- [[Angles-morts]]"),
    ("Messages", "Qu'est-ce que je leur dis ? Le tableau problème, cause, conséquence, les douleurs, les objections, les templates et les réponses types.",
     "- [[Probleme-cause-consequence]]\n- [[Douleurs]]\n- [[Objections]]\n- [[Templates]]\n- [[Voix]]\n- [[Reponses-generiques]]"),
    ("Signaux", "Pourquoi maintenant ? Les signaux, leurs points et leur statut, et les mots-clés.",
     "| Signal | Points | Statut | Source | Campagnes |\n|---|---|---|---|---|\n\n- [[Mots-cles]]"),
    ("Outils", "Avec quoi je le fais ? La stack, son état, ses limites et les recettes qui enchaînent les outils.",
     "| Outil | Rôle | Étape | Branchement | État |\n|---|---|---|---|---|\n\n- [[Recettes]]"),
    ("Campagnes", "Qu'est-ce que je lance ? Une campagne est une recette ; chaque lancement daté est une vague.",
     f"{DEBUT}\n_Le script n'a pas encore tourné._\n{FIN}"),
    ("Resultats", "Qu'est-ce qui marche ? Objectifs, tableau de bord, funnel, gagnés et perdus, apprentissages, propositions à valider.",
     f"## Tableau de bord\n\n{DEBUT}\n_Le script n'a pas encore tourné._\n{FIN}\n\n## Fiches\n\n- [[Objectifs]]\n- [[Funnel]]\n- [[Gagnes-perdus]]\n- [[Apprentissages]]\n- [[A-valider]]"),
]
HUBS = [
    ("Offres/Benefices.md", "Bénéfices", "[[Offres]]", "Ce que le client gagne, une fiche `Benefice_` par bénéfice, reliée aux tiers d'ICP."),
    ("Marche/Concurrents.md", "Concurrents", "[[Marche]]", "Une fiche `Concurrent_` par concurrent : qui les choisit, qui nous choisit, comment on gagne en call."),
    ("Marche/Influenceurs.md", "Influenceurs et experts", "[[Marche]]", "Les créateurs que la cible écoute, une fiche `Influenceur_` chacun. Source : la liste du dirigeant."),
    ("Cibles/ICP.md", "ICP", "[[Cibles]]", "Une seule cible, en trois tiers : une fiche `ICP_Tier-<n>_<Qui>-<taille>` par tier.\n\n| Tier | Qui | Taille | Fiche |\n|---|---|---|---|"),
    ("Cibles/Requetes-booleennes.md", "Requêtes booléennes", "[[Cibles]]", "Toutes les recherches booléennes au même endroit : une fiche `Requete_` par tier."),
    ("Messages/Douleurs.md", "Douleurs", M_LIEN, "Une douleur, sa promesse, ses verbatims sourcés."),
    ("Messages/Objections.md", "Objections", M_LIEN, "Ce qu'on entend en call, et la réponse qui marche."),
    ("Messages/Templates.md", "Templates", M_LIEN, f"Les messages réutilisables, classés par résultat.\n\n## Classement\n\n{DEBUT}\n_Le script n'a pas encore tourné._\n{FIN}\n\n## Fiches"),
    ("Signaux/Mots-cles.md", "Mots-clés", "[[Signaux]]", "Ce que les acheteurs écrivent quand ils ont le problème. Une fiche `Mot-cle_` par mot-clé."),
    ("Resultats/Apprentissages.md", "Apprentissages", "[[Resultats]]", "Ce que les chiffres ont appris, en hypothèse ou validé."),
]
PAGES = {
    "Marche/Preuves.md": ("preuves", "[[Marche]]", "# Preuves\n\n## Validées\n\n## Cas clients\n\n## À vérifier avant publication"),
    "Marche/Positionnement.md": ("positionnement", "[[Marche]]", "# Positionnement\n\n## Les vraies alternatives\n\n| Alternative | Ce qui la rend tentante | Pourquoi on gagne |\n|---|---|---|\n| Ne rien faire | | |\n| Recruter un commercial | | |\n| Prendre une agence | | |\n| L'IA seule, avec des tutos | | |\n\n## La carte sur deux axes\n\n## La phrase de positionnement"),
    "Marche/Paysage.md": ("paysage", "[[Marche]]", "# Paysage\n\n| Catégorie | Acteurs | Ce qu'ils gagnent |\n|---|---|---|"),
    "Cibles/Exclusions.md": ("exclusions", "[[Cibles]]", "# Qui on ne cible pas, et comment filtrer\n\n## 1. Exclus de la cible\n\n| Exclu | Comment le repérer dans les données | Appliqué par |\n|---|---|---|\n| Concurrents | | |\n| B2C | | |\n| Pas décisionnaire | | |\n| Trop grande | | |\n\n## 2. Exclus de la liste, même s'ils sont dans la cible\n\n| Exclu | Comment le repérer | Appliqué par |\n|---|---|---|\n| Clients en cours | | |\n| Déjà en discussion | | |\n| Ne plus contacter | | |\n| Doublons | | |\n\n## 3. Comment trier une liste, dans l'ordre\n\n1. Garder les décideurs de la cible.\n2. Retirer les exclus de la cible.\n3. Dédoublonner contre le CRM.\n4. Donner un tier et trier par date du dernier signal."),
    "Cibles/Comite-achat.md": ("comite-achat", "[[Cibles]]", "# Qui décide, qui influence, qui bloque\n\n| Type de compte | Décide | Influence | Peut bloquer |\n|---|---|---|---|"),
    "Cibles/Anti-personas.md": ("anti-personas", "[[Cibles]]", "# Ceux qui passent les filtres mais n'achètent pas\n\n| Profil | Le signe en call |\n|---|---|"),
    "Cibles/Angles-morts.md": ("angles-morts", "[[Cibles]]", "# Segments jamais testés\n\n| Segment | Hypothèse | Campagne qui pourrait tester |\n|---|---|---|"),
    "Messages/Probleme-cause-consequence.md": ("pcc", M_LIEN, "# Problème, cause, conséquence\n\nUn tableau par tier d'ICP, à poser avant chaque campagne et chaque call.\n\n| Ce qu'il dit (symptôme) | Vrai problème | Cause | Conséquences si rien ne change | Importance |\n|---|---|---|---|---|"),
    "Messages/Voix.md": ("voix", M_LIEN, "# Voix\n\nRenvoie aux fichiers de voix du workspace (`02_Contexte/`) sans les recopier."),
    "Messages/Reponses-generiques.md": ("reponses", M_LIEN, "# Réponses types, quel que soit le template\n\n### \"Envoyez-moi une doc\"\n\n### \"C'est combien ?\"\n\n### \"Je ne suis pas la bonne personne\"\n\n### \"Retirez-moi de vos listes\""),
    "Outils/Recettes.md": ("recettes", "[[Outils]]", "# Recettes : la chaîne d'outils de chaque source de leads"),
    "Resultats/Funnel.md": ("funnel", "[[Resultats]]", f"# Funnel\n\n{DEBUT}\n_Le script n'a pas encore tourné._\n{FIN}"),
    "Resultats/Gagnes-perdus.md": ("gagnes-perdus", "[[Resultats]]", "# Gagnés et perdus\n\n| Date | Prospect | Issue | Raison dite | Raison réelle | Campagne d'origine | Call |\n|---|---|---|---|---|---|---|"),
    "Resultats/A-valider.md": ("a-valider", "[[Resultats]]", "# À valider\n\nUne entrée par proposition : fiche visée, changement proposé, pourquoi, statut (en attente, accepte, refuse)."),
}


def init(brain: Path) -> str:
    if (brain / "GTM-Brain.md").exists():
        return f"Un GTM Brain existe déjà dans {brain} : rien n'est écrasé."
    jour = AUJOURDHUI.isoformat()
    crees = 0

    def ecrire(rel, meta, corps):
        nonlocal crees
        p = brain / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        if p.exists():
            return
        ecrire_fiche(p, meta, "\n" + corps.strip() + "\n")
        crees += 1

    for nom, mission, contenu in DOSSIERS:
        ecrire(f"{nom}/{nom}.md", {"type": "gtm-dossier", "maj": jour},
               f"# {nom}\n\n## Mission\n\n{mission}\n\n## Cadre\n\n## Contenu\n\n{contenu}\n\n## Où on en est\n\n- Dossier créé par /gtm-brain le {jour}.\n\n## Key Notes\n\n- [[GTM-Brain]]")
        (brain / nom / "_log.md").write_text(f"# _log\n\n- {jour} : création du dossier\n", encoding="utf-8")
    for rel, titre, parent, texte in HUBS:
        ecrire(rel, {"type": "gtm-hub", "hub": parent, "maj": jour}, f"# {titre}\n\n{texte}\n\nHub : {parent}")
    for rel, (typ, parent, corps) in PAGES.items():
        ecrire(rel, {"type": typ, "hub": parent, "source": "", "maj": jour}, corps)
    ecrire("Resultats/Objectifs.md",
           {"type": "objectifs", "hub": "[[Resultats]]", "source": "", "maj": jour,
            "objectifs": {"rdv_semaine": None, "signatures_mois": None, "ca_mensuel": None, "taux_rdv_signature": None, "contacts_semaine_max": None},
            "reel": {"rdv_semaine": None, "signatures_mois": None, "ca_mensuel": None}},
           f"# Objectifs d'acquisition et de vente\n\nLe dirigeant fixe les objectifs ; /gtm-gardener met à jour le réel chaque semaine.\n\n## Le calcul\n\n{DEBUT}\n_Le script n'a pas encore tourné._\n{FIN}\n\nHub : [[Resultats]]")
    dossiers = "\n".join(f"{i}. [[{n if n != 'Messages' else 'GTM-Brain/Messages/Messages|Messages'}]] : {m.split(' ?')[0]} ?" for i, (n, m, _) in enumerate(DOSSIERS, 1))
    try:
        chemin = brain.relative_to(racine_workspace(brain)).as_posix()
    except ValueError:
        chemin = str(brain)
    ecrire("GTM-Brain.md", {"type": "gtm-brain", "chemin": chemin, "setup": jour, "maj": jour},
           f"# GTM-Brain\n\n## Mission\n\nTenir la stratégie go-to-market, les campagnes et ce qui marche, pour décider chaque semaine de la prochaine campagne.\n\n"
           f"## Le cap\n\nVoir [[Objectifs]].\n\n## La stratégie en une page\n\n| | |\n|---|---|\n| Ce que je vends | [[Offres]] |\n| À qui | [[ICP]] |\n| Leurs douleurs | [[Douleurs]] |\n| Mes signaux chauds | [[Signaux]] |\n| Campagnes actives | [[Campagnes]] |\n| Ce qu'on a appris | [[Apprentissages]] |\n| À valider | [[A-valider]] |\n\n"
           f"## Les dossiers\n\n{dossiers}\n\nCarte visuelle : `Carte-GTM-Brain.html`.\n\n## Réglages\n\n## Cadre\n\n## Où on en est\n\n- Brain créé le {jour}, à remplir par /gtm-brain depuis la stratégie.\n\n## Key Notes\n")
    (brain / "_log.md").write_text(f"# _log\n\n- {jour} : création du GTM Brain\n", encoding="utf-8")
    return f"init : {crees} fichier(s) créés dans {brain}"


# ---------- main ----------

def main(argv: list[str]) -> int:
    if len(argv) < 3 or argv[1] not in ("init", "analyse", "sante", "releve", "liens", "carte"):
        print(__doc__)
        return 1
    brain = Path(argv[2]).expanduser().resolve()
    if argv[1] == "init":
        brain.mkdir(parents=True, exist_ok=True)
        print(init(brain))
        return 0
    if not brain.is_dir():
        print(f"Dossier introuvable : {brain}")
        return 1
    if argv[1] == "releve":
        if len(argv) < 4 or not Path(argv[3]).exists():
            print("Usage : gtm_brain.py releve <brain> <releve.json> [--creer] [--dry-run]")
            return 1
        print(appliquer_releve(brain, Path(argv[3]), "--creer" in argv, "--dry-run" in argv))
        return 0
    if argv[1] == "liens":
        print(ecrire_liens(brain))
        return 0
    if argv[1] == "carte":
        print(carte(brain))
        return 0
    if argv[1] == "analyse":
        blocs = analyser(brain)
        if "--dry-run" in argv:
            for k, v in blocs.items():
                print(f"\n===== {k}\n{v}")
            return 0
        for rel, bloc in blocs.items():
            print(ecrire_bloc(brain / rel, bloc))
        return 0
    alertes = sante(brain)
    if not alertes:
        print("Santé : rien à signaler.")
        return 0
    ordre = ["STRUCTURE", "FRONTMATTER", "LIEN", "TIRET", "VAGUE", "OUTIL", "A-VALIDER", "A VERIFIER"]
    alertes.sort(key=lambda a: next((i for i, o in enumerate(ordre) if a.startswith(o)), 99))
    print(f"Santé : {len(alertes)} point(s)\n")
    print("\n".join(alertes))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
