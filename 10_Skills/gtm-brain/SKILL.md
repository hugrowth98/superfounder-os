---
name: gtm-brain
description: "Lance /gtm-brain. Crée et installe le GTM Brain d'un dirigeant : le dossier Obsidian au format du workspace (une note au nom de chaque dossier et un _log.md), découpe la stratégie de /gtm-strategy en fiches (offre, concurrents, influenceurs, ICP en 3 tiers, requêtes booléennes, douleurs, objections, templates, signaux, outils, campagnes, vagues), importe les campagnes passées, teste les outils branchés, calcule le premier tableau de bord, génère la carte visuelle et fait le bilan de santé. Ensuite /gtm-gardener (chaque lundi) et /done le font vivre. Se déclenche sur /gtm-brain, GTM brain, installer mon GTM Brain, créer mon GTM brain, bilan de santé du GTM brain, importer mes campagnes dans le brain."
user-invocable: true
---

# GTM Brain

Tu construis le GTM Brain : un dossier qui tient la stratégie go-to-market, les campagnes et ce qui marche. Les rituels du workspace le font vivre ensuite. Un brain mal rangé dès le départ ne se rattrape pas : suis la structure à la lettre.

## Avant de commencer

1. Lis `references/gtm-brain-structure.md` en entier. Chaque fiche que tu écris suit un format de ce fichier.
2. Cherche un GTM Brain existant (`GTM-Brain.md`). S'il existe, tu es en mode **reprise** : ne recrée rien, complète ce qui manque et passe à l'étape 7.
3. Cherche la stratégie : le fichier `GTM-Strategie_*.md` le plus récent. S'il n'existe pas, propose de lancer `/gtm-strategy` d'abord et arrête-toi.

## Étape 1 : les réglages

Confirme avec le dirigeant, en une question groupée :
- l'emplacement du brain (par défaut `05_Departements/Go-to-Market/GTM-Brain/`) ;
- le CRM, l'outil d'envoi, les sources de leads ;
- l'objectif chiffré (repris de la stratégie si elle le donne).

## Étape 2 : créer la structure

Le script crée le squelette complet : les 8 dossiers avec leur note et leur `_log.md`, les hubs, les pages à remplir (exclusions, problème-cause-conséquence, positionnement, objectifs...) et `GTM-Brain.md`. Il n'écrase jamais un fichier existant.

```bash
python3 10_Skills/gtm-brain/scripts/gtm_brain.py init "<chemin du brain>"
python3 10_Skills/gtm-brain/scripts/gtm_brain.py sante "<chemin du brain>"
```

Si une note du brain porte le même nom qu'une note ailleurs dans le workspace (souvent `Messages`), garde les liens par chemin que le squelette utilise déjà.

## Étape 3 : découper la stratégie en fiches

Prends chaque section du fichier de stratégie et écris la fiche correspondante, au bon format, avec ses champs de frontmatter et sa source :

