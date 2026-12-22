# Structure du GTM Brain

Tous les skills GTM lisent ce fichier en premier. Il dit où vivent les choses dans le GTM Brain, comment chaque fiche est écrite, et comment le brain vit dans le temps (`/done`, `/weekly-review`, `/lint`).

Le GTM Brain est un dossier de fichiers markdown, lisible dans Obsidian. Il garde la stratégie go-to-market, les campagnes et leurs résultats. Les contacts et les leads ne vivent pas ici : ils restent dans le CRM.

## Le dossier

Emplacement par défaut : `05_Departements/Go-to-Market/GTM-Brain/`. Si `GTM-Brain.md` donne un autre chemin, on suit `GTM-Brain.md`. Un seul GTM Brain par workspace.

```
GTM-Brain/
  GTM-Brain.md                 le centre : le cap, la stratégie en une page, Où on en est, réglages
  Carte-GTM-Brain.html         la carte visuelle, générée par le script (ne pas éditer)
  _log.md

  Offres/                      Qu'est-ce que je vends, et qu'est-ce que j'offre pour y amener ?
    Offres.md                  l'échelle des offres : rôle, prix, tiers visés, statut
    _log.md
    Offre_<Nom>.md             une fiche par offre (principale ou porte d'entrée)
    Benefices.md               hub
    Benefice_<Nom>.md

  Marche/                      Où je joue, et contre qui ?
    Marche.md
    _log.md
    Preuves.md
    Positionnement.md
    Paysage.md
    Concurrents.md             hub
    Concurrent_<Nom>.md
    Influenceurs.md            hub : influenceurs et experts que la cible écoute
    Influenceur_<Nom>.md

  Cibles/                      À qui je vends ?
    Cibles.md
    _log.md
    Exclusions.md              qui on ne cible pas, et comment filtrer une liste
    Comite-achat.md
    Anti-personas.md
    Angles-morts.md
    ICP.md                     hub : la cible commune et ses 3 tiers
    ICP_Tier-1_<Qui>-<taille>.md   ex. ICP_Tier-1_CEO-20-200.md
    ICP_Tier-2_<Qui>-<taille>.md
    ICP_Tier-3_<Qui>.md
    Requetes-booleennes.md     hub : toutes les recherches booléennes au même endroit
    Requete_<Nom>.md

  Messages/                    Qu'est-ce que je leur dis ?
    Messages.md
    _log.md
    Probleme-cause-consequence.md   le tableau par tier, à poser avant chaque campagne
    Voix.md
    Reponses-generiques.md
    Douleurs.md                hub
    Douleur_<Nom>.md
    Objections.md              hub
    Objection_<Nom>.md
    Templates.md               hub + classement par résultat (écrit par le script)
    Template_<Nom>.md

  Signaux/                     Pourquoi maintenant ?
    Signaux.md                 hub : catalogue, points, statut
    _log.md
    Signal_<Nom>.md
    Mots-cles.md               hub
    Mot-cle_<Nom>.md

  Outils/                      Avec quoi je le fais ?
    Outils.md                  hub : le tableau de la stack
    _log.md
    Recettes.md
    Outil_<Nom>.md

  Campagnes/                   Qu'est-ce que je lance ?
    Campagnes.md               hub : le tableau de toutes les campagnes
    _log.md
    <Nom-campagne>/
      <Nom-campagne>.md        la recette
      _log.md
      Vague_YYYY-MM-DD.md      un lancement daté
    A-rattacher/               campagnes trouvées dans les outils par le gardener

  Resultats/                   Qu'est-ce qui marche ?
    Resultats.md               le tableau de bord (écrit par le script)
    _log.md
    Objectifs.md               les cibles (RDV, signatures, CA) face au réel, et le volume de contacts nécessaire
    Funnel.md
    Gagnes-perdus.md
    A-valider.md               propositions en attente de validation
    Apprentissages.md          hub
    Apprentissage_<Nom>.md
    Releves/                   un relevé par passage du gardener
```

