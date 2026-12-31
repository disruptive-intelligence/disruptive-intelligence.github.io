---
title: Architecture des systèmes d'information
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
format: cours
revue: '2026-12-31'
---

*Comprendre, lire et concevoir un système d'information*

**Cours complet — 51 chapitres • 9 parties • 16 architectures • 3 cas de synthèse • 15 mini-labs • annexes** — *à jour au 31 décembre 2026*

*Composants • Réseaux et zones • Flux • Lecture de schémas • Cloud • Sécurité • Conception*

---

## Avant de commencer

Sur un schéma d'architecture, un système d'information paraît simple : quelques boîtes, quelques traits, un nuage en haut et une base de données en bas. Pourtant, celui qui le découvre ne sait souvent pas quoi en faire. Il reconnaît des noms de composants, mais pas les raisons de leur présence, ni ce qui se passerait si l'un d'eux disparaissait, ni ce que le dessin a laissé de côté.

Ce cours apprend à lire une architecture, puis à en proposer une. Il part de zéro : aucune connaissance en réseau ou en administration n'est nécessaire, un préambule donne le strict minimum au début de la Partie II. Il va en revanche assez loin dans le raisonnement. À la fin, vous devez pouvoir regarder un système que vous n'avez pas conçu, reconstituer les choix qui l'ont produit, repérer ce qui manque et poser les bonnes questions à ceux qui l'exploitent.

### À qui s'adresse ce cours

Il s'adresse d'abord à ceux qui doivent comprendre un système d'information sans être chargés de le construire : analyste en cybersécurité, responsable de la sécurité, chef de projet, auditeur, personne qui gère les vulnérabilités ou qui participe à une cellule de crise. Tous prennent des décisions qui dépendent de l'architecture, souvent sans avoir appris à la lire.

Il convient aussi à l'administrateur qui connaît très bien sa partie du système et veut comprendre l'ensemble, ou à celui qui se prépare à un rôle d'architecte. La Partie IX aborde la conception, avec les limites qu'un cours doit reconnaître.

### Les huit principes de lecture

Huit principes reviennent dans tout le cours. Ils sont présentés ici une fois pour toutes, puis appelés par leur nom.

**Le principe des trois flux.** Dans un système d'information circulent trois choses différentes, et il ne faut jamais les confondre. Le *flux métier* est ce que le service transporte ou traite : une page, un fichier, un enregistrement. S'il s'interrompt, le service ne remplit plus son objet. Le *flux de dépendance* est ce sans quoi le service ne peut pas s'établir : la traduction d'un nom en adresse, l'authentification, la validation d'un certificat, la synchronisation des horloges. S'il s'interrompt, le service s'arrête sans que l'on comprenne pourquoi. Le *flux d'exploitation*, enfin, permet de tenir, d'observer et de restaurer le service : journaux, métriques, supervision, sauvegarde, administration. S'il s'interrompt, le service continue, mais l'on devient aveugle.

La distinction entre les deux derniers est la plus utile. Tout ce qui n'est pas du contenu utile n'est pas pour autant une dépendance. Ranger la collecte de journaux avec la résolution de noms ferait croire qu'une application tombe quand les journaux ne partent plus, alors qu'elle continue de tourner et que le vrai problème est ailleurs.

**Le principe de la contrainte.** La taille d'une organisation ne justifie jamais à elle seule un composant. C'est la contrainte qui le justifie. Une organisation de douze mille personnes n'a aucun besoin, par principe, d'une infrastructure d'annuaire complexe. Quand elle en a une, c'est le résultat d'une acquisition, d'une exigence d'isolement ou d'une dette historique. La question à poser devant chaque composant est donc : *à partir de quelle contrainte devient-il nécessaire ?*

**Le principe de coupe.** On descend dans le fonctionnement interne d'un mécanisme jusqu'au niveau nécessaire pour comprendre une décision d'architecture, et pas plus bas. Prenons la résolution de noms. Il faut savoir qu'un client demande un nom, reçoit une adresse et se connecte ; qu'il existe des serveurs qui cherchent la réponse et d'autres qui la détiennent ; qu'un cache peut masquer une panne ; que la vue depuis l'intérieur et la vue depuis l'extérieur peuvent différer. En revanche, le format des messages, les algorithmes de choix du serveur ou la configuration d'un logiciel précis n'aident pas à lire un schéma. La même coupe s'applique à l'annuaire, aux certificats, au routage, au stockage et à l'orchestration.

