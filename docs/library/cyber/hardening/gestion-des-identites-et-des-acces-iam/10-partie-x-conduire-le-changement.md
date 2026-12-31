---
title: Partie X — Conduire le changement
source: Cyber/05 Hardening/Identités & accès/Gestion des identités et des accès (IAM).md
note: Gestion des identités et des accès (IAM)
up:
- - Gestion des identités et des accès (IAM)
  - index.md
---

## Chapitre 38 — Qui décide, qui fait

Un programme d'identités touche tous les services et n'appartient naturellement à aucun. C'est la première cause d'échec, loin devant la technique.

### 38.1 Les rôles

La **direction générale** arbitre et signe la politique, sans quoi aucun service n'acceptera de perdre un droit. Les **ressources humaines** sont propriétaires de la vérité sur les personnes. Les **responsables métier** sont propriétaires de leurs applications et de leurs rôles : eux seuls savent si un droit est justifié. L'**équipe identités** fournit la plateforme, les règles et l'accompagnement. La **sécurité** fixe les exigences et surveille. Le **contrôle interne** définit les incompatibilités. Le **délégué à la protection des données** veille aux usages. Le **support** est en première ligne.

|Activité|Décide|Réalise|Consulté|
|--------|------|-------|--------|
|Créer l'identité d'un salarié|Ressources humaines|Équipe identités|Responsable|
|Définir un rôle métier|Responsable métier|Équipe identités|Contrôle interne|
|Approuver un accès sensible|Propriétaire de la ressource|Plateforme|Sécurité|
|Réinitialiser un compte à privilèges|Sécurité|Équipe dédiée|Responsable|
|Revoir les droits|Responsable métier|Responsable métier|Équipe identités|
|Accorder une dérogation|Sécurité et métier|Équipe identités|Direction si durée longue|

### 38.2 Les métiers

L'équipe réunit des profils variés : un **architecte** qui dessine l'ensemble, des **ingénieurs** qui raccordent les applications, un **analyste de gouvernance** qui parle aux métiers et construit les rôles, un **administrateur des accès à privilèges**, et un responsable de produit. Dans une petite structure, une ou deux personnes portent tout cela. Il est alors plus utile de recruter quelqu'un qui sait dialoguer avec les ressources humaines qu'un expert d'un outil particulier.

### 38.3 La politique, en deux pages

Une bonne politique d'accès tient en deux pages et se lit sans juriste. Elle énonce que tout accès est personnel, justifié, limité, tracé et révocable, puis fixe quelques nombres : délai de fermeture après un départ, durée maximale d'un accès exceptionnel, fréquence des revues. Les détails vont dans des procédures séparées. Un modèle figure en annexe B.

---


## Chapitre 39 — Choisir ses outils

Le marché est abondant et les démonstrations, séduisantes. La question utile n'est pas « quel est le meilleur ? » mais « lequel serons-nous capables de faire vivre ? ».

### 39.1 Partir de ce que l'on a

La plupart des organisations paient déjà, dans leur suite bureautique, un fournisseur d'identité complet dont elles utilisent le tiers. Activer ce qui existe coûte moins cher et va plus vite. Un outil dédié se justifie quand une limite précise a été rencontrée : trop d'applications à raccorder, besoin de séparation des tâches, volonté de ne pas dépendre d'un seul éditeur.

Du côté du **logiciel libre**, Keycloak assure la connexion unique, midPoint la gouvernance, FreeIPA un annuaire pour Linux, et Vault ou son dérivé OpenBao les secrets. Leur coût se déplace de la licence vers la compétence. Ils offrent une maîtrise que certains secteurs recherchent, en particulier lorsque la souveraineté compte.

### 39.2 Les questions qui départagent

- **Raccordement** : combien de nos vingt applications principales sont prises en charge, démontrées, et pas seulement annoncées ?
- **Sortie** : comment exporte-t-on les identités, les règles et l'historique ?
- **Panne** : que se passe-t-il pour nos utilisateurs si votre service s'arrête quatre heures ?
- **Journaux** : sont-ils complets, exportables en continu, sans supplément ?
- **Administration** : vos équipes peuvent-elles accéder à notre environnement, et le voit-on ?
- **Localisation** : où se trouvent les données et de quel droit relèvent-elles ?
- **Charge** : combien de personnes faut-il, chez un client de notre taille, pour exploiter l'outil ?
- **Prix complet** : modules, identités non humaines, invités et environnement de test compris ?

La dernière question sur la charge, posée à un client de référence plutôt qu'au vendeur, évite la plupart des mauvaises surprises.

### 39.3 Essayer sur du difficile

Une maquette avec trois applications modernes réussit toujours. On demande donc au candidat de raccorder **la plus pénible** : le vieux progiciel, l'application sans connecteur, la population des intérimaires. Ce qui échoue alors aurait échoué six mois plus tard, après la signature.

---


## Chapitre 40 — Une feuille de route sur vingt-quatre mois

L'ordre des travaux importe plus que leur ampleur. On traite d'abord ce qui arrête les attaques d'aujourd'hui, ensuite ce qui structure, enfin ce qui optimise.

### 40.1 Les trente premiers jours

On cherche des résultats sans projet ni achat. Désactiver les comptes inactifs, par lots. Compter les administrateurs et diviser leur nombre. Imposer plusieurs facteurs à ceux qui restent. Bloquer les protocoles anciens et la connexion par code d'appareil. Interdire aux utilisateurs d'autoriser seuls des applications. Écrire la procédure du support. Créer et tester les comptes de secours.

Ces mesures tiennent sur une page et traitent une grande partie des scénarios de ce cours.