## Règles de structure

1. **Chaque dossier a sa note, au nom du dossier, et un `_log.md`.** La note se lit avant de travailler dans le dossier. C'est la règle du workspace (CLAUDE.md section 4).
2. **Trois niveaux, comme un graphe** : `GTM-Brain.md` au centre, une note par dossier, un **hub** par nature de fiche (`ICP.md`, `Concurrents.md`, `Influenceurs.md`, `Requetes-booleennes.md`, `Douleurs.md`, `Objections.md`, `Templates.md`, `Signaux.md`, `Mots-cles.md`, `Outils.md`, `Campagnes.md`, `Apprentissages.md`), puis les fiches. Le champ `hub` d'une fiche pointe vers son hub, le hub vers la note du dossier, la note du dossier vers `[[GTM-Brain]]`. Une vague a pour parent sa campagne.
3. **Les fiches sont à plat dans leur dossier, préfixées par leur nature** : `ICP_Tier-<n>_<Qui>-<taille>` (le nom du tier dans le titre, ex. `ICP_Tier-1_CEO-20-200`), `Concurrent_`, `Influenceur_`, `Requete_`, `Douleur_`, `Objection_`, `Template_`, `Signal_`, `Mot-cle_`, `Outil_`, `Vague_`, `Apprentissage_`. Le hub tient lieu de sous-dossier : pas de sous-dossier par nature.
4. **Une info qui sert à cibler, à écrire ou à mesurer devient une fiche**, pas une ligne de tableau : un signal, un influenceur, un mot-clé, une requête booléenne, un outil. C'est ce qui la rend visible dans le graphe et reliable aux campagnes.
5. **Les liens croisés** : chaque fiche pointe vers ce qu'elle utilise (une campagne vers son tier d'ICP, son signal, sa douleur, sa requête, ses templates ; un template vers son tier d'ICP, sa douleur, son signal). La section `## Liens` en bas de chaque fiche liste aussi ce qui pointe vers elle : elle est écrite par `gtm_brain.py liens`, entre `<!-- gtm:liens -->` et `<!-- gtm:liens-fin -->`, jamais à la main.
6. **Une campagne est un dossier de travail** : sa note, son `_log.md`, ses vagues.
7. **Noms de fichiers** : mots en français, tirets, pas d'accents, pas d'espaces. `ICP_Tier-2_CEO-1-19.md`, `Vague_2026-12-02.md`.
8. **On n'efface pas, on archive** : `statut: archive` dans le frontmatter. La fiche reste pour l'historique des campagnes qui la citent.
9. **Pas de tiret cadratin ni demi-cadratin**, nulle part.
10. **Homonymes** : si une note du brain porte le même nom qu'une note ailleurs dans le workspace (souvent `Messages`), on la lie par son chemin : `[[GTM-Brain/Messages/Messages|Messages]]`. Le script de santé accepte ces liens.

## La note de dossier

Même forme pour `GTM-Brain.md`, chaque note de dossier et chaque note de campagne :

```markdown
---
type: gtm-dossier            # gtm-brain pour GTM-Brain.md, campagne pour une campagne
maj: YYYY-MM-DD
---

# <Nom>

## Mission
Une ou deux phrases : la question à laquelle ce dossier répond.

## Cadre
Règles du dossier. Les décisions datées s'ajoutent en fin de section par /done : `- YYYY-MM-DD : décision`.

## Contenu
Tableau ou liste des fiches, avec un lien vers chacune.

## Où on en est
Cinq lignes max, réécrites par /done. Dernière ligne : `dernière session : YYYY-MM-DD, titre -> [[09_Journal/YYYY-MM-DD]]`.

## Key Notes
- [[GTM-Brain]]
```

`_log.md` : une ligne par session, la plus récente en haut.

```markdown
# _log

- YYYY-MM-DD : ce qui a changé, en une ligne -> [[09_Journal/YYYY-MM-DD]]
```

## La note hub