**Le principe du coût.** Ajouter n'est jamais gratuit. Avant d'ajouter un composant, il faut savoir énoncer la contrainte qu'il résout et le coût qu'il introduit. Un load balancer (répartiteur de charge) permet de survivre à la panne d'un serveur, mais c'est un équipement de plus à exploiter, à corriger, à surveiller, et un nouveau point de rupture s'il est seul. Une PKI (infrastructure de clés) interne donne la maîtrise des certificats, mais impose une hiérarchie à maintenir et des expirations à suivre. Une segmentation supplémentaire limite la propagation d'une attaque, mais ajoute des flux à ouvrir et rend le dépannage plus difficile. Un second site protège d'un sinistre, à condition de tester régulièrement le basculement. Quant à l'orchestration de conteneurs, elle apporte densité et reproductibilité, au prix d'un système distribué complet à exploiter. Ce principe combat un réflexe courant : construire une architecture en collectionnant des briques.

**Le principe du visuel.** Un schéma porte de l'information, il ne décore pas le texte. Quand une figure apparaît dans ce cours, prenez le temps de la lire avant l'explication qui suit.

**Le principe du modèle.** Un modèle est un outil de raisonnement, pas une loi technique. Pour rendre les mécanismes lisibles, il faut les simplifier, et l'architecture est justement un domaine où les exceptions sont nombreuses. Quand une règle est énoncée ici sous une forme absolue, il s'agit soit d'un raccourci, signalé comme tel, soit d'une doctrine assumée, comme *toute architecture est un compromis*.

**Le principe d'hypothèse.** Lire un schéma produit des hypothèses à confirmer, jamais des identifications certaines. Un port ouvert, une position, un ensemble de connexions forment un faisceau d'indices. La bonne démarche consiste à proposer le rôle le plus probable d'un composant, puis à dire ce qu'il faudrait vérifier.

**Le principe de preuve.** Un schéma révèle une *intention* de redondance. Seul un test établit une *capacité* de basculement. Deux composants dessinés côte à côte peuvent partager une alimentation, un hôte de virtualisation, un stockage, un site, un segment réseau ou un service tiers sans que rien ne le montre. Chaque fois que ce cours conclut à une redondance, il précise donc ce qu'il faudrait contrôler pour que la conclusion tienne.

### Ce qu'il faut maîtriser, reconnaître, approfondir

Mémoriser vingt-cinq sigles au même niveau ne sert à rien. Le cours distingue trois degrés d'exigence.

| Niveau | Ce qui est attendu | Exemples |
|---|---|---|
| **À maîtriser** | Savoir raisonner avec : expliquer le rôle, les dépendances, l'effet d'une panne et les compromis | Résolution de noms, routage, pare-feu, segmentation, identité, certificats, virtualisation, stockage |
| **À reconnaître** | Savoir ce que cela signifie sur un schéma ou en réunion, et quelle question poser | BGP, MPLS, SD-WAN, VXLAN, HSM, NAC, hyperconvergence, service mesh |
| **À approfondir** | Savoir que cela existe et où chercher | Configuration des protocoles de routage, administration d'un réseau de stockage, conception d'un système distribué |

Le premier niveau est le corps du cours. Le deuxième est traité dans des sections intitulées « À reconnaître », placées là où la notion devient naturelle. Elles expliquent toujours ce que c'est, le problème résolu, l'endroit où on le rencontre, ce que cela change dans les flux et les dépendances, le coût ou le risque ajouté, et la question à poser. Vous n'avez pas besoin de savoir configurer ces technologies ; vous devez comprendre ce que leur présence implique.

### Comment travailler avec ce cours

Certaines sections reviennent sous le même nom. Les *scénarios* racontent une panne réelle : le symptôme, la première idée que l'on a, la cause véritable et ce que le schéma aurait dû montrer. Les *trois tailles* comparent le même composant dans trois organisations. Le *vocabulaire de réunion* traduit les phrases entendues sur le terrain et indique ce qu'il faut vérifier avant de les croire. Les *mini-labs* sont des exercices sur schéma : cherchez avant de lire le corrigé, c'est là que l'œil se forme.

Chaque chapitre se termine par une synthèse et des questions. L'ordre compte dans les Parties I et II, qui posent le regard et le vocabulaire. Ensuite, vous pouvez circuler plus librement.

---

## Fil rouge : HELIOMED, et deux autres organisations

