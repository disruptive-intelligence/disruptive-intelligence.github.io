---
title: 'Chapitre 25 — Investigation dans un data leak : workflow'
source: Cyber/01 CTI & renseignement/Menace cyber/Dark Web.md
note: Dark Web
up:
- - Dark Web
  - ../index.md
- - Partie V — Investigation, veille et collecte
  - index.md
---

Ce chapitre présente un workflow structuré pour investiguer une annonce de fuite de données. C'est l'une des situations les plus fréquentes pour un analyste CTI défensif — alerte de monitoring, il faut déterminer si la fuite est réelle, pertinente, et actionnable.

## 25.1 Le cadre de l'investigation

**Déclencheur typique** :

- Alerte automatique de plateforme de monitoring (Recorded Future, Flare, Hudson Rock) : « mention de votre marque détectée sur forum X ».
- Signalement journalistique : « un journaliste cite une rumeur de breach sur votre entreprise ».
- Signalement partenaire : « un CERT sectoriel partage une alerte ».
- Auto-découverte : analyste qui observe un post suspect lors de sa veille courante.

**Objectifs de l'investigation** (dans l'ordre de priorité) :

1. **Confirmer ou infirmer l'existence** du breach.
2. **Authentifier les données** offertes.
3. **Évaluer le volume et la sensibilité** de ce qui circule.
4. **Cartographier l'écosystème** (vendeur, acheteurs, éventuels courtiers intermédiaires).
5. **Dater** la compromission.
6. **Identifier le vecteur** si possible.
7. **Produire un rapport actionnable** pour la cellule de crise.

**Contraintes** :