Un hub regroupe les fiches d'une nature (`ICP.md`, `Signaux.md`...). Il ne porte pas de `_log.md`, c'est le dossier qui l'a.

```markdown
---
type: gtm-hub
hub: "[[<Note du dossier>]]"
maj: YYYY-MM-DD
---

# <Nature>

Une phrase : ce que regroupe ce hub.

- [[Fiche_1]]
- [[Fiche_2]]

Hub : [[<Note du dossier>]]
```

## GTM-Brain.md

C'est la page stratégie en une page, le cap et les réglages. Sections, dans cet ordre :

- **Mission** : ce que le GTM Brain sert à faire.
- **Le cap** : objectif chiffré (RDV par semaine, CA visé), contraintes (budget, temps, canaux refusés), échéance.
- **La stratégie en une page** : ce que je vends (une phrase, lien Offre), à qui (une phrase, liens vers les 3 tiers d'ICP), leurs 3 douleurs, mes 3 signaux prioritaires, campagnes actives (tableau), les 3 derniers apprentissages validés, le nombre de propositions dans `A-valider.md`.
- **Réglages** : chemin du brain, CRM, outil d'envoi, sources de vérité, dates de stratégie et de setup.
- **Cadre** : décisions datées.
- **Où on en est**, **Key Notes**.

## Les formats de fiches

Toute fiche commence par un frontmatter. Les noms de champs restent exactement ceux-ci : le script et les rituels les cherchent.

Champs communs à toutes les fiches :

```yaml
type: icp                   # voir chaque format
statut: actif               # actif | archive (et les statuts propres à certaines fiches)
hub: "[[Cibles]]"
source: "[[chemin/vers/la/source]]"   # d'où vient l'info : transcript, doc, outil, "interview AAAA-MM-JJ"
maj: YYYY-MM-DD
```

Règle de source : pas de source, pas de fiche. Une information inventée ou déduite sans preuve s'écrit `a_verifier: true` avec ce qui manque.

### Offre (Offres/Offre_<Nom>.md)

```yaml
type: offre
icp: ["[[ICP_Tier-<n>_<Qui>-<taille>]]"]   # les tiers que l'offre vise
role: principale            # principale | porte-d-entree | mission | communaute
prix: "1 250 € / mois, 3 mois"
statut: active              # active | a-trancher | stand-by | archive
```
`Offres.md` tient l'échelle : une ligne par offre (rôle, prix, tiers visés, statut), des portes d'entrée gratuites jusqu'à l'offre principale.
Corps : pour qui (les tiers liés), la promesse en une phrase, ce que le client repart avec, le format, pas pour qui, ce qu'on ne vend pas. Pour une porte d'entrée : son rôle et vers quelle offre elle mène. Pour l'offre principale, pour chaque tier d'ICP, un tableau à trois colonnes : **Fonctionnalité | Problème résolu | Bénéfice** (lien vers la fiche `Benefice_`).

### Bénéfice (Offres/Benefice_<Nom>.md)

```yaml
type: benefice
icp: ["[[ICP_Tier-<n>_<Qui>-<taille>]]"]
```
Corps : le titre dit le bénéfice ; **super pouvoir** ("le décideur veut être en mesure de..."), **comment l'offre le produit**, **bénéfice émotionnel**, **ordre de grandeur et preuve** (chiffre sourcé ou cas client, sinon "à chiffrer").

### Preuves (Marche/Preuves.md)
Corps : chiffres validés, cas clients (nom, avant, après, source), avis. Un chiffre non validé par l'utilisateur va dans une section "À vérifier".

### Positionnement (Marche/Positionnement.md)
Corps : la carte sur deux axes (axe X, axe Y, où je suis, où sont les concurrents), la perception voulue face à la perception constatée, la phrase de positionnement.

### Paysage (Marche/Paysage.md)
Corps : les catégories d'acteurs, qui domine chaque catégorie, si le marché est fragmenté ou concentré, où sont les places libres.

### Concurrent (Marche/Concurrent_<Nom>.md)

```yaml
type: concurrent
categorie: ""
prix: ""
site: ""
linkedin: ""
```
Corps : ce qu'ils vendent, à qui, leur force, leur faiblesse, **qui les choisit eux, qui nous choisit nous**, comment on gagne contre eux en call.

### Influenceur (Marche/Influenceur_<Nom>.md)

```yaml
type: influenceur
linkedin: ""
statut: actif
```
Corps : qui c'est et ce qu'il publie, **pourquoi son audience** (en quoi elle recoupe la cible), à quoi il sert (`[[Signal_Commentaire-influenceur]]`, campagnes qui scrapent ses posts). Pas de lien vers un tier : un influenceur sert de source, pas de cible. La liste vient du dirigeant (on lui demande) ou de l'outil où il la tient déjà (base Notion, liste du skill de lead magnet) ; les suggestions d'outils tiers restent des suggestions.

### ICP (Cibles/ICP.md et Cibles/ICP_Tier-<n>.md)

Une seule cible, découpée en trois tiers écrits une fois pour toutes. Pas de personas à part : un tier porte à la fois la définition de l'entreprise et le portrait de l'acheteur. Les tiers sont les mêmes que ceux des outils de scoring du workspace (Sheet prospection, CRM) : une seule vérité.

`ICP.md` est le hub : le tableau des trois tiers (qui, taille, fiche), ce qui est commun aux trois (secteurs, pays, seuil de CA), les profils hors tier (champions), les exclus.

Une fiche par tier, nommée avec le tier et son nom court (`ICP_Tier-1_CEO-20-200.md`), titrée pareil (`# Tier 1 · CEO 20-200 salariés`). La requête booléenne du tier suit le même nom (`Requete_Tier-1_CEO-20-200.md`) :

```yaml
type: icp
tier: 1
taille: [21, 500]
roles: []                   # titres acheteurs
secteurs: []
pays: []
```
Corps : qui c'est en deux lignes, ses douleurs (liens Douleur_), ses mots à lui (verbatims sourcés), où il traîne, ce qui le déclenche, ses freins, la preuve (clients signés de ce tier), sa requête booléenne.

### Requête booléenne (Cibles/Requete_<Nom>.md)

```yaml
type: requete
outil: sales-navigator      # sales-navigator | linkedin | google | apollo...
icp: "[[ICP_Tier-<n>_<Qui>-<taille>]]"
statut: a-tester            # a-tester | validee | abandonnee
volume:                     # nombre de résultats au dernier lancement
url: ""                     # URL Sales Navigator générée
```
Corps : le tier d'ICP, le champ Titre en bloc de code, les filtres (région, effectif, secteur), l'URL, le volume, les campagnes qui l'utilisent. Construite avec les règles du skill `boolean-salesnav`, URL encodée avec `construire_requete_salesnav.py` (double encodage du titre).

### Exclusions (Cibles/Exclusions.md)

Trois parties :
1. **Exclus de la cible** : un tableau Exclu | Comment le repérer dans les données | Outil qui l'applique (concurrents, services vendus par les concurrents, B2C, non-décisionnaires, trop grande taille, associations, hors zone).
2. **Exclus de la liste même s'ils sont dans la cible** : clients en cours, déjà en discussion, ne plus contacter, doublons, partenaires et pairs.
3. **Comment trier une liste, dans l'ordre** : les étapes de filtrage avant tout envoi.

Si les règles tournent déjà dans un outil (fichier de critères, script de qualification, CRM), ce fichier les rassemble et pointe vers elles : la règle se change dans l'outil d'abord.

### Comité d'achat, Anti-personas, Angles morts (Cibles/)
- `Comite-achat.md` : qui décide, qui influence, qui bloque, pour chaque type de compte.
- `Anti-personas.md` : ceux qui ressemblent à la cible mais n'achètent pas, avec le signe qui les trahit en call.
- `Angles-morts.md` : segments jamais testés, avec l'hypothèse et la campagne qui pourrait les tester.

### Problème, cause, conséquence (Messages/Probleme-cause-consequence.md)

Un tableau par tier d'ICP, colonnes : **Ce qu'il dit (symptôme) | Vrai problème | Cause | Conséquences si rien ne change | Importance (1 à 5)**. Le symptôme est dans les mots du prospect ; le vrai problème se trouve en demandant "pourquoi dit-il ça ? pourquoi pense-t-il ça ? pourquoi est-ce un problème ?". À relire avant chaque campagne et chaque call.

### Douleur (Messages/Douleur_<Nom>.md)

```yaml
type: douleur
icp: ["[[ICP_Tier-<n>_<Qui>-<taille>]]"]
frequence: ""               # ex : "25+ calls"
```
Corps : la douleur en une phrase, ses verbatims sourcés, la promesse qui y répond, la preuve qui la soutient.

### Objection (Messages/Objection_<Nom>.md)

```yaml
type: objection
frequence: ""
etape: call                 # message | call | closing
```
Corps : l'objection telle qu'elle est dite, ce qu'elle cache, la réponse qui marche, les calls où elle est sortie (liens).

### Template (Messages/Template_<Nom>.md)

```yaml
type: template
canal: linkedin-dm          # linkedin-invitation | linkedin-dm | email | appel | whatsapp
etape: E1
icp: "[[ICP_Tier-<n>_<Qui>-<taille>]]"
douleur: "[[Douleur_...]]"
signal: ""
statut: en-test             # en-test | gagnant | retire | archive
version: V1
utilise_dans: []            # liens vers les vagues, ajoutés par /done
```
Corps :
1. **Le message** (bloc de code, variables entre doubles accolades).
2. **Pourquoi il marche** (ou pourquoi il est testé).
3. **Les variantes** (V1, V2...).
4. **Les réponses reçues et quoi répondre** : une sous-section par type de réponse ("Oui", "Pas maintenant", "Tu vends quoi ?", "Pas de réponse"), avec un exemple réel quand on l'a et la réponse à envoyer.
5. **Historique** : une ligne par vague.

Les chiffres d'un template ne s'écrivent jamais à la main : le script les calcule depuis les vagues qui le citent.

### Signal (Signaux/Signal_<Nom>.md)

```yaml
type: signal
points: 25                  # points du signal dans le scoring du CRM (une seule échelle) ; vide si le signal n'y est pas
outil: "[[Outil_...]]"
statut: valide              # a-tester | en-test | valide | abandonne
```
Corps : ce que c'est, la source (outil, recette), la configuration (postes surveillés pour le recrutement, outils surveillés pour la stack, renvoi vers `[[Mots-cles]]` ou `[[Influenceurs]]`). `Signaux.md` garde le tableau récapitulatif : signal, points, statut, source, campagnes. Score d'un signal = ses points x la fraîcheur (x1 sous 7 jours, x0,6 sous 30, x0,3 sous 90, x0,1 après), la règle du CRM. Son résultat réel (taux de réponse, de RDV) est dans `Resultats.md`, tableau "Par signal".

### Mot-clé (Signaux/Mot-cle_<Nom>.md)

```yaml
type: mot-cle
phrase: ""
categorie: douleur          # douleur | solution | contenu
statut: a-tester            # a-tester | valide | abandonne
```
Corps : ce qu'il remonte (acheteurs, concurrents, créateurs de contenu), la douleur liée, `[[Signal_Mot-cle-poste]]`.

### Outils (Outils/Outils.md)
Le tableau de la stack :

| Outil | Rôle | Étape | Coût / mois | Crédits | Branchement | État |
|---|---|---|---|---|---|---|

Étapes : `sources`, `signaux`, `enrichissement`, `envoi`, `crm`, `analyse`. Branchement : `MCP`, `API (.env)`, `manuel`. État : `branche`, `a-brancher`, `a-sec`, `casse`, `inutilise`. Jamais de clé ni de mot de passe dans le brain : seulement l'endroit où elle vit.

### Outil (Outils/Outil_<Nom>.md)

```yaml
type: outil
etape: envoi
cout_mensuel: ""
branchement: MCP
etat: branche
skills: []                  # les skills qui l'appellent
```
Corps : à quoi il sert ici, les limites (quotas, warmup, coût par crédit), les pièges connus, la solution de secours.

### Recettes (Outils/Recettes.md)
Une section par recette : la chaîne d'outils d'une source de leads jusqu'à l'envoi. Exemple : `Recrutement -> TheirStack -> décideur LinkedIn (Apify) -> mobile (FullEnrich) -> CRM -> séquence`. Chaque campagne pointe vers sa recette.

### Campagne (Campagnes/<Nom>/<Nom>.md)

```yaml
type: campagne
statut: active              # brouillon | active | en-pause | terminee | archive
icp: "[[ICP_Tier-<n>_<Qui>-<taille>]]"
signal: ""
douleur: "[[Douleur_...]]"
recette: "[[Recettes#...]]"
canaux: []
objectif: ""                # ex : "2 RDV par vague de 50"
```
Corps, six questions dans cet ordre : pour qui, pourquoi maintenant, où je les trouve, ce que je dis (templates liés par étape), canaux et séquence, objectif. Puis le tableau des vagues, Où on en est, Key Notes.

### Vague (Campagnes/<Nom>/Vague_YYYY-MM-DD.md)

La fiche la plus importante pour l'analyse. Tout est dans le frontmatter.

```yaml
type: vague
campagne: "[[<Nom>]]"
code: <Nom>_V1_YYYY-MM      # le même nom dans l'outil d'envoi et le CRM
lancement: YYYY-MM-DD
statut: en-cours            # brouillon | en-cours | terminee
icp: "[[ICP_Tier-<n>_<Qui>-<taille>]]"
signal: ""
douleur: "[[Douleur_...]]"
source: ""                  # d'où vient la liste
outil: lemlist              # l'outil d'envoi qui porte la vague
id_outil: ""                # l'ID de la campagne dans cet outil : une campagne d'outil = une vague
maj_outil:                  # date du dernier relevé, écrite par le script
canaux: []
volume: 0
etapes:
  - etape: E1
    canal: linkedin-invitation
    template: "[[Template_...]]"
    envoyes: 0
    acceptes: 0
    reponses: 0
resultats:
  contactes: 0
  reponses: 0
  positives: 0
  rdv: 0
  signes: 0
cout: 0
```
Corps : la liste utilisée (lien), ce qui a été fait, les réponses marquantes, ce qu'on retient.

Un champ inconnu reste vide, jamais à zéro inventé. Une vague importée d'un historique sans chiffres porte `a_verifier: true`.

### Objectifs (Resultats/Objectifs.md)

```yaml
type: objectifs
objectifs:                  # fixés par le dirigeant
  rdv_semaine: 7
  signatures_promo: 20      # ou signatures_mois
  ca_mensuel: 15000
  taux_rdv_signature:
  contacts_semaine_max:     # ce qu'il peut tenir en messages et appels
reel:                       # mis à jour par /gtm-gardener chaque semaine
  rdv_semaine:
  signatures_promo:
  ca_mensuel:
```
Corps : le tableau lisible des objectifs, puis le bloc calculé par le script (cible, réel, écart, et le nombre de contacts par semaine qu'il faut au taux contacts vers RDV mesuré).

### Funnel (Resultats/Funnel.md)
Les taux à chaque étape (contactés, réponses, positives, RDV, signés), l'objectif face au réel, et le volume de contacts qu'il faut pour tenir l'objectif de RDV. Les chiffres viennent du script.

### Gagnés-perdus (Resultats/Gagnes-perdus.md)
Un tableau : date, prospect (prénom et boîte), gagné ou perdu, la raison dite, la raison réelle, la campagne d'origine, le call source.

### Apprentissage (Resultats/Apprentissage_<Nom>.md)

```yaml
type: apprentissage
statut: hypothese           # hypothese | valide | refute
periode: ""
echantillon: ""             # ex : "3 vagues, 150 contacts"
```
Corps : l'apprentissage en une phrase (le titre aussi), les chiffres qui le montrent, les contre-exemples, les limites, ce qu'on change.

### À valider (Resultats/A-valider.md)
La boîte de réception des changements de stratégie. Une entrée par proposition :

```markdown
### YYYY-MM-DD : <titre court>
- Fiche visée : [[...]]
- Changement proposé : ...
- Pourquoi : ... (chiffres, call, vague)
- Statut : en attente | accepte | refuse
```

Rien dans Marche, Cibles ou la partie stratégie de Messages ne change sans une proposition acceptée par l'utilisateur.

## Le relevé des outils

`/gtm-gardener` lit les outils et écrit un relevé JSON normalisé ; le script `gtm_brain.py releve` l'applique aux vagues. Une vague est rattachée à sa campagne dans l'outil par `outil` + `id_outil`.

Champs normalisés d'un relevé : `invitations_envoyees`, `invitations_acceptees`, `messages_envoyes`, `contactes`, `reponses`, `positives`, `rdv`, `signes`, `cout`. Un chiffre absent vaut `null`.

Ce que le script en fait :
- étape `linkedin-invitation` de la vague : `envoyes` et `acceptes` ;
- première étape de message : `envoyes` (messages envoyés, sinon contactés) et `reponses` ;
- `resultats` : tout champ non nul ;
- statut : `terminee` si la campagne est finie ou archivée dans l'outil.

Les campagnes inconnues du brain vont dans `Campagnes/A-rattacher/` et le relevé dans `Resultats/Releves/Releve_<date>.md`.

## La vie du brain

Trois moments font vivre le brain.

### /gtm-gardener, chaque lundi (tâche planifiée)

Relève tous les outils branchés, met à jour vagues, templates et campagnes, recalcule le tableau de bord, propose les apprentissages, met à jour l'état des outils et fait le bilan de santé. Détail dans `10_Skills/gtm-gardener/SKILL.md`. Il remplace la partie GTM de `/weekly-review` et de `/lint`.

### /done, en fin de session

Si la session a touché au go-to-market :

| Dans la session | Où ça va | Validation |
|---|---|---|
| une campagne lancée | nouvelle `Vague_`, ligne dans `Campagnes.md`, `utilise_dans` des templates | direct |
| des résultats lus | chiffres de la vague | direct |
| un call ou un RDV | `Objection_`, `Gagnes-perdus.md`, `rdv` de la vague d'origine | direct |
| des réponses de prospects traitées | section "Les réponses reçues" du template d'origine | direct |
| un signal testé | statut dans `Signaux.md` | direct |
| un outil branché, cassé, à sec | `Outils.md` et la fiche `Outil_` | direct |
| un message qui marche ou qui plante | `A-valider.md` | validation |
| ICP, offre, tiers, positionnement | `A-valider.md` | validation |

Puis, sur les fichiers touchés seulement : frontmatter complet, liens valides, pas de doublon. Réécrire Où on en est de la note du dossier touché, ajouter une ligne à son `_log.md` et à `GTM-Brain/_log.md`.

### /weekly-review, le vendredi

Lit `Où on en est` de `GTM-Brain.md` et le dernier relevé du gardener pour le bilan de la semaine. Ne relève rien lui-même.

### /lint, une fois par mois

Lance `python3 10_Skills/gtm-brain/scripts/gtm_brain.py sante <chemin du brain>` en complément du gardener : utile si le gardener n'a pas tourné.

## Écrire dans le brain

- Garder les mots du client tels quels dans les verbatims, avec leur source.
- Garder les chiffres exactement comme la source les donne.
- Une fiche, une idée. Le titre dit l'idée.
- Pas de clé, pas de mot de passe, pas de numéro de téléphone ni d'email de prospect dans le brain : les personnes restent dans le CRM, le brain ne cite qu'un prénom et une boîte.
