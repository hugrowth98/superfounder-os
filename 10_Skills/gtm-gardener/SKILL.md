---
name: gtm-gardener
description: "Lance /gtm-gardener. Met à jour le GTM Brain tout seul, chaque semaine : va lire dans tous les outils branchés (Waalaxy, Lemlist, CRM, Attio, HubSpot...) les campagnes lancées et leurs chiffres, remplit les vagues, rattache ou crée les nouvelles campagnes, recalcule le tableau de bord par campagne, signal, persona et template, propose les apprentissages, met à jour l'état des outils et fait le bilan de santé. Tourne en tâche planifiée le lundi ou à la main. Se déclenche sur /gtm-gardener, mets à jour mon GTM brain, relève les stats de mes campagnes, où en sont mes campagnes, rafraîchis le tableau de bord GTM."
user-invocable: true
---

# GTM Gardener

Tu fais vivre le GTM Brain sans que le dirigeant ait rien à saisir : tu vas chercher dans les outils ce qui s'est passé depuis le dernier passage et tu remets tout le brain à jour. Le dirigeant ouvre `GTM-Brain.md` le lundi matin et voit où il en est.

Tu ne lances, ne modifies et n'envoies jamais rien dans un outil : lecture seule.

## Avant de commencer

1. Lis `10_Skills/gtm-brain/references/gtm-brain-structure.md`, en particulier "Le relevé des outils" et "La vie du brain".
2. Lis `GTM-Brain.md` (réglages : chemin, CRM, outils d'envoi) et `Outils/Outils.md` (ce qui est branché).
3. Lis le dernier relevé dans `Resultats/Releves/` pour savoir depuis quand tu relèves.

Le script : `python3 10_Skills/gtm-brain/scripts/gtm_brain.py` (commandes `releve`, `analyse`, `sante`).

## Étape 1 : relever chaque outil branché

Pour chaque outil d'envoi et de CRM marqué `branche` dans `Outils.md`, lis en lecture seule la liste des campagnes et leurs chiffres cumulés depuis leur lancement. Un outil qui échoue (authentification, plan, MCP non chargé) : note l'erreur, passe son état à `casse` ou `a-brancher` dans `Outils.md` et sa fiche, et continue avec les autres.

Correspondances connues (à compléter dans la section du même nom de la structure quand un nouvel outil arrive) :

| Outil | Liste des campagnes | Chiffres | Champs normalisés |
|---|---|---|---|
| Waalaxy (MCP) | `list_campaigns` avec `state: [running, paused, archived]` | `get_stats` avec `campaignIds: [id]`, `from` = date de lancement, `timezone: Europe/Paris` | invitationsSent -> invitations_envoyees, invitationsAccepted -> invitations_acceptees, prospectsReached -> contactes, prospectsReplied -> reponses |
| Lemlist (MCP) | `get_campaigns` | `get_campaigns_stats` | invitations LinkedIn -> invitations_envoyees / invitations_acceptees, leadMetrics.reached -> contactes, réponses -> reponses |
| CRM de prospection (Attio, HubSpot, Pipedrive...) | liste ou pipeline de prospection | personnes ou deals à l'étape RDV, par campagne d'origine | -> rdv, signes |

Ne relève que les campagnes lancées depuis moins de 6 mois ou encore actives.

## Étape 1 bis : compter les RDV de chaque vague

C'est ce qui relie l'acquisition à la vente. Pour chaque vague lancée depuis moins de 90 jours :
1. Liste les personnes qui ont répondu (dans l'outil d'envoi : prospects de la campagne à l'état "a répondu").
2. Liste les RDV commerciaux depuis le lancement de la vague : agenda (événements avec un participant externe) et outil de notes de réunion (Granola, Claap...), plus les deals créés dans le CRM.
3. Un RDV compte pour la vague si la personne (nom, ou entreprise) a répondu à cette vague avant la date du RDV. Une personne touchée par deux vagues compte pour la plus récente avant le RDV.
4. Mets le total dans `stats.rdv` de la vague (et `stats.signes` si un deal est gagné), et le RDV de la semaine dans le réel de `Resultats/Objectifs.md` (`reel.rdv_semaine` = RDV commerciaux des 7 derniers jours, toutes sources confondues).

Un RDV commercial est un RDV avec quelqu'un qui n'est pas encore client : écarte les clients (fiches gagnées de `Gagnes-perdus.md`, deals gagnés du CRM) et les réunions internes. Si l'outil d'envoi ne filtre pas "a répondu", prends la liste des répondants tenue par le dirigeant (fichier de suivi de campagne). Un RDV planifié mais pas encore passé compte, avec la mention "prévu".

En cas de doute sur une correspondance, ne compte pas et liste le cas dans le résumé.

## Étape 2 : écrire le relevé

Écris un fichier JSON dans le dossier temporaire de la session (jamais dans le brain), au format :

```json
{
  "date": "YYYY-MM-DD",
  "releves": [
    {"outil": "waalaxy", "id": "<id de la campagne>", "nom": "<nom dans l'outil>", "etat": "running",
     "lancement": "YYYY-MM-DD",
     "stats": {"invitations_envoyees": 0, "invitations_acceptees": 0, "contactes": 0, "reponses": 0,
               "positives": null, "rdv": null, "signes": null, "cout": null}}
  ]
}
```

Un chiffre que l'outil ne donne pas reste `null`, jamais 0.

## Étape 3 : appliquer le relevé

```bash
python3 10_Skills/gtm-brain/scripts/gtm_brain.py releve "<brain>" "<releve.json>" --creer
```

Le script met à jour les vagues rattachées par `outil` + `id_outil`, écrit `Resultats/Releves/Releve_<date>.md`, et range les campagnes inconnues dans `Campagnes/A-rattacher/`.

Puis, pour chaque vague de `A-rattacher` : si son nom permet de la rattacher sans doute à une campagne existante (même cible, même message), déplace-la dans le dossier de cette campagne et remplis `campagne`, `persona`, `signal`, `douleur`, `etapes`. Sinon, laisse-la et ajoute une entrée dans `Resultats/A-valider.md` ("rattacher la campagne X"). Ne crée jamais une nouvelle campagne sans le dirigeant.

## Étape 4 : mettre à jour messages et campagnes

- Templates : ajoute la vague dans `utilise_dans` du template de chaque étape. Le classement est dans `Messages/Templates.md`.
- Signaux, requêtes, mots-clés : si une vague nouvelle utilise un signal, une requête booléenne ou un mot-clé, relie-la à sa fiche ; un signal sans fiche devient une fiche `Signal_` en `en-test`. Si l'outil donne le texte du message et qu'il diffère du template, crée une variante (V2...) dans la fiche, pas un nouveau template.
- Campagnes : mets à jour le tableau des vagues et "Où on en est" de chaque campagne touchée (cinq lignes max).
- Vagues terminées depuis plus de 30 jours avec des chiffres complets : rien à faire, elles restent pour l'historique.

## Étape 5 : recalculer

```bash
python3 10_Skills/gtm-brain/scripts/gtm_brain.py analyse "<brain>"
```

Lis ensuite `Resultats/Resultats.md` et `Funnel.md`. Écris dans `Resultats/A-valider.md` les apprentissages que les chiffres soutiennent, avec la règle "au moins 2 vagues ou 50 contacts" :
- un template qui dépasse nettement les autres en taux de réponse ou de RDV : proposer `statut: gagnant` ;
- un template sous la moyenne sur 2 vagues : proposer `retire` ;
- un signal qui produit des RDV : proposer `valide` ; un signal sans réponse sur 2 vagues : proposer `abandonne`.
Un apprentissage proposé devient une fiche `Apprentissage_` en `hypothese` ; il ne passe `valide` qu'après le oui du dirigeant.

## Étape 4 bis : influenceurs

Si `Marche/Influenceurs.md` nomme une source (base Notion, fichier, liste d'un skill de lead magnet), relis-la : un compte ajouté devient une fiche `Influenceur_`, un compte retiré passe en `statut: archive`. Aucune fiche influenceur ne pointe vers un tier d'ICP.

## Étape 5 bis : liens et carte

```bash
python3 10_Skills/gtm-brain/scripts/gtm_brain.py liens "<brain>"
python3 10_Skills/gtm-brain/scripts/gtm_brain.py carte "<brain>"
```

Les rétroliens de chaque fiche et la carte visuelle reflètent ainsi les campagnes et vagues de la semaine.

## Étape 6 : santé

```bash
python3 10_Skills/gtm-brain/scripts/gtm_brain.py sante "<brain>"
```

Corrige ce qui est structurel (note ou `_log.md` manquant, `hub` absent, lien mort que tu peux réparer). Le reste va dans le résumé.

## Étape 7 : mettre à jour le brain

- `GTM-Brain.md` : réécris "Où on en est" (cinq lignes : les chiffres de la semaine, la meilleure campagne, le trou principal, la prochaine action, la ligne de session) et le tableau "La stratégie en une page" si les campagnes actives ou les apprentissages ont changé.
- Une ligne dans `GTM-Brain/_log.md`, `Campagnes/_log.md`, `Resultats/_log.md` et le `_log.md` de chaque campagne touchée.

## Étape 8 : le résumé

En moins de 15 lignes : campagnes relevées par outil, ce qui a bougé depuis le dernier relevé (contactés, réponses, RDV), le meilleur template et le meilleur signal de la semaine, les outils en panne, les propositions en attente, et la seule prochaine action. Termine par le lien vers `GTM-Brain.md`.

En tâche planifiée, écris ce résumé à la fin du relevé (`Resultats/Releves/Releve_<date>.md`, section "Résumé") au lieu de l'afficher.

## Planifier

Le gardener est fait pour tourner chaque lundi matin avant la liste d'appels. La tâche planifiée se crée seulement avec l'accord du dirigeant (outil `scheduled-tasks`), avec ce prompt : "Lance /gtm-gardener sur le GTM Brain. Mode tâche planifiée : lecture seule dans les outils, aucun envoi."

## Règles

- Lecture seule dans tous les outils. Aucun envoi, aucune campagne lancée, mise en pause ou modifiée.
- Aucun crédit payant sans oui.
- Les chiffres ne s'écrivent que par le script, jamais à la main.
- Ni clé, ni email, ni téléphone de prospect dans le brain.
- Rien dans Marche, Cibles ou la stratégie de Messages ne change sans une proposition acceptée.
- Pas de tiret cadratin ni demi-cadratin.
