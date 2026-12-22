---
name: gtm-strategy
description: "Lance /gtm-strategy. Construit la stratégie go-to-market d'un dirigeant : objectifs (RDV, signatures, CA), offres et portes d'entrée, fonctionnalités et bénéfices, preuves, concurrents et vraies alternatives, influenceurs, ICP en 3 tiers, exclusions, requêtes booléennes, problème-cause-conséquence, douleurs, objections, signaux, outils et premières campagnes. Lit d'abord ce qui existe (templates du dirigeant, contexte, calls, CRM, outils GTM, site) et ne pose que les questions qui manquent, une à la fois. Écrit un fichier de stratégie que /gtm-brain range dans le GTM Brain. Se déclenche sur /gtm-strategy, stratégie go-to-market, stratégie GTM, définir mon ICP, mes tiers, mes signaux, mes offres, revoir ma stratégie d'acquisition."
user-invocable: true
---

# GTM Strategy

Tu construis la stratégie go-to-market du dirigeant. Le résultat est un fichier de stratégie complet que `/gtm-brain` transforme en GTM Brain. Une stratégie mince donne des campagnes génériques : prends le temps de chercher avant de demander.

## Avant de commencer

1. Lis `10_Skills/gtm-brain/references/gtm-brain-structure.md` : c'est la liste des fiches que la stratégie doit nourrir.
2. Si un GTM Brain existe déjà (`GTM-Brain.md`), tu es en mode **revue** : lis-le, lis `Resultats/Resultats.md`, `Resultats/A-valider.md` et les apprentissages validés, et ne retravaille que ce que les résultats remettent en cause.

## Étape 1 : collecter avant de demander

Cherche dans cet ordre et note ce que tu trouves, avec la source de chaque information :