Le cours suit un groupe fictif, **HELIOMED**, qui fabrique des dispositifs médicaux connectés. Il compte 1 380 salariés et trois sites : Lyon, Nantes et l'usine de Saint-Étienne. En décembre 2025, **Amélie Roux**, administratrice système à Nantes depuis quatre ans, se voit confier l'inventaire du système d'information du groupe. Elle connaît bien sa vingtaine de serveurs, mais pas l'ensemble. Avant de compter, elle va devoir apprendre à lire.

Trois autres personnes l'accompagnent : **Claire Nadeau**, responsable de la sécurité du groupe, **Malik Ferhaoui**, responsable de l'exploitation, et **Sonia Weber**, directrice des systèmes d'information. HELIOMED apparaît aussi dans d'autres cours de cette Bibliothèque, notamment [Maintien en condition de sécurité (MCS)](../../../cyber/vulnerabilites/maintien-en-condition-de-securite-mcs/index.md), à des dates ultérieures.

Deux organisations servent de comparaison. **Atelier Martin** est une menuiserie industrielle de 40 personnes, sur un seul site, dont l'informatique est tenue à mi-temps par une personne. **Novaris** est un groupe de distribution de 12 000 salariés, présent sur 40 sites dans six pays, avec 180 informaticiens. Elles ne sont pas là pour montrer ce qu'il faut avoir à telle ou telle taille, mais pour faire apparaître la contrainte qui explique chaque écart.

---

## Sommaire

