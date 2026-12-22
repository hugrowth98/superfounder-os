# Le module GTM : mode d'emploi

Vous n'avez presque rien à faire pour installer. Une phrase dans le chat, Claude fait le reste. Ce guide sert d'aide-mémoire : ce que c'est, ce qu'il faut avoir, les phrases à taper, où vont les fichiers.

## Ce que c'est

Le module GTM est un dossier que Claude Code lit pour faire tourner votre prospection B2B : définir votre cible, construire des listes de comptes et de décideurs, repérer le bon moment pour les contacter (recrutement, levée, prise de poste, engagement sur un post), écrire vos messages dans votre voix, les envoyer, suivre les réponses, préparer et débriefer vos appels. Vous parlez en phrases simples. Claude choisit la méthode, appelle les outils que vous avez branchés, et vous montre tout avant d'envoyer quoi que ce soit.

Le principe : vous validez, Claude exécute. Rien ne part sans votre oui.

## Ce qu'il faut avoir

| Outil | À quoi il sert ici | Obligatoire | Coût indicatif (septembre 2026, à vérifier) |
|---|---|---|---|
| Claude Code avec un abonnement Claude | le moteur de tout | oui | Pro dès 20 € par mois, Max conseillé pour un usage quotidien |
| Apify | scraper des sites, des offres d'emploi, des posts, détecter des signaux | oui, ou Crustdata | essai gratuit, puis dès 40 $ par mois |
| Unipile | piloter votre compte LinkedIn (recherche, profils, invitations, messages) | si LinkedIn par vos skills | environ 55 € par mois par compte |
| Lemlist | envoyer vos séquences email, et LinkedIn si vous préférez tout dans un outil | si vous envoyez des emails | dès 40 € par mois, multicanal dès 80 € |
| FullEnrich | trouver l'email pro vérifié et le mobile d'un décideur | si vous voulez appeler ou emailer | dès 30 $ par mois, 1 crédit par email, 10 par téléphone |
| Crustdata | rechercher des entreprises et des personnes par API, sans passer par Apify | non | sur devis, crédits à l'usage |
| Ocean.io | trouver des entreprises qui ressemblent à vos meilleurs clients, chercher une cible décrite précisément (secteur fin, ce que fait la boîte, ses outils, sa ville, son stade), et en tirer les décisionnaires par domaine, sans compte LinkedIn | non | sur devis, essai gratuit, crédits à l'usage |
| HubSpot | votre CRM : import, dédoublonnage, pipeline | non | gratuit pour démarrer |
| Prospeo (optionnel) | chercher des entreprises par ce qu'elles font (à qui elles vendent, leurs clients, une description libre) et des décideurs par titres, avec des emails et des mobiles vérifiés dans le même run | non | palier gratuit, puis crédits : 1 par page de 25 résultats, 1 par email vérifié, 10 par mobile |
| PredictLeads (optionnel) | les événements d'entreprise (expansion, partenariat, lancement, nomination), les levées, les technos datées | non | abonnement mensuel avec quota de requêtes |
| TheirStack (optionnel) | les offres d'emploi filtrées par techno citée, l'intent (recrute et utilise telle techno), et les technos adoptées par une entreprise avec leur date (le CRM, l'ERP, les outils RH cités dans ses offres) | non | 1 crédit par offre, 3 par entreprise pour les technos, palier gratuit à l'inscription |
| Publora (optionnel, contenu) | programmer vos posts LinkedIn depuis le chat avec le skill `planifier-post` (bonnes pratiques, calendrier, premier commentaire, statistiques) ; branché ici parce que la clé vit dans le même `.env` | non | gratuit jusqu'à 15 posts par mois, Pro pour l'illimité |
| Sales Navigator (abonnement LinkedIn) | lancer des recherches de personnes et de comptes avec votre compte, et trois signaux gratuits : qui a consulté votre profil, qui suit votre page, qui a publié ce mois-ci | non, mais il rend Unipile bien plus utile | dès 100 € par mois environ |

Un seul outil suffit pour commencer. Le minimum pour une première liste : Claude Code et Apify. Le minimum pour appeler : ajouter FullEnrich. Le minimum pour envoyer : ajouter Lemlist.

## Les 3 phrases pour démarrer

1. **"Installe ma prospection"** : Claude lit ce qu'il sait déjà de vous, vous pose une question à la fois (offre, cible, personas, signaux, canaux), teste la taille de votre marché, branche vos outils et vous propose une première liste. Comptez 45 minutes à 1h30, en plusieurs fois si vous voulez.
2. **"Connecte mes outils"** : pour brancher ou rebrancher un outil, un par un. Claude vous donne le lien, vous collez la clé dans le chat, il teste.
3. **"Fais-moi une liste de..."** : par exemple "fais-moi une liste de 20 DRH de PME industrielles en Auvergne-Rhône-Alpes qui recrutent un commercial". Claude construit, qualifie, enrichit, et vous livre un fichier.

## Les 4 masters et ce qu'on leur demande

Un master est un skill qui connaît une méthode entière et route votre demande vers le bon sous-skill. Vous n'avez pas à les nommer : les phrases suffisent.

| Master | Il sait faire | Exemples de phrases |
|---|---|---|
| Construire une liste | définir l'ICP, trouver des entreprises et des décideurs, qualifier, nettoyer, dédoublonner | "Trouve-moi 30 dirigeants de cabinets de recrutement à Lyon" ; "Qualifie cette liste selon mon ICP" ; "Trouve des entreprises qui ressemblent à mes trois meilleurs clients" |
| Détecter des signaux | qui recrute, qui a levé, qui vient de changer de poste, qui a réagi à un post, qui utilise tel outil, qui a consulté votre profil, qui suit votre page, qui publie dans votre cible | "Qui a levé des fonds ce mois-ci dans la fintech en France ?" ; "Regarde qui a commenté ce post" ; "Quels comptes de ma liste recrutent un SDR ?" ; "Qui a visité mon profil cette semaine dans ma cible ?" ; "Construis-moi la recherche Sales Navigator des DRH en France qui ont publié ce mois-ci" |
| Cold email | premier contact, relances, objets, personnalisation par persona, délivrabilité | "Écris une séquence de 3 emails pour cette liste" ; "Relance ceux qui n'ont pas répondu, dans ma voix" ; "Cet email sent l'IA, corrige-le" |
| Cold call | script d'appel, objections, no-show, brief avant appel, débrief après | "Prépare l'appel avec Marie Dupont de Transactis" ; "Il m'a dit envoyez-moi un mail, je réponds quoi ?" ; "Débriefe cet appel : voici mes notes" ; "Mon rendez-vous de 14h n'est pas venu" |

## Le GTM Brain : la mémoire de votre go-to-market

Un dossier, `05_Departements/Go-to-Market/GTM-Brain/`, qui garde votre stratégie et ce qui marche. Vous le lisez dans Obsidian, ou par sa carte visuelle (`Carte-GTM-Brain.html`).

| Dossier | La question |
|---|---|
| `Offres/` | Qu'est-ce que je vends, et qu'est-ce que j'offre pour y amener ? (fonctionnalités, problèmes résolus, bénéfices par tier) |
| `Marche/` | Où je joue, et contre qui ? (preuves, vraies alternatives, concurrents, influenceurs) |
| `Cibles/` | À qui je vends ? (ICP en trois tiers, exclusions, requêtes booléennes) |
| `Messages/` | Qu'est-ce que je leur dis ? (problème, cause, conséquence ; objections ; templates et réponses types) |
| `Signaux/` | Pourquoi maintenant ? (chaque signal avec ses points) |
| `Outils/` | Avec quoi je le fais ? (état, limites, recettes) |
| `Campagnes/` | Qu'est-ce que je lance ? (une campagne, ses vagues datées, leurs chiffres) |
| `Resultats/` | Qu'est-ce qui marche ? (objectifs, tableau de bord par campagne, signal, tier et template, funnel) |

Trois phrases : "Définis ma stratégie go-to-market" (`gtm-strategy`), puis "Crée mon GTM Brain" (`gtm-brain`), puis chaque lundi "Mets à jour mon GTM Brain" (`gtm-gardener`, à planifier). Les chiffres sont calculés par un script, jamais écrits à la main ; rien ne change dans votre stratégie sans votre accord (`Resultats/A-valider.md`).

## Où vont les fichiers

- Vos listes, enrichissements, offres d'emploi, engagements, technos et pubs : `05_Departements/Go-to-Market/Listes-prospection/`, un CSV par étape, nommé par ce qu'il contient et daté.
- Vos messages, séquences et scripts d'appel : `05_Departements/Go-to-Market/Messages/`.
- Vos runs de signaux (levées, changements de poste, recrutements, événements) et `comptes-suivis.csv`, la liste des comptes que vous surveillez : `05_Departements/Go-to-Market/Signaux/`.
- Vos requêtes de ciblage (URL Sales Navigator construites depuis vos critères, commandes Ocean.io ou Prospeo, chacune avec son volume) : `05_Departements/Go-to-Market/Ciblage/requetes-booleennes.md`, mis à jour à chaque run pour ne pas reconstruire deux fois la même recherche.
- Ce que Claude sait de vous : `05_Departements/Go-to-Market/contexte.md`. Ce que font vos outils : `05_Departements/Go-to-Market/OUTILS.md`. Vos clés : `.env`, jamais lu à voix haute.
- Rien n'est supprimé par Claude : un fichier remplacé est renommé avec sa date.

Chaque réponse de Claude qui produit un fichier finit par un lien cliquable vers ce fichier.

## Les garde-fous, en cinq lignes

1. Rien ne part sans que vous ayez vu trois messages réels et dit oui.
2. 30 invitations LinkedIn par jour, 50 messages, 30 emails par boîte : au-delà, votre compte est en danger, Claude s'arrête.
3. Jamais de message à quelqu'un qui a répondu, à un client, à un partenaire, à un exclu.
4. Avant tout appel payant, Claude annonce le nombre de lignes et le coût, et attend votre oui.
5. Un email contient toujours un moyen de dire stop ; un opt-out est appliqué sous 48 heures. Le détail est dans `05_Departements/Go-to-Market/GARDE-FOUS.md`.

## Questions fréquentes

**Je n'ai aucun outil, je peux quand même démarrer ?**
Oui. "Installe ma prospection" remplit votre contexte sans outil. Pour la première liste, il faut au moins Apify (essai gratuit) ou Crustdata.

**Je n'ai qu'Apify, je peux quand même trouver les dirigeants d'une liste d'entreprises ?**
Oui. "Trouve les dirigeants de ces entreprises" avec la liste (même de simples noms) : le script prend le plus puissant de ce qui est branché (Prospeo, Crustdata ou Ocean.io si vous les avez, sinon Apify par Sales Navigator si vos cookies sont là, sinon Apify par LinkedIn, sinon Apify par Google), vous dit lequel, annonce le coût, et repasse par Google pour les entreprises restées sans personne. Les lignes venues de Google portent une confiance, à vérifier quand elle est moyenne.

**Je ne sais pas coder, je dois toucher au terminal ?**
Non. Vous répondez aux questions dans le chat et vous collez des clés quand Claude vous les demande. Il écrit les fichiers.

**Combien ça coûte de faire une liste de 100 personnes avec emails ?**
Ordre de grandeur : quelques centimes à quelques euros de scraping, puis 1 crédit par email trouvé, soit environ 100 crédits FullEnrich. Claude vous donne le chiffre exact avant de lancer.

**Claude a envoyé quelque chose sans me demander ?**
Non, il ne peut pas : chaque envoi passe par une validation sur échantillon. Si vous avez un doute, demandez "qu'est-ce qui est parti cette semaine ?" et il lit les compteurs.

**Je veux changer ma cible ou mon offre.**
Dites-le : "mon ICP change, on vise maintenant les ETI" et Claude modifie la ligne dans `05_Departements/Go-to-Market/contexte.md`, vous montre le diff, et c'est tout. Une information vit à un seul endroit.

**J'ai déjà Lemlist pour LinkedIn, je dois prendre Unipile ?**
Non. À l'installation vous choisissez : Lemlist pour tout (plus simple), ou Unipile pour piloter LinkedIn avec votre propre compte et vos garde-fous locaux (plus de contrôle). Vous pouvez changer plus tard.

**Mon compte LinkedIn a reçu un avertissement.**
Dites-le tout de suite. Claude coupe les envois LinkedIn, vous propose deux semaines d'activité manuelle et une reprise progressive. Le protocole est dans `05_Departements/Go-to-Market/GARDE-FOUS.md`.

**Ça marche sans le reste du Superfounder OS ?**
Non : le module lit votre offre, votre cible et votre voix dans `01_About-Me/` et `02_Contexte/`. Installez le second cerveau d'abord ("Installe mon second cerveau"), même en version courte ; `installer-gtm` ne vous redemande que ce qui manque.

**Quelque chose ne marche pas.**
"Quelque chose ne marche pas, aide-moi" : décrivez ce que vous avez tapé et ce qui s'est passé. Claude lit le skill concerné et vous dit quoi vérifier (clé, quota, format de fichier).

**Comment je fais mon premier appel ?**
"Prépare l'appel avec [prénom nom, entreprise]" : Claude vous fait une fiche en cinq minutes, avec le signal, l'accroche et les objections probables. Puis vous décrochez. Puis "débriefe cet appel" avec vos notes.