| Section de la stratégie | Fiche(s) |
|---|---|
| Le cap | `GTM-Brain.md` (Le cap, La stratégie en une page) |
| Objectifs | `Resultats/Objectifs.md` : frontmatter `objectifs` (cibles) et `reel`, tableau lisible, bloc calculé par le script |
| Offres | `Offres/Offres.md` (l'échelle) + `Offres/Offre_<Nom>.md` par offre, reliée à ses tiers |
| Bénéfices | hub `Offres/Benefices.md` + `Offres/Benefice_<Nom>.md` |
| Preuves, Positionnement, Paysage | `Marche/Preuves.md`, `Positionnement.md`, `Paysage.md` |
| Problème, cause, conséquence | `Messages/Probleme-cause-consequence.md` |
| Concurrents | hub `Marche/Concurrents.md` + `Marche/Concurrent_<Nom>.md` |
| Influenceurs et experts | hub `Marche/Influenceurs.md` + `Marche/Influenceur_<Nom>.md` |
| Requêtes booléennes | hub `Cibles/Requetes-booleennes.md` + `Cibles/Requete_<Nom>.md` |
| ICP | hub `Cibles/ICP.md` (tableau des tiers) + une fiche par tier, nommée et titrée avec son nom court : `ICP_Tier-1_<Qui>-<taille>.md` (exemple : `ICP_Tier-1_CEO-20-200.md`, titre `Tier 1 · CEO 20-200 salariés`) |
| Exclusions, Comité d'achat, Anti-personas, Angles morts | les fichiers du même nom dans `Cibles/` |
| Douleurs, Objections | hubs `Messages/Douleurs.md`, `Messages/Objections.md` + `Douleur_<Nom>.md`, `Objection_<Nom>.md` |
| Templates existants | hub `Messages/Templates.md` (avec les marqueurs du classement) + `Messages/Template_<Nom>.md` |
| Voix | `Messages/Voix.md` (renvoie aux fichiers de voix du workspace sans les recopier) |
| Catalogue, Mots-clés | hub `Signaux/Signaux.md` + `Signal_<Nom>.md` ; hub `Signaux/Mots-cles.md` + `Mot-cle_<Nom>.md` |
| Stack, Recettes | hub `Outils/Outils.md` + `Outil_<Nom>.md` (un par outil), `Outils/Recettes.md` |
| Campagnes de départ | `Campagnes/<Nom>/<Nom>.md` + `_log.md`, statut `brouillon` |
| Contradictions, Questions ouvertes | `Resultats/A-valider.md` |

Relie tout : chaque fiche a son `hub` (le hub de sa nature), chaque tier d'ICP pointe vers ses douleurs et sa requête, chaque campagne vers son tier, son signal, sa douleur, sa requête, sa recette et ses templates, chaque signal vers son outil. La section Contenu de chaque note de dossier liste ses hubs, chaque hub liste ses fiches.

## Étape 4 : importer l'historique

Pour chaque campagne déjà lancée (fichiers de messages, listes datées, outil d'envoi) :
1. Rattache-la à une campagne existante ou crée-la (statut `terminee` si elle est finie).
2. Écris une `Vague_YYYY-MM-DD.md` avec les chiffres connus. Si les chiffres ne sont pas trouvables, laisse les champs vides et mets `a_verifier: true`.
3. Convertis le message envoyé en `Template_` et ajoute la vague à `utilise_dans`.

Ne lis un outil d'envoi ou un CRM qu'en lecture. Aucun envoi, aucune modification de campagne.

## Étape 5 : tester les outils

Pour chaque outil de `Outils.md` : vérifie s'il est branché (MCP chargé, clé présente dans un `.env`, sans jamais afficher la clé), puis fais un appel gratuit en lecture si l'outil en a un (solde de crédits, liste des campagnes). Mets à jour la colonne État et la fiche `Outil_`. Un appel payant demande un oui.

## Étape 6 : le premier tableau de bord

```bash
python3 10_Skills/gtm-brain/scripts/gtm_brain.py analyse "<chemin du brain>"
```

Le script écrit les tableaux de `Resultats/Resultats.md`, le funnel, le classement des templates, le tableau des campagnes et le calcul des objectifs (écart, contacts par semaine nécessaires), entre les marqueurs `<!-- gtm:debut -->` et `<!-- gtm:fin -->`. Ne réécris jamais ces chiffres à la main.

## Étape 6 bis : les liens et la carte

```bash
python3 10_Skills/gtm-brain/scripts/gtm_brain.py liens "<chemin du brain>"
python3 10_Skills/gtm-brain/scripts/gtm_brain.py carte "<chemin du brain>"
```

`liens` écrit en bas de chaque fiche ce qui pointe vers elle. `carte` génère `Carte-GTM-Brain.html` : le centre, les dossiers, les hubs et les fiches en arbre radial, les liens croisés au survol, un clic ouvre la fiche dans Obsidian. À ouvrir dans un navigateur (servie en local si les scripts sont bloqués en fichier).

## Étape 7 : bilan de santé

```bash
python3 10_Skills/gtm-brain/scripts/gtm_brain.py sante "<chemin du brain>"
```

Corrige ce qui est structurel (note ou log manquant, `hub` absent, lien mort). Le reste (fiches à vérifier, sections vides) va dans "Où on en est" de `GTM-Brain.md` comme prochaines étapes.

## Étape 8 : brancher les rituels

`/gtm-gardener` et `/done` font vivre le brain (section "La vie du brain" de la structure).
1. Vérifie que chaque vague importée porte `outil` et `id_outil` : sans eux, le gardener ne peut pas la mettre à jour.
2. Propose au dirigeant la tâche planifiée du gardener le lundi matin (prompt dans `10_Skills/gtm-gardener/SKILL.md`, section "Planifier"). Ne la crée qu'après son oui.
3. Vérifie si le SKILL.md de `/done` mentionne déjà le GTM Brain. Sinon, propose le diff qui ajoute un paragraphe renvoyant à la section "La vie du brain". N'écris ce diff qu'après son oui.

## Étape 9 : passation

Écris "Où on en est" de `GTM-Brain.md` et une ligne dans chaque `_log.md` touché. Puis dis au dirigeant, en peu de lignes :
- ce que contient le brain (nombre de fiches par dossier) ;
- les trois trous les plus importants ;
- les contradictions en attente dans `A-valider.md` ;
- la seule prochaine action (en général : lancer la première vague de la campagne la plus chaude).

Termine par le lien cliquable vers `GTM-Brain.md`.

## Relancer

- **Reprise** : `/gtm-brain` sur un brain existant ne recrée rien. Il complète, réimporte les campagnes nouvelles, refait l'étape 5 à 7.
- **Après une revue** (`/gtm-strategy` en mode revue) : il applique les propositions acceptées de `A-valider.md` aux fiches concernées.

## Règles

- Le brain ne contient ni clé, ni mot de passe, ni email ou téléphone de prospect.
- Aucun envoi, aucune campagne activée, aucun crédit payant sans un oui explicite.
- Ne touche pas aux fichiers en dehors du dossier du brain, sauf les SKILL.md des rituels après validation.
- Pas de tiret cadratin ni demi-cadratin.
