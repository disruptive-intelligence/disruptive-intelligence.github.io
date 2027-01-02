---
title: Chapitre 25 — Concevoir un dispositif de veille stratégique
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Intelligence économique — Tome II, Savoir et anticiper.md
note: Intelligence économique — Tome II, Savoir et anticiper
up:
- - Intelligence économique — Tome II, Savoir et anticiper
  - ../index.md
- - 'Partie IV — Collecter : savoir chercher'
  - index.md
---

La veille est le pilier le plus répandu de l'IE, et celui où l'on gaspille le plus d'énergie. Beaucoup de dispositifs collectent sans relâche des informations que personne n'utilise. Ce chapitre part donc du besoin, avant de parler de sources et d'organisation.

## 25.1 Types de veille

On distingue plusieurs veilles selon ce qu'elles regardent. Elles n'ont ni les mêmes sources, ni le même rythme, ni les mêmes lecteurs.

La veille **concurrentielle** cible les concurrents directs et indirects : stratégie, produits, recrutements, acquisitions, positionnement. Elle se nourrit des comptes annuels, des brevets, de la presse sectorielle, des offres d'emploi, des communiqués et des salons.

La veille **technologique** suit les innovations, la R&D et les ruptures. Ses sources sont les bases de brevets (Espacenet, USPTO, WIPO), les publications scientifiques (Google Scholar, HAL, PubMed), les thèses et les conférences techniques.

La veille **juridique et réglementaire** couvre les lois, les normes, la jurisprudence et les consultations publiques, avec Légifrance, EUR-Lex, le portail « Donnez votre avis » de la Commission européenne et les travaux de l'ISO et du CEN. C'est la plus rentable quand elle est faite tôt : un texte se modifie pendant la consultation, rarement après.

La veille **sociétale** s'intéresse à l'opinion, aux ONG et aux mobilisations, à travers la presse généraliste, les réseaux sociaux, les forums spécialisés et les pétitions. La veille **réputationnelle** en est la version tournée vers soi : mentions dans les médias, avis en ligne, Glassdoor.

La veille **géopolitique** porte sur les risques pays, les tensions, les sanctions et les contrôles à l'exportation. Elle s'appuie sur les listes de l'OFAC et de l'UE, les think tanks et la presse internationale.

Une septième manque souvent, alors qu'elle est la plus utile à la sécurité économique : la veille **capitalistique**. Qui entre au capital de nos fournisseurs, de nos clients, de nos sous-traitants uniques ? Une entreprise peut protéger parfaitement ses secrets et découvrir que l'atelier qui fabrique sa pièce critique a changé de mains.

| Veille | Ce qu'elle suit | Sources types |
|---|---|---|
| **Concurrentielle** | Stratégie, produits, recrutements, acquisitions | Comptes annuels, brevets, offres d'emploi, salons |
| **Technologique** | Innovations, ruptures | Espacenet, USPTO, WIPO, HAL, Google Scholar, thèses |
| **Juridique et réglementaire** | Lois, normes, jurisprudence, consultations | Légifrance, EUR-Lex, portail « Donnez votre avis », ISO, CEN |
| **Sociétale** | Opinion, ONG, mobilisations | Presse, réseaux sociaux, pétitions |
| **Réputationnelle** | Image de l'entreprise | Mentions, avis en ligne, Glassdoor |
| **Géopolitique** | Risque pays, sanctions, contrôles à l'exportation | Listes OFAC et UE, think tanks, presse internationale |

## 25.2 Expression des besoins et organisation

Un dispositif de veille commence par le **besoin**. Il s'agit de traduire la stratégie de l'entreprise en axes, et la question clé est « de quoi ai-je besoin pour décider ? », pas « surveillons tout ». On identifie pour cela les facteurs critiques de succès et les facteurs de risque, puis on se limite à **3 à 5 axes**. Un axe sans décideur identifié disparaît : personne ne le lira. La veille doit aussi viser l'anticipation, et pas seulement le constat de ce qui est déjà arrivé.

Vient ensuite l'**organisation**. Qui veille ? Une cellule IE, des correspondants dans les métiers (R&D, commercial, juridique, achats, direction) et des contributeurs occasionnels. L'information remonte par un formulaire court, pas par un courriel libre : qui, quoi, quand, d'où, fiabilité estimée. Le rythme dépend de l'axe : continu pour la réputation, hebdomadaire pour les concurrents, mensuel pour la géopolitique. La diffusion prend la forme d'une lettre interne, d'un point de direction ou d'une alerte flash, selon le besoin d'en connaître.