- [PARTIE I — Lire un système d'information](01-partie-i-lire-un-systeme-d-information/index.md)
    - [Chapitre 1 — Pourquoi un système d'information ressemble à ça](01-partie-i-lire-un-systeme-d-information/01-chapitre-1-pourquoi-un-systeme-d-information-resse.md)
    - [Chapitre 2 — Le vocabulaire](01-partie-i-lire-un-systeme-d-information/02-chapitre-2-le-vocabulaire.md)
    - [Chapitre 3 — Comment lire un schéma](01-partie-i-lire-un-systeme-d-information/03-chapitre-3-comment-lire-un-schema.md)
    - [Chapitre 4 — La sédimentation](01-partie-i-lire-un-systeme-d-information/04-chapitre-4-la-sedimentation.md)
    - [Chapitre 5 — Les grandes zones](01-partie-i-lire-un-systeme-d-information/05-chapitre-5-les-grandes-zones.md)
    - [Chapitre 6 — Le poste utilisateur](01-partie-i-lire-un-systeme-d-information/06-chapitre-6-le-poste-utilisateur.md)
    - [Chapitre 7 — Ce que fait un architecte, ce que fait un lecteur](01-partie-i-lire-un-systeme-d-information/07-chapitre-7-ce-que-fait-un-architecte-ce-que-fait-u.md)
- [PARTIE II — Les composants d'infrastructure](02-partie-ii-les-composants-d-infrastructure/index.md)
    - [Préambule — Le socle réseau minimal](02-partie-ii-les-composants-d-infrastructure/01-preambule-le-socle-reseau-minimal.md)
    - [Chapitre 8 — Le switch (commutateur)](02-partie-ii-les-composants-d-infrastructure/02-chapitre-8-le-switch-commutateur.md)
    - [Chapitre 9 — Le routeur](02-partie-ii-les-composants-d-infrastructure/03-chapitre-9-le-routeur.md)
    - [Chapitre 10 — Le pare-feu](02-partie-ii-les-composants-d-infrastructure/04-chapitre-10-le-pare-feu.md)
    - [Chapitre 11 — Le proxy (serveur mandataire)](02-partie-ii-les-composants-d-infrastructure/05-chapitre-11-le-proxy-serveur-mandataire.md)
    - [Chapitre 12 — Le reverse proxy (mandataire inverse)](02-partie-ii-les-composants-d-infrastructure/06-chapitre-12-le-reverse-proxy-mandataire-inverse.md)
    - [Chapitre 13 — Le load balancer (répartiteur de charge)](02-partie-ii-les-composants-d-infrastructure/07-chapitre-13-le-load-balancer-repartiteur-de-charge.md)
    - [Chapitre 14 — Le DNS (résolution de noms)](02-partie-ii-les-composants-d-infrastructure/08-chapitre-14-le-dns-resolution-de-noms.md)
    - [Chapitre 15 — Le DHCP (attribution d'adresses)](02-partie-ii-les-composants-d-infrastructure/09-chapitre-15-le-dhcp-attribution-d-adresses.md)
    - [Chapitre 16 — L'annuaire (Active Directory, LDAP)](02-partie-ii-les-composants-d-infrastructure/10-chapitre-16-l-annuaire-active-directory-ldap.md)
    - [Chapitre 17 — La PKI (infrastructure de clés)](02-partie-ii-les-composants-d-infrastructure/11-chapitre-17-la-pki-infrastructure-de-cles.md)
- [PARTIE III — Les serveurs et l'exécution](03-partie-iii-les-serveurs-et-l-execution/index.md)
    - [Chapitre 18 — Le serveur web](03-partie-iii-les-serveurs-et-l-execution/01-chapitre-18-le-serveur-web.md)
    - [Chapitre 19 — Le serveur applicatif](03-partie-iii-les-serveurs-et-l-execution/02-chapitre-19-le-serveur-applicatif.md)
    - [Chapitre 20 — La base de données](03-partie-iii-les-serveurs-et-l-execution/03-chapitre-20-la-base-de-donnees.md)
    - [Chapitre 21 — Le serveur de fichiers](03-partie-iii-les-serveurs-et-l-execution/04-chapitre-21-le-serveur-de-fichiers.md)
    - [Chapitre 22 — La messagerie](03-partie-iii-les-serveurs-et-l-execution/05-chapitre-22-la-messagerie.md)
    - [Chapitre 23 — La virtualisation](03-partie-iii-les-serveurs-et-l-execution/06-chapitre-23-la-virtualisation.md)
- [PARTIE IV — Les réseaux et les zones](04-partie-iv-les-reseaux-et-les-zones/index.md)
    - [Chapitre 24 — Le LAN (réseau local) et la segmentation](04-partie-iv-les-reseaux-et-les-zones/01-chapitre-24-le-lan-reseau-local-et-la-segmentation.md)
    - [Chapitre 25 — La DMZ (zone démilitarisée)](04-partie-iv-les-reseaux-et-les-zones/02-chapitre-25-la-dmz-zone-demilitarisee.md)
    - [Chapitre 25 bis — L'interconnexion, le RIE et l'accès à Internet](04-partie-iv-les-reseaux-et-les-zones/03-chapitre-25-bis-l-interconnexion-le-rie-et-l-acces.md)
    - [Chapitre 26 — Le WAN (réseau étendu) et les sites distants](04-partie-iv-les-reseaux-et-les-zones/04-chapitre-26-le-wan-reseau-etendu-et-les-sites-dist.md)
    - [Chapitre 27 — Le réseau d'administration](04-partie-iv-les-reseaux-et-les-zones/05-chapitre-27-le-reseau-d-administration.md)
    - [Chapitre 28 — Le réseau industriel](04-partie-iv-les-reseaux-et-les-zones/06-chapitre-28-le-reseau-industriel.md)
- [PARTIE V — Les flux](05-partie-v-les-flux/index.md)
    - [Chapitre 29 — Suivre une requête](05-partie-v-les-flux/01-chapitre-29-suivre-une-requete.md)
    - [Chapitre 30 — Suivre une authentification](05-partie-v-les-flux/02-chapitre-30-suivre-une-authentification.md)
    - [Chapitre 31 — Suivre une session](05-partie-v-les-flux/03-chapitre-31-suivre-une-session.md)
    - [Chapitre 32 — Suivre une donnée](05-partie-v-les-flux/04-chapitre-32-suivre-une-donnee.md)
    - [Chapitre 33 — Suivre un secret](05-partie-v-les-flux/05-chapitre-33-suivre-un-secret.md)
    - [Chapitre 34 — Suivre un journal](05-partie-v-les-flux/06-chapitre-34-suivre-un-journal.md)
    - [Chapitre 35 — Du serveur au service](05-partie-v-les-flux/07-chapitre-35-du-serveur-au-service.md)
- [PARTIE VI — Lire une architecture](06-partie-vi-lire-une-architecture/index.md)
    - [Chapitre 36 — La grille de lecture en sept passes](06-partie-vi-lire-une-architecture/01-chapitre-36-la-grille-de-lecture-en-sept-passes.md)
    - [Chapitre 37 — Seize architectures](06-partie-vi-lire-une-architecture/02-chapitre-37-seize-architectures.md)
    - [Chapitre 38 — Les tiers sur un schéma](06-partie-vi-lire-une-architecture/03-chapitre-38-les-tiers-sur-un-schema.md)
- [PARTIE VII — Les architectures modernes](07-partie-vii-les-architectures-modernes/index.md)
    - [Chapitre 39 — Le cloud](07-partie-vii-les-architectures-modernes/01-chapitre-39-le-cloud.md)
    - [Chapitre 40 — L'hybride](07-partie-vii-les-architectures-modernes/02-chapitre-40-l-hybride.md)
    - [Chapitre 41 — Conteneurs et orchestration](07-partie-vii-les-architectures-modernes/03-chapitre-41-conteneurs-et-orchestration.md)
    - [Chapitre 42 — Microservices, fonctions et services en ligne](07-partie-vii-les-architectures-modernes/04-chapitre-42-microservices-fonctions-et-services-en.md)
- [PARTIE VIII — La vue cybersécurité](08-partie-viii-la-vue-cybersecurite/index.md)
    - [Chapitre 43 — Où peut-on agir ?](08-partie-viii-la-vue-cybersecurite/01-chapitre-43-ou-peut-on-agir.md)
    - [Chapitre 44 — Placer les dispositifs](08-partie-viii-la-vue-cybersecurite/02-chapitre-44-placer-les-dispositifs.md)
    - [Chapitre 45 — Ce que l'architecture impose au reste](08-partie-viii-la-vue-cybersecurite/03-chapitre-45-ce-que-l-architecture-impose-au-reste.md)
- [PARTIE IX — Concevoir](09-partie-ix-concevoir/index.md)
    - [Chapitre 46 — Les quatre questions du concepteur](09-partie-ix-concevoir/01-chapitre-46-les-quatre-questions-du-concepteur.md)
    - [Chapitre 47 — Concevoir sous contrainte](09-partie-ix-concevoir/02-chapitre-47-concevoir-sous-contrainte.md)
    - [Chapitre 48 — Quatre conceptions guidées](09-partie-ix-concevoir/03-chapitre-48-quatre-conceptions-guidees.md)
    - [Chapitre 49 — Critiquer une architecture](09-partie-ix-concevoir/04-chapitre-49-critiquer-une-architecture.md)
    - [Chapitre 50 — Ce qu'un schéma ne dira jamais](09-partie-ix-concevoir/05-chapitre-50-ce-qu-un-schema-ne-dira-jamais.md)
- [Cas A — Le schéma qu'on vous donne le premier jour](10-cas-a-le-schema-qu-on-vous-donne-le-premier-jour.md)
- [Cas B — Le service qui tombe](11-cas-b-le-service-qui-tombe.md)
- [Cas C — Concevoir sous contrainte réelle](12-cas-c-concevoir-sous-contrainte-reelle.md)
- [Annexes](13-annexes/index.md)
    - [Annexe A — Glossaire](13-annexes/01-annexe-a-glossaire.md)
    - [Annexe B — Fiches composants](13-annexes/02-annexe-b-fiches-composants.md)
    - [Annexe B bis — Index des notions à reconnaître](13-annexes/03-annexe-b-bis-index-des-notions-a-reconnaitre.md)
    - [Annexe C — La grille en sept passes](13-annexes/04-annexe-c-la-grille-en-sept-passes.md)
    - [Annexe D — Conventions de schéma](13-annexes/05-annexe-d-conventions-de-schema.md)
    - [Annexe E — Catalogue des schémas](13-annexes/06-annexe-e-catalogue-des-schemas.md)
    - [Annexe F — Les seize architectures](13-annexes/07-annexe-f-les-seize-architectures.md)
    - [Annexe G — Pièges de lecture](13-annexes/08-annexe-g-pieges-de-lecture.md)
    - [Annexe H — Ce qui n'est jamais dessiné](13-annexes/09-annexe-h-ce-qui-n-est-jamais-dessine.md)
    - [Annexe I — Les cinq actions et leurs emplacements](13-annexes/10-annexe-i-les-cinq-actions-et-leurs-emplacements.md)
    - [Annexe J — Grille de conception et registre des compromis](13-annexes/11-annexe-j-grille-de-conception-et-registre-des-comp.md)
    - [Annexe K — Raccordement aux autres cours](13-annexes/12-annexe-k-raccordement-aux-autres-cours.md)
    - [Annexe L — Checklists](13-annexes/13-annexe-l-checklists.md)
