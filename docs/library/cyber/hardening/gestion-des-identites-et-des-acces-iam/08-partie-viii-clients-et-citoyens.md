---
title: Partie VIII — Clients et citoyens
source: Cyber/05 Hardening/Identités & accès/Gestion des identités et des accès (IAM).md
note: Gestion des identités et des accès (IAM)
up:
- - Gestion des identités et des accès (IAM)
  - index.md
---

## 31.5 L'agent qui en appelle un autre

Un agent peut confier une partie de sa tâche à un second, qui en sollicite un troisième. Chaque passage pose la même question : au nom de qui agit-on encore ? Sans précaution, la chaîne se termine par un service qui voit arriver une demande parfaitement authentifiée, sans pouvoir remonter jusqu'à la personne à l'origine.

La règle de conception tient en trois points. Les droits ne peuvent que **diminuer** d'un maillon à l'autre. Le jeton garde la **trace** de toute la chaîne. Et chaque maillon obtient un jeton destiné au suivant, au lieu de lui transmettre le sien. Lorsqu'un produit ne permet rien de tout cela, ce qui est fréquent, on évite de l'employer pour des actions irréversibles.


## 31.6 Retrouver les agents déjà là

Les agents arrivent rarement par la porte. Un service active une option de son logiciel, un développeur installe un connecteur, un salarié relie son assistant personnel à sa messagerie professionnelle. On les découvre en examinant les autorisations OAuth récentes, les clés d'API créées pour des services d'IA, les dépenses par carte et les identités non humaines apparues depuis six mois. Le ton employé compte beaucoup. Si le premier recensé se voit interdire son outil, il n'y aura pas de deuxième déclaration.


## Chapitre 32 — Les comptes des clients

Gérer les comptes de deux millions de clients n'a presque rien à voir avec ceux de quatre mille salariés. On ne peut ni les former, ni leur imposer un matériel, ni les convoquer. S'ils sont agacés, ils partent.

### 32.1 Le bon équilibre

La gestion des identités des clients, le *CIAM*, poursuit deux buts en tension : **faire entrer facilement** les bonnes personnes et **décourager** les autres. Chaque champ ajouté au formulaire d'inscription fait fuir une partie des visiteurs. Chaque contrôle retiré ouvre une porte.

La réponse est la **progressivité**. On demande peu au départ, une adresse suffit. On demande davantage quand l'enjeu augmente : au premier achat, au changement d'adresse de livraison, à la modification du compte bancaire. Un contrôle discret évalue le risque en arrière-plan, d'après l'appareil et les habitudes, et n'intervient que si quelque chose cloche.

### 32.2 Les attaques propres au grand public

Le **bourrage d'identifiants** arrive par vagues de centaines de milliers de tentatives, avec des couples volés ailleurs. On le reconnaît à un taux d'échec anormal. La limitation de cadence, la détection des robots et surtout la vérification des mots de passe déjà compromis le rendent peu rentable.

La **création massive de faux comptes** sert à exploiter des offres de bienvenue ou à publier de faux avis. L'**énumération** consiste à deviner qui est client, parce que le formulaire répond « cette adresse n'existe pas ». Un message identique dans tous les cas supprime l'information, y compris dans la page de réinitialisation, où on l'oublie toujours.

La **prise de contrôle** d'un compte se termine par un changement d'adresse ou d'IBAN. C'est à ce moment qu'il faut concentrer l'effort : nouvelle authentification, message envoyé sur **l'ancien** canal, délai de vingt-quatre heures avant prise d'effet.

### 32.3 Les clés d'accès changent la donne

Pour le grand public, les clés d'accès réunissent sécurité et simplicité, une combinaison rare. L'indice d'octobre 2026 de la FIDO Alliance, établi à partir de quinze grands services, confirme leur diffusion.[^fido-index] On les propose juste après une connexion réussie, avec une phrase simple comme « utilisez votre empreinte la prochaine fois », sans prononcer un seul terme technique.

### 32.4 Construire ou acheter

Développer soi-même la connexion paraît simple jusqu'à la liste de tout ce qu'il faut prévoir : réinitialisation, verrouillage, plusieurs facteurs, sessions, export des données, suppression. Sauf raison forte, on utilise un service spécialisé ou un logiciel libre éprouvé tel que Keycloak. Le critère à ne pas négliger est la **sortie** : pourra-t-on exporter les comptes, empreintes de mots de passe comprises, le jour où l'on voudra partir ?