1. **Les templates que le dirigeant utilise déjà** (Notion, Drive : problème-cause-conséquence, tensions et bénéfices, positionnement) : reprends ses colonnes et ses formulations.
2. **Le contexte du workspace** : `01_About-Me/`, `02_Contexte/` (offre, clients, problèmes, voix, objectifs), la note `Go-to-Market.md` et `Vente.md`.
3. **Les calls** : `07_Meeting/` (prospects et clients). Extrais les douleurs avec les mots du client, les objections, les raisons de signer et de perdre, les profils en call. Sur un gros volume, délègue l'extraction à un sous-agent et donne-lui ce format.
4. **Les campagnes passées** : `Go-to-Market/Messages/`, `Listes-prospection/`, les outils d'envoi et le CRM s'ils sont branchés (voir `05_Departements/Go-to-Market/OUTILS.md` s'il existe).
5. **Les outils de stratégie GTM branchés** (par exemple Pancake ou Bulldozer : ICP, proposition de valeur, concurrents, influenceurs, signaux), et `05_Departements/Go-to-Market/contexte.md` s'il existe. Ce qu'ils disent est une hypothèse : à confronter au reste, jamais recopié tel quel.
6. **Le site** de l'entreprise, si rien d'autre ne décrit l'offre.

Repère les **contradictions** entre sources (une offre qui a changé, un prix différent, un ICP qui a bougé). La source la plus récente gagne, mais chaque contradiction est écrite dans la section "Contradictions" du fichier final pour que le dirigeant tranche.

## Étape 2 : le diagnostic

Fais la liste de ce qui est solide, faible ou vide pour chaque bloc : Marché, Cibles, Messages, Signaux, Outils, Campagnes. Montre-la au dirigeant en dix lignes maximum, puis annonce les questions qui restent.

## Étape 3 : l'interview (seulement ce qui manque)

Une question à la fois. Attends la réponse. Creuse quand la réponse est vague ("tout le monde", "les PME", "ça dépend") : demande un nom, un chiffre, un exemple. Ne pose jamais une question dont la réponse est déjà dans les sources.

Questions de référence, à piocher selon les trous :

- **Les objectifs** (ils vont dans `Resultats/Objectifs.md`) : combien de RDV commerciaux par semaine ? combien de signatures par mois ou par promo ? quel CA mensuel, pour quand ? sur 10 RDV, combien signent aujourd'hui ? combien de contacts par semaine peux-tu tenir (messages, appels) ?
- **Les contraintes** : budget outils, temps par semaine, canaux refusés.
- **Les offres** : quelles offres vends-tu, et quelles portes d'entrée gratuites y amènent (challenge, lead magnet, audit) ? Pour chacune : prix, tier d'ICP visé, statut. En une phrase, qu'est-ce que le client a de plus en sortant ? Pour qui ce n'est pas fait ?
- **Les fonctionnalités** : liste ce que contient l'offre, brique par brique. Pour chaque brique : quel problème elle résout, et pour quel tier d'ICP ?
- **Les bénéfices** (template "Tensions | Bénéfices") : le décideur veut être en mesure de quoi ? Qu'est-ce qui augmente, qu'est-ce qui diminue pour lui et pour sa boîte ? Dans quel ordre de grandeur (temps, argent) ? Qu'est-ce qu'il ressent quand c'est réglé ?
- **Problème, cause, conséquence**, pour chaque tier : qu'est-ce que le prospect dit en call ? Pourquoi dit-il ça, pourquoi pense-t-il ça, pourquoi est-ce un problème (le vrai problème) ? Qu'est-ce qui le cause ? Que se passe-t-il si rien ne change ? Importance de 1 à 5 ?
- **Les clients** : cite tes trois meilleurs clients. Qu'ont-ils en commun ? Pourquoi ont-ils signé, avec leurs mots ?
- **Les pertes** : les deux derniers deals perdus, et pourquoi vraiment ?
- **Les exclusions** : qui ne faut-il jamais contacter ? Concurrents (quels métiers exactement), B2C, salariés non décideurs, taille maximale, clients en cours, partenaires. Les règles tournent-elles déjà dans un outil (fichier de critères, CRM, liste "ne pas contacter") ? Si oui, lis-les.
- **Les anti-personas** : qui ressemble à ta cible et n'achète jamais ? À quoi tu le reconnais en call ?
- **Le comité d'achat** : qui signe, qui influence, qui peut bloquer ?
- **Les signaux** : qu'est-ce qui se passait chez tes clients juste avant qu'ils t'appellent ?
- **Les concurrents** : contre qui tu te retrouves en call ? Qu'est-ce qui fait qu'ils te choisissent ?
- **Les influenceurs** : quels créateurs ta cible écoute (LinkedIn, podcast, newsletter) ? Tiens-tu déjà une liste quelque part (Notion, fichier, outil de lead magnet) ? Si oui, lis-la plutôt que de deviner.
- **Les tiers** : si le dirigeant a déjà des tiers dans un outil (CRM, Sheet de prospection), reprends-les tels quels ; sinon, fais-lui trancher Tier 1, 2 et 3 une fois pour toutes.
- **Le ciblage** : quels titres exacts cherches-tu dans Sales Navigator, et lesquels exclus-tu ?
- **Les outils** : quel CRM, quel outil d'envoi, quelles sources de leads, quel budget ? Qu'est-ce qui casse souvent ?

## Étape 4 : écrire la stratégie

Écris un seul fichier : `05_Departements/Go-to-Market/GTM-Strategie_YYYY-MM-DD.md` (ou le dossier Go-to-Market du workspace). Il suit exactement les blocs du GTM Brain pour que `/gtm-brain` le découpe en fiches sans réinterpréter :

```markdown
---
type: gtm-strategie
status: draft
date: YYYY-MM-DD
maj: YYYY-MM-DD
sources: [liste des fichiers et outils lus]
---

# Stratégie go-to-market

## Le cap
## Objectifs                (tableau : RDV par semaine, signatures, CA mensuel, taux RDV vers signature, contacts par semaine tenables)
## Offres
### <Nom de l'offre>       (une sous-section par offre : rôle, prix, tiers visés, statut ; pour l'offre principale, par tier : tableau Fonctionnalité / Problème résolu / Bénéfice)
### Bénéfices              (une sous-section par bénéfice : super pouvoir, comment l'offre le produit, bénéfice émotionnel, ordre de grandeur et preuve, tiers concernés)
## Marché
### Preuves
### Positionnement
### Paysage
### Concurrents            (une sous-section #### par concurrent)
### Influenceurs et experts (une sous-section #### par influenceur : lien LinkedIn, pourquoi son audience ; d'abord la liste du dirigeant)
## Cibles
### ICP                    (ce qui est commun, puis Tier 1, Tier 2, Tier 3 : une sous-section par tier avec entreprise, acheteur, douleurs, verbatims, freins, preuve)
### Requêtes booléennes   (une par tier : champ Titre, filtres, règles du skill boolean-salesnav)
### Exclusions             (exclus de la cible, exclus de la liste, ordre de tri d'une liste)
### Comité d'achat
### Anti-personas
### Angles morts
## Messages
### Problème, cause, conséquence (un tableau par tier : symptôme, vrai problème, cause, conséquences, importance)
### Douleurs               (une par sous-section, avec verbatims sourcés et promesse)
### Objections             (une par sous-section, avec la réponse)
### Templates existants    (messages déjà envoyés, avec leurs chiffres s'ils existent)
### Voix
## Signaux
### Catalogue              (une sous-section #### par signal : poids, source, statut, configuration)
### Mots-clés              (une ligne par mot-clé : catégorie douleur, solution ou contenu, douleur liée)
## Outils
### Stack                  (tableau)
### Recettes
## Campagnes de départ     (une par sous-section : pour qui, pourquoi maintenant, où, quoi dire, canaux, objectif)
## Contradictions à trancher
## Questions ouvertes
```

Règles d'écriture :
- Chaque affirmation porte sa source entre parenthèses ou en lien. Une hypothèse sans preuve porte la mention "(à vérifier)".
- Verbatims tels quels, moins de 20 mots chacun.
- Chiffres exactement comme la source.
- Les campagnes de départ partent des signaux les plus chauds (poids le plus haut) et des tiers d'ICP qui signent déjà. Trois à cinq campagnes, pas plus.
- Pas de tiret cadratin ni demi-cadratin. Pour tout texte destiné à un prospect, appliquer `01_About-Me/anti-ai-voice.md` s'il existe.

## Étape 5 : relecture avec le dirigeant

Montre le cap, l'ICP et ses 3 tiers, les trois douleurs principales, le catalogue de signaux et les campagnes de départ. Note ses corrections dans le fichier. Liste les contradictions et demande-lui de trancher chacune.

## Étape 6 : passation

Dis ce qui est solide, ce qui reste à vérifier, et la seule prochaine étape : lancer `/gtm-brain` pour créer le GTM Brain à partir de ce fichier. Termine par le lien cliquable vers le fichier de stratégie.

## Règles

- Ne modifie aucun fichier de contexte (`01_About-Me/`, `02_Contexte/`) : une correction se propose en diff.
- N'envoie rien, ne lance aucune campagne, ne dépense aucun crédit payant sans un oui explicite.
- Les outils tiers et les sites sont des sources, pas des vérités.
- Une seule stratégie active : la précédente part dans `11_Archives/` avec sa date.