Il faut surtout **répondre aux contributeurs**. Un correspondant qui ne reçoit jamais de retour cesse d'écrire en trois mois. Lui dire ce qu'est devenue son information, même en une ligne, est ce qui fait vivre un réseau.

Reste à **capitaliser**, car une veille sans mémoire est une information perdue. Cela suppose des fiches archivées, des cartographies tenues à jour et une recherche interne qui fonctionne : l'entreprise doit savoir ce qu'elle sait, et pouvoir le retrouver. Un réseau d'experts externes, cartographié et entretenu, complète le tout. On l'active à la demande, à condition de ne pas avoir attendu la crise pour prendre contact.

**L'IA a trouvé sa place dans la veille.** Elle résume, traduit et regroupe bien. Mais elle crée aussi des risques nouveaux, que la DGSI a illustrés par des cas concrets.[^ie-f117] On en tire trois règles :

- **Rien de confidentiel dans un outil grand public**, même pour une traduction. Des salariés d'une entreprise stratégique l'ont fait à l'insu de leur direction.
- **Ne pas déléguer l'évaluation d'un partenaire** à un outil d'IA sans vérifier. Une société l'a fait, sans contrôle humain ni connaissance des biais de l'outil.
- **Se rappeler que vos requêtes parlent de vous.** Une série de questions sur un concurrent ou une cible d'acquisition révèle votre projet au fournisseur de l'outil.

## 25.3 Trois dispositifs selon la taille

Le même principe donne des organisations très différentes. Une PME n'a pas besoin d'une cellule de veille, et un groupe ne peut pas se contenter d'un lecteur de flux.

| | **PME** | **ETI** | **Groupe** |
|---|---|---|---|
| **Qui** | Une personne, une demi-journée par semaine | Un responsable et 8 à 15 correspondants | Une cellule, des relais par métier et par pays |
| **Axes** | 2 ou 3 | 4 ou 5 | 5 par branche, et un socle commun |
| **Outils** | Flux, alertes, tableur | Plateforme partagée | Plateforme, bases payantes, analystes |
| **Produit** | Un message le lundi | Une lettre mensuelle et des alertes | Notes, tableaux, point au comité de direction |
| **Risque principal** | Tout s'arrête quand la personne part | Le réseau s'essouffle | On produit pour produire |

Le risque de la dernière ligne dit où porter l'effort. Dans une PME, on écrit la méthode sur une page et l'on désigne un remplaçant. Dans une ETI, on nourrit les correspondants. Dans un groupe, on supprime chaque année les produits que personne n'ouvre.

## 25.4 Faire vivre un réseau de correspondants

Un correspondant est un volontaire qui a déjà un métier. On obtient peu de lui par une note de service, et beaucoup avec quatre attentions.

On lui demande **peu** : cinq lignes, deux fois par mois. On lui donne **une question précise** plutôt qu'un thème, car « a-t-on vu ce concurrent chez nos clients italiens ? » se répond, alors que « surveille l'Italie » ne se répond pas. On lui **rend compte** de l'usage de son information. Enfin, on le **protège** : ce qu'il apprend d'un client sous confidentialité ne doit pas être transmis, et c'est à nous de le lui rappeler avant qu'il se mette en faute.

Une réunion par trimestre, d'une heure, avec un cas réel raconté par l'un d'entre eux, entretient mieux le réseau qu'un outil neuf.

## 25.5 Mesurer l'utilité, et savoir arrêter

Compter les articles lus mesure la fatigue. On mesure l'utilité en tenant un registre de trois colonnes : la date, l'information transmise, **la décision qu'elle a changée**. À la fin du trimestre, il contient trois lignes ou trente, et c'est le meilleur argument devant une direction financière.

Le même registre dit quoi supprimer. Un axe qui n'a servi à rien en un an est arrêté, ou ramené à une alerte automatique. Il n'y a qu'une exception : les risques rares et graves, comme le changement de contrôle d'un fournisseur unique. On y accepte de longs silences, parce que l'on surveille pour le jour où ils cesseront.

[^ie-f117]: DGSI, [flash ingérence n° 117](https://www.dgsi.interieur.gouv.fr/sites/dgsi/files/medias/documents/2025-12/Flash_117_0.pdf), décembre 2025.