[^fido-index]: FIDO Alliance, [*Passkey Index*](https://fidoalliance.org/passkey-index-2026/), octobre 2026.

---


## Chapitre 33 — L'identité électronique

de FranceConnect au portefeuille européen

L'État délivre déjà notre identité dans le monde physique. Le même rôle se construit en ligne, avec des conséquences pour les entreprises.

### 33.1 FranceConnect et ses variantes

**FranceConnect** permet de se connecter à un service public avec un compte que l'on possède déjà, impôts ou assurance maladie par exemple. C'est une fédération, exactement au sens du chapitre 11, dont l'État est le guichet. La direction interministérielle du numérique annonçait 45 millions d'utilisateurs en mai 2026.

**FranceConnect+** exige une identité vérifiée à un niveau plus élevé et sert aux démarches sensibles, comme l'utilisation des droits à la formation. **France Identité**, l'application qui s'appuie sur la carte d'identité à puce, permet d'y accéder et de fabriquer des justificatifs à usage unique, bien préférables à la photocopie de la carte qui finit dans une boîte aux lettres électronique.

**ProConnect** joue ce rôle pour les professionnels. Plus de 120 services partenaires l'acceptent, et une organisation peut y brancher son propre fournisseur d'identité.[^proconnect] Pour une entreprise qui travaille avec l'administration, c'est un raccordement à examiner.

### 33.2 Le portefeuille européen

Le règlement **eIDAS** révisé en 2024 oblige chaque État membre à proposer un **portefeuille d'identité numérique**. L'échéance était fixée à la fin de décembre 2026. En France, la direction interministérielle a annoncé une disponibilité **courant 2027**.[^eudi-fr]

L'idée dépasse la connexion. Le portefeuille contient des **attestations** signées par ceux qui font autorité : identité, permis de conduire, diplôme, qualification professionnelle. L'utilisateur choisit ce qu'il montre. Il peut prouver qu'il est majeur **sans donner sa date de naissance**. Ce principe, la *divulgation sélective*, renverse l'habitude de tout photocopier.

Trois rôles structurent le système. L'**émetteur** signe l'attestation, le **détenteur** la conserve, le **vérificateur** la contrôle sans interroger l'émetteur, qui ignore donc où elle est présentée.

### 33.3 Ce que cela change pour une entreprise

Certaines grandes plateformes et des secteurs réglementés, dont la banque et les télécommunications, devront **accepter** ce portefeuille lorsqu'une authentification forte est exigée, selon un calendrier qui court à partir des textes d'application. Pour les autres, c'est une occasion : vérifier un diplôme ou une identité à l'embauche sans conserver de copie, ouvrir un compte client en trente secondes.

Il n'est pas urgent de développer. Il est utile de **recenser les endroits où l'on collecte des copies de pièces d'identité**, d'abord parce que cette collecte est souvent excessive au regard du RGPD, ensuite parce que ce sont exactement les endroits où l'attestation remplacera la photocopie.

[^proconnect]: [ProConnect](https://www.proconnect.gouv.fr/), site officiel, consulté en décembre 2026.
[^eudi-fr]: Le Monde informatique, [« Identité numérique européenne : le portefeuille EUDI attendu en France courant 2027 »](https://www.lemondeinformatique.fr/donnees-ia/identite-numerique-europeenne-le-portefeuille-eudi-attendu-en-france-courant-2027).

---


## Chapitre 34 — L'identité sans la surveillance

Un système qui sait qui se connecte, quand, d'où et à quoi produit un journal détaillé de la vie au travail. La sécurité en a besoin. Le droit et la décence imposent des limites.

### 34.1 Les données de l'identité

Trois principes guident la conception. La **finalité** : les journaux de connexion servent à la sécurité, et leur usage pour contrôler les horaires est un détournement. La **minimisation** : une application n'a pas besoin de recevoir la date de naissance parce que l'annuaire la contient, et les attributs transmis dans les attestations se règlent un par un. La **durée** : la CNIL recommande en général de conserver les journaux entre six mois et un an, davantage dans des cas justifiés.[^cnil-journal]

### 34.2 La biométrie

Quand l'empreinte reste dans le téléphone et ne fait que débloquer une clé, l'entreprise ne traite pas de donnée biométrique. C'est le cas des clés d'accès. Quand elle est stockée sur un serveur, par exemple pour un contrôle d'accès aux locaux, il s'agit d'une donnée sensible, encadrée en France par un règlement type et soumise à une analyse d'impact. La première architecture est presque toujours préférable.

### 34.3 Le téléphone personnel

Demander à un salarié d'installer une application d'authentification sur son propre téléphone est courant et pose une vraie question. Certains refusent, et ils en ont le droit. La solution est de proposer **systématiquement** une autre possibilité, une clé physique à une trentaine d'euros. Le débat disparaît, et la clé est d'ailleurs plus sûre.

### 34.4 L'analyse des comportements

Les outils qui attribuent une note de risque à chaque personne fonctionnent à partir de ses habitudes. Il faut informer les salariés et leurs représentants, limiter l'accès à ces notes, exiger qu'un humain examine le cas avant toute conséquence, et vérifier que le système ne pénalise pas mécaniquement ceux qui travaillent autrement : horaires décalés, voyages fréquents, outils d'accessibilité.

[^cnil-journal]: [CNIL](https://www.cnil.fr/fr/la-cnil-publie-une-recommandation-relative-aux-mesures-de-journalisation), recommandation relative aux mesures de journalisation, délibération n° 2021-122 du 14 octobre 2021.

---