- **Temps** : la cellule de crise attend des réponses rapides. 24-72h pour premier verdict.
- **Légal** : cadre défini Ch.22. Pas de contact, pas d'achat, pas de fichiers d'autres victimes.
- **OPSEC** : ne pas laisser voir au vendeur que la victime est au courant (la **fermeture brutale d'un accès** le lui apprend aussi : à coordonner avec la réponse à incident).
- **Coordination** : si OIV, DGSI/ANSSI impliqués ; si multi-victimes, partage sectoriel.

## 25.2 Étape 1 — Triage initial

**Objectif** : en 2-4 heures, déterminer si l'alerte mérite investigation approfondie ou peut être classée.

**Questions clés** :

- Le **post** est-il récent ou recyclé (reposé d'un breach antérieur) ?
- Le **vendeur** a-t-il un profil crédible (ancienneté, transactions, vouching) ou est-ce un nouveau compte ?
- Le **forum** est-il sérieux (Exploit, forum fermé reconnu) ou low-end ?
- Les **détails du post** sont-ils spécifiques (volumétrie, types de données, contexte) ou génériques ?
- Les **échantillons** sont-ils fournis ou non ?

**Décision** :

- **Scam probable** : fermer le dossier avec note. Monitoring light pour détecter escalade.
- **Recyclage** : identifier le breach original, mettre à jour le dossier historique, pas d'investigation approfondie.
- **Cas authentique probable** : escalader en investigation structurée (suite du workflow).
- **Ambigu** : investigation légère pour clarifier avant décision.

## 25.3 Étape 2 — Profiling du vendeur

**Objectif** : comprendre qui pose l'annonce.

**Collecte** :

- Historique **sur le forum principal** : tous les posts du pseudo, dates, catégories, réponses reçues.
- **Cross-platform** : présence du pseudo sur d'autres forums, canaux Telegram, Jabber, etc. Ch.26 pour pivoting détaillé.
- **Style linguistique** : langue maternelle apparente, niveau technique, style de négociation.
- **Activité financière connue** : adresses crypto affichées, patterns de transactions visibles on-chain.
- **Relations** : qui vouche le vendeur ? qui achète ? avec qui interagit-il dans les threads ?

**Output** : fiche de profil du vendeur, 2-4 pages, avec observations et hypothèses initiales sur son positionnement dans l'écosystème.

## 25.4 Étape 3 — Obtenir de quoi vérifier

**Objectif** : obtenir des données permettant l'authentification.

**Modalités** :

- **Échantillons publics** : l'organisation concernée, ou son prestataire mandaté, récupère ceux qui la concernent.
- **Description plutôt que fichier** : liste de noms, arborescence, capture floutée. Souvent suffisant pour que la victime reconnaisse ses données.
- **Condensats** : comparer les empreintes des fichiers à celles des originaux, sans faire circuler les fichiers.
- **Échantillons supplémentaires** : par les enquêteurs saisis après plainte, jamais par l'analyste (Ch.22).

**Précautions** :

- Fichiers manipulés **uniquement en VM isolée**.
- Analyse antivirus **locale**. Pas de service public en ligne : un fichier déposé sur VirusTotal devient accessible à d'autres clients.
- Extraction de métadonnées avant ouverture.
- **Ne jamais ouvrir dans l'OS hôte**.

## 25.5 Étape 4 — Authentification

**Objectif** : déterminer si les données sont authentiques et proviennent de la victime annoncée.

**Techniques** :

**Métadonnées de fichiers**. PDF, DOCX, XLSX — extraction des métadonnées avec exiftool. Cherche : auteur, entreprise, chemin de création, horodatages, révisions. Un document avec métadonnées « Created: Vectris Aerospace, Author: M. Dubois, 2025-11 » cohérentes avec l'entreprise cible est un indice, facile à fabriquer. La comparaison avec l'original, chez la victime, tranche.

**Cohérence de contenu**. Les noms d'employés dans le fichier correspondent-ils à des employés réels (vérifiables sur LinkedIn, site corporate) ? Les références projets correspondent-elles à des projets connus ? Les références fournisseurs sont-elles plausibles ? Les numéros de révision, codes internes, formats de référence correspondent-ils aux conventions documentées de l'entreprise ?

**Markers internes**. Certaines entreprises matures incluent des **markers intentionnels** dans leurs documents sensibles — fausses entrées dans les bases fournisseurs, employés fictifs dans les annuaires internes, entreprises fictives dans les listes de partenaires. La présence de ces markers dans un dump indique qu'il provient bien de l'entreprise, à condition que le marqueur soit resté secret. Un marqueur **différent par copie** dit même quelle version a fuité. **Vectris avait un tel marker** (fictif) dans sa liste fournisseurs — retrouvé dans l'échantillon DARKSTREAM.

**Corrélation avec données publiques**. Si le dump contient des éléments disponibles publiquement (communiqués, rapports annuels, documents marketing), les comparer. Un dump qui contient un document public identique à la version publique n'ajoute rien ; un dump qui contient un brouillon du communiqué postérieur à une version précédente — et ce brouillon est antérieur à la publication officielle — atteste d'un accès interne.

**Fraîcheur**. Chercher l'élément le plus récent du lot : il borne la date du vol. Une base « de 2026 » sans aucune entrée postérieure à 2023 est un recyclage.

**Cross-check forensics interne**. Transmettre les échantillons à l'équipe IR de la victime. Ils peuvent confirmer l'authenticité par comparaison avec leurs bases internes.

**Output** : niveau de confiance dans l'authenticité (faible / modéré / élevé), **séparément** pour l'origine des fichiers, leur date et le volume annoncé, argumentaire détaillé.

## 25.6 Étape 5 — Cartographie de l'écosystème

Une fois l'authenticité évaluée, cartographier le contexte.

**Qui est l'auteur initial du vol** ? Le vendeur sur le forum est-il l'attaquant, un courtier, un acheteur final revendeur ?

**Y a-t-il d'autres traces** ? Le même dump est-il proposé sur d'autres forums ? Circulation privée ? Tentatives de chantage direct de la victime ?

**Qui sont les acheteurs potentiels** ? Concurrents ? Acteurs étatiques ? Groupes cybercriminels cherchant un levier de ransomware ? IndustrialLeaks ciblant une clientèle spécifique ?

**Quel est le vecteur d'entrée** ? Corrélation avec logs internes, stealer logs sur la victime, exploits publics de la période, TTP d'un groupe APT connu.

**Quelle est la chronologie** ? Dates de compromission, d'exfiltration, de mise en vente — compatibles avec les traces forensiques internes ?

## 25.7 Étape 6 — Analyse des flux financiers

Si le vendeur affiche une adresse crypto (pour recevoir paiement), cette adresse est une mine de renseignement.

**Capture de l'adresse**. Copier exactement depuis la source.

**Traçage on-chain**. Analyse via Chainalysis Reactor, TRM Labs Forensics, Elliptic Investigator, ou équivalent open source gratuit (Breadcrumbs, explorateurs publics ; OXT n'est plus en ligne[^oxt]).

**Questions analytiques** :

- L'adresse a-t-elle reçu des paiements ? De qui (quels autres wallets) ?
- L'adresse est-elle connue comme liée à d'autres opérations (blacklistée par Chainalysis) ?
- Les fonds ont-ils été déplacés ? Vers où (mixer, exchange, autre wallet) ?
- Cluster d'adresses connecté : d'autres adresses **peuvent** être contrôlées par le même acteur ; c'est une déduction de l'outil, à qualifier comme telle.

Voir Ch.31 pour détails du traçage crypto.

## 25.8 Étape 7 — Production du rapport

**Structure standard** :

1. **Executive summary** (1 page) : qu'est-ce qui a fuité, degré de confiance, recommandations urgentes.
2. **Contexte** : comment l'alerte a été détectée, sources initiales.
3. **Observations factuelles** : ce qui a été observé sur le dark web, avec captures et horodatages.
4. **Analyse d'authenticité** : arguments pour/contre, conclusion.
5. **Cartographie** : acteurs impliqués, chaîne potentielle, chronologie.
6. **Impact évalué** : quelles données exposées, conséquences potentielles business/légale/réputationnelle.
7. **Recommandations** : actions immédiates (isolation postes, reset credentials, notifications), actions moyen terme (monitoring, communication, enquêtes).
8. **Annexes** : captures d'écran, hashes, extraits de communications, adresses crypto observées.

**Ton** :

- **Factuel**, pas sensationnaliste.
- **Calibré** : une échelle de probabilité annoncée au lecteur (Ch.29), et la confiance donnée **à part**.
- **Actionnable** : les recommandations sont concrètes, chiffrées quand possible, hiérarchisées.
- **Révisable** : le rapport est une photo d'un instant T, à compléter avec nouvelles observations.

**Diffusion** :

- Cellule de crise interne : diffusion restreinte, TLP:RED ou TLP:AMBER+STRICT selon sensibilité.
- Autorités (DGSI, ANSSI, CNIL si données personnelles) : selon les obligations de l'organisation (CNIL sous 72 heures après avoir eu connaissance de la violation, ANSSI pour les entités régulées).
- Partenaires sectoriels (ISAC) : indicateurs anonymisés, TLP:GREEN ou TLP:AMBER selon l'accord de la source.
- Public (rare, cas exceptionnels) : communiqué officiel coordonné.

## 25.9 Fil rouge — DARKSTREAM : rapport intermédiaire

> **🌐 DARKSTREAM — Épisode 14 : rapport à mi-parcours**
>
> Après 3 semaines d'investigation, Lucas produit un rapport intermédiaire pour la cellule de crise Vectris et la DGSI.
>
> **Executive summary** :
>
> - Authenticité des données Vectris sur IndustrialLeaks : **établie pour les 8 fichiers examinés**, confiance élevée (marqueur interne et comparaison avec les originaux).
> - Volume exfiltré : **420 Go annoncés par le vendeur, estimés aussi par le prestataire** dans les journaux réseau ; contenu supposé : specs propulsion, documents de conception, bases clients/fournisseurs, emails internes, budgets.
> - Vendeur aero_source : acteur russophone intermédiaire, **revendeur ou auteur** de l'exfiltration, non tranché.
> - Chaîne la plus probable : infostealer Lumma → vente log Russian Market → achat par IAB magnit_ru → revente accès → exfiltration par aero_source ou commanditaire.
> - Aucun acheteur final identifié pour les données Vectris (ni traces de paiement sur l'adresse TRON affichée par aero_source).
> - Niveau de menace : **élevé** mais pas **critique** en termes de diffusion élargie.
>
> **Recommandations immédiates** :
>
> - Poursuite isolation/reset des postes compromis identifiés (VECTRIS-RD-112, VECTRIS-SALES-047, VECTRIS-IT-008).
> - Notification aux partenaires défense concernés par les spécifications exposées.
> - Poursuite monitoring IndustrialLeaks + forums liés pour détection publication totale ou vente confirmée.
> - Préparation communication client/partenaires en cas d'escalade.
>
> **Recommandations moyen terme** :
>
> - Durcissement politique de téléchargement de logiciels sur postes R&D.
> - Déploiement EDR renforcé sur segment R&D.
> - Campagne sensibilisation antivol de credentials (stealer) pour collaborateurs.
> - Revue des règles firewall pour détecter exfiltrations volumineuses sortantes.
>
> Le rapport est transmis en TLP:RED, aux seuls destinataires nommés de la cellule de crise et de la DGSI. La cellule applique les recommandations ; Lucas poursuit l'étude du profil d'aero_source en sources ouvertes.

[^oxt]: Spark, [quel explorateur Bitcoin utiliser](https://www.spark.money/tools/which-bitcoin-explorer-should-i-use), 2026.

---