### 40.2 De deux à six mois

On étend les plusieurs facteurs à tous, et une méthode résistante aux populations sensibles. On relie les départs aux ressources humaines, même par un simple envoi quotidien. On isole le niveau 0. On crée le registre des externes. On met les journaux à l'abri pour un an. On répète la réponse à un compte compromis.

### 40.3 De six à douze mois

On raccorde les vingt applications principales à la connexion unique et à l'approvisionnement automatique. On construit les premiers rôles pour les métiers les plus nombreux. On ouvre un catalogue de demandes, avec expiration par défaut. On inventorie les identités non humaines, et l'on supprime les clés permanentes des chaînes de déploiement.

### 40.4 De douze à vingt-quatre mois

On généralise les clés d'accès et l'on **retire** les anciennes méthodes. On installe l'élévation temporaire. On conduit des revues fondées sur l'usage. On met en place la séparation des tâches entre applications. On donne une fiche à chaque agent d'IA. On teste la restauration de l'annuaire.

### 40.5 Les pièges de la conduite

Le premier est de **commencer par l'outil**. On achète une plateforme de gouvernance, on y déverse des données fausses, et l'on obtient un désordre automatisé. Le deuxième est de viser la **perfection des rôles** avant d'agir. Le troisième est d'oublier les **ateliers, magasins et chantiers**, dont les contraintes n'ont rien à voir avec celles du siège. Le dernier est d'annoncer un projet de sécurité, alors que ce qui convainc est « vos nouveaux collègues seront prêts le premier matin ».

> **Fil rouge, épilogue**
> Vingt-quatre mois après l'affaire des virements, un appel arrive au support. La voix est celle du responsable de la paie, jusque dans ses tics de langage. L'agente répond qu'elle le rappelle sur son numéro enregistré. L'homme insiste, puis raccroche. Le vrai responsable, joint deux minutes plus tard, est en réunion à l'étage. L'incident tient en quatre lignes dans le registre. Inès l'affiche au-dessus de son bureau. C'est, dit-elle, le seul indicateur qui lui ait jamais fait plaisir.

---


## Chapitre 41 — Mesurer sans se mentir

Un bon indicateur change une décision. « Nombre de comptes gérés » n'en change aucune.

|Indicateur|Ce qu'il révèle|Repère|
|----------|---------------|------|
|Délai entre un départ et la fermeture du **dernier** accès|La solidité réelle du cycle de vie|Moins de 24 heures ; mesurer le pire cas, pas la moyenne|
|Part des connexions avec une méthode résistante|L'exposition à l'hameçonnage|100 % des administrateurs d'abord|
|Comptes pouvant encore utiliser une méthode faible|Les chemins de repli|En baisse chaque mois|
|Nombre d'administrateurs permanents|La surface la plus dangereuse|Quelques unités, comptes de secours compris|
|Comptes sans propriétaire|La dette accumulée|Tendre vers zéro, humains et machines|
|Taux de retrait en revue|Le sérieux des revues|Ni 0 %, ni 50 %|
|Part des accès exceptionnels avec date de fin|La maîtrise de l'exception|Supérieure à 90 %|
|Délai pour couper un compte compromis|La capacité de réponse|Moins de 15 minutes, mesuré en exercice|
|Accès prêts au premier jour|La valeur pour les métiers|Supérieur à 95 %|

Les repères de cette colonne sont des ordres de grandeur pratiques, et non des seuils issus d'une norme. On les adapte et surtout on suit leur évolution.

La moyenne est l'ennemie de ce domaine. Un délai moyen de départ de six heures peut cacher un prestataire resté actif quatorze mois. On présente donc **la médiane et le pire cas**, avec l'histoire de ce dernier. C'est toujours lui que l'attaquant trouve.

---


## Chapitre 42 — Ce qui vient

Quelques évolutions paraissent assez engagées pour orienter les choix d'aujourd'hui.

Le **mot de passe recule pour de bon**. Depuis septembre 2026, les clés d'accès sont la méthode proposée par défaut dans Entra ID.[^entra-passkey-2] Le combat se déplace vers la récupération de compte et le vol de session.

Les sessions vont être **liées aux appareils**. Quand ce mécanisme sera répandu, le marché des cookies volés perdra beaucoup de sa valeur, et les attaquants devront opérer depuis la machine de la victime.

Les **identités de machines** deviennent la population principale, et les agents la fraction la plus délicate. Les normes de délégation se stabiliseront dans les deux ou trois prochaines années. D'ici là, on construit de façon à pouvoir changer.

Les **attestations vérifiables** entreront dans la vie courante par le portefeuille européen, puis peut-être dans le recrutement et la relation avec les fournisseurs.

La **voix et le visage ne prouvent plus rien** à distance. Toute procédure qui repose sur « je l'ai reconnu » est à réécrire.

Enfin, la **cryptographie post-quantique** touchera les signatures sur lesquelles reposent les jetons et les clés d'accès. Il n'y a rien à acheter aujourd'hui, mais une question à poser à ses fournisseurs, et un inventaire à commencer, comme l'explique [Certificats numériques et PKI en entreprise](../../cryptographie/certificats-numeriques-et-pki-en-entreprise/index.md).

Une chose ne changera pas. Il faudra toujours que quelqu'un sache dire pourquoi telle personne a tel droit, et ait le courage de le retirer.

[^entra-passkey-2]: [Microsoft](https://www.microsoft.com/en-us/security/blog/2026/07/13/microsoft-entra-id-security-updates-passkeys-are-the-default-authentication-method-in-entra-id/), blog de sécurité, 13 juillet 2026.

---
