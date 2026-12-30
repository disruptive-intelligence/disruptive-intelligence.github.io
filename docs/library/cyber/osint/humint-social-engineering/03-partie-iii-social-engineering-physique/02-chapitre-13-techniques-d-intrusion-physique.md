---
title: Chapitre 13 — Techniques d'intrusion physique
source: Cyber/02 OSINT/Facteur humain/HUMINT & social engineering.md
note: HUMINT & social engineering
up:
- - HUMINT & social engineering
  - ../index.md
- - Partie III — Social engineering physique
  - index.md
---

## 13.1 Le tailgating et le piggybacking

Le tailgating (suivre un employé à travers une porte contrôlée) est la technique d'intrusion physique la plus simple et l'une des plus souvent réussies en test. Les gens tiennent la porte par politesse — c'est une norme sociale profondément ancrée que même les programmes de sensibilisation les plus rigoureux peinent à modifier.

La technique est élémentaire : attendre qu'un employé badge et ouvre une porte, puis le suivre en maintenant un flux naturel. Le succès dépend du timing (arriver juste derrière, pas trop loin pour ne pas être remarqué), du comportement (confiant, pressé, naturel — ne pas hésiter, ne pas regarder autour de soi de manière suspecte), et de l'apparence (tenue cohérente avec l'environnement).

Le piggybacking est une variante où le red teamer engage activement la conversation avec l'employé pendant l'approche de la porte, créant un lien social qui rend le refus d'accès encore plus improbable (« après vous — vous avez vu, ils ont encore changé le code du parking ! »).

**Contre-mesures** : tourniquets unitaires (sas qui ne laissent passer qu'une personne par badge), détection de double passage, anti-passback (un badge entré ne peut pas rentrer sans être sorti ; utile contre le prêt de badge, sans effet contre celui qui suit), sensibilisation ciblée du personnel (autorisation de refuser poliment — « désolé, c'est la procédure, chacun doit badger »), culture où la vérification n'est pas perçue comme impolie.

![Tourniquets à panneaux de verre dans une entrée d’immeuble](../../../../assets/humint-social-engineering-tourniquets.webp)

*Des tourniquets à badge : une personne par passage. Une porte battante, elle, laisse entrer tous ceux qui suivent. Image : Fabtron, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Q-Lane_Turnstiles.jpg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr).*

## 13.2 L'impersonation

L'impersonation — se faire passer pour quelqu'un d'autre — est le cœur du social engineering physique. La crédibilité du prétexte est tout. Les prétextes les plus efficaces exploitent des rôles qui ont un accès légitime aux locaux et qui ne sont pas questionnés.

**Le prestataire IT.** Après identification du prestataire par OSINT, le red teamer se présente comme l'un de ses techniciens. Condition préalable : l'accord écrit de ce prestataire, ou à défaut une société fictive. L'accord du client ne vaut pas pour le nom d'un tiers. Crédibilité renforcée par : un polo ou un gilet aux couleurs du prestataire (imprimé pour l'occasion), un faux bon d'intervention, le name-dropping du responsable IT interne et du responsable de compte chez le prestataire.

**L'inspecteur.** Inspecteur incendie, inspecteur sanitaire, auditeur qualité, contrôleur réglementaire — ces rôles confèrent une autorité qui réduit les questions. En test, se limiter à un auditeur privé : se faire passer pour un agent public (inspection du travail, pompiers, services d'hygiène, police) est un délit (art. 433-12 et 433-17 du Code pénal) qu'aucune lettre de mission ne couvre.

**L'employé d'un autre site.** Dans les organisations multi-sites, les employés ne connaissent pas personnellement les collègues des autres sites. « Je suis Thomas du bureau de Paris, je suis venu pour la réunion avec Jean-Marc Duval — je ne retrouve pas la salle de réunion 3B » est un prétexte simple et efficace.

**Le visiteur.** Un faux rendez-vous avec un responsable identifié par OSINT, annoncé la veille par un appel de « l'assistante » (complice) au standard. Si le rendez-vous est enregistré dans le système de gestion des visiteurs, le red teamer reçoit un badge visiteur légitime.

## 13.3 La manipulation des gardiens et réceptionnistes

Les gardiens et réceptionnistes sont la première ligne de défense physique — et souvent la plus vulnérable. Ils sont formés à l'accueil et à la courtoisie, rarement au contre-social engineering.

Les techniques de manipulation incluent : le **name-dropping** (« je viens voir Frédéric Morin, on a un rendez-vous à 14h »), la **création d'urgence** (« mon technicien est déjà à l'intérieur, il m'attend dans le local serveur — c'est urgent, on a une panne de production »), l'**appel de confirmation** (un complice appelle le standard pendant que le red teamer est à l'accueil et confirme sa venue : « oui, c'est le technicien qu'on attend, faites-le monter »), et la **sympathie** (« je suis vraiment désolé de vous embêter, j'ai un problème de badge, ça fait 20 minutes que je suis bloqué dehors — vous pouvez m'ouvrir le temps que l'IT me refasse un badge ? »).

## 13.4 L'exploitation des badges

La faisabilité du clonage dépend de la puce, mais aussi de deux points moins visibles : **les clés** (celles d'usine ou celles du site) et **les technologies encore acceptées par le lecteur**. Un badge récent ne protège rien si le lecteur accepte toujours l'ancien format.

![Deux cartes blanches et trois porte-clés bleus RFID](../../../../assets/humint-social-engineering-badges-rfid.webp)

*Des badges à 13,56 MHz. De l’extérieur, rien ne distingue une puce solide d’une puce cassée depuis des années. Image : Anonymous Agent, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:13.56MHz_RFID_tags.jpg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr).*

**RFID basse fréquence (125 kHz)** — HID ProxCard, EM4100 : facilement clonable avec un Proxmark3, un Flipper Zero ou même des lecteurs/graveurs basiques disponibles en ligne. La lecture peut se faire à distance de quelques centimètres (suffisant pour lire un badge dans la poche d'un employé qui passe près de vous) et la copie sur un badge vierge prend quelques secondes.

**RFID haute fréquence (13,56 MHz).** Sous cette même fréquence se trouvent des technologies de niveaux très différents. **MIFARE Classic** a un chiffrement cassé depuis 2008. En 2024, Quarkslab a en plus trouvé une porte dérobée dans des puces compatibles très répandues (FM11RF08S et la génération précédente), qui permet la copie en quelques minutes d'accès au badge.[^fudan] Ces badges sont à remplacer. **iCLASS d'origine** est également cassé.

**iCLASS SE et Seos** demandent plus de nuance. La carte Seos est solide, mais la clé standard commune à la plupart des clients a été extraite d'un équipement en 2024. Un site qui utilise cette clé n'est plus protégé contre le clonage ; un site qui a ses propres clés (« Elite » ou personnalisées) l'est.[^iclass]

**MIFARE DESFire EV2/EV3** est solide si le contrôle repose sur une application chiffrée et des clés propres au site. Si le lecteur ne lit que le numéro de série (UID), le badge se copie comme un modèle bas de gamme, quel que soit son prix.

**NFC mobile et badges virtuels** — Apple Wallet, Google Wallet : difficiles à cloner car les clés restent dans une zone protégée du smartphone. C'est l'une des raisons de la migration progressive vers les badges mobiles dans les entreprises à sécurité renforcée.

**La défense** suit un ordre d'effet. Avant d'acheter quoi que ce soit, il faut savoir ce que l'installation vérifie vraiment :

1. Demander à l'installateur ce que le lecteur vérifie : UID ou authentification chiffrée ? Clé du fabricant ou clé du site ?
2. Désactiver sur les lecteurs les technologies anciennes (125 kHz, MIFARE Classic) dès la fin de la migration.
3. Passer à DESFire EV2 ou EV3, Seos avec clés propres, ou badges mobiles.
4. Protéger les cartes de configuration des lecteurs, et mettre à jour leur micrologiciel.
5. Relier les lecteurs en OSDP avec canal sécurisé plutôt qu'en Wiegand, dont les données circulent en clair derrière le lecteur.
6. Ajouter un second facteur (code ou biométrie) pour les zones sensibles, et une alerte sur un même badge vu à deux endroits.

## 13.5 Le non-verbal et la crédibilité comportementale

En social engineering physique, le corps et le comportement comptent autant que le scénario. Une hésitation ou une attitude incohérente avec le rôle fragilise le meilleur prétexte. Pour le personnel d'accueil, la leçon est inverse : l'aisance d'un visiteur ne prouve rien, et sa nervosité non plus. Seule la vérification compte.

**La proxémie.** La gestion de la distance interpersonnelle est culturellement déterminée, mais en contexte professionnel français, une distance de 80 cm à 1,2 m est la norme pour une interaction professionnelle. Trop proche : inconfort et suspicion. Trop loin : désengagement et manque de crédibilité.

**La posture.** Dos droit, épaules ouvertes, démarche assurée, regard droit. Le red teamer qui se déplace comme s'il connaissait les lieux ne sera pas questionné. Celui qui hésite à un croisement, regarde les plaques de porte, ou consulte son téléphone avec l'air perdu sera immédiatement repéré par un gardien attentif.

**Le tempo.** La vitesse de déplacement doit être cohérente avec le prétexte. Un « technicien en intervention urgente » se déplace vite et avec détermination. Un « auditeur en visite » se déplace calmement et observe. Un « employé qui va au café » est décontracté.

**La gestion du regard.** Contact visuel bref et naturel avec les personnes croisées (ni évitement ni insistance). Un hochement de tête accompagné d'un « bonjour » suffit à créer un micro-rapport qui désarme la suspicion.

---

> **🔴 FIL ROUGE — Opération CONFIANCE — Épisode 4**
>
> **Intrusion physique — Site de Bordeaux.** Nathan se présente à l'entrée du site de production de Bordeaux le mardi à 10h30. Tenue : polo gris avec logo brodé de « NetServ Solutions » (le prestataire de maintenance informatique, dont la direction a donné son accord écrit — le polo a été imprimé la veille). Badge visiteur visuellement crédible (format Helios, photo de Nathan, nom « T. Beaumont — NetServ Solutions »). Clipboard avec un faux bon d'intervention mentionnant « vérification connectique baie serveur B2 — ref. ticket #NS-2026-0847 ».
>
> Le gardien, Jean-Pierre, vérifie la liste des interventions planifiées. Nathan n'y figure pas. « C'est bizarre, j'ai le ticket ici, c'est Jean-Marc Duval qui l'a ouvert vendredi. Il y a un switch qui pose problème dans la baie B2 depuis la semaine dernière. » Jean-Pierre hésite. Nathan sort son téléphone : « Attendez, je vais appeler mon responsable de compte. » Il appelle Thomas (son complice), qui répond : « Oui, c'est l'intervention NS-2026-0847 pour Helios Bordeaux, technicien Beaumont. C'est bien planifié chez nous, peut-être un oubli de validation côté client. » Jean-Pierre consulte son écran une dernière fois, puis : « Allez-y, vous connaissez le chemin vers le local serveur ? — Oui, bâtiment B, au fond à droite. Merci Jean-Pierre. »
>
> En 45 minutes, Nathan connecte dans la baie serveur l'implant réseau prévu au mandat (un Raspberry Pi étiqueté, dont le numéro de série est connu de la RSSI), prend des photos de trois salles de réunion (post-its sur les écrans avec mots de passe WiFi et codes de salle visioconférence), et photographie le tableau d'affichage du couloir RH (planning des absences, organigramme du site, numéros de téléphone internes). Aucune photo ne montre une personne.
>
> **Ce qui aurait arrêté l'intrusion** : Jean-Pierre a bien vu l'anomalie (absent de la liste). Il a ensuite accepté une confirmation fournie par le visiteur lui-même. Appeler Jean-Marc Duval, ou NetServ par le numéro du contrat, suffisait.

[^fudan]: Quarkslab, [MIFARE Classic: exposing the static encrypted nonce variant](https://blog.quarkslab.com/mifare-classic-static-encrypted-nonce-and-backdoors.html), août 2024.
[^iclass]: CISA, [avis ICSA-24-037-01 sur les encodeurs HID iCLASS SE](https://cisa.gov/news-events/ics-advisories/icsa-24-037-01) et [ICSA-24-037-02 sur les cartes de configuration](https://cisa.gov/news-events/ics-advisories/icsa-24-037-02), 2024 ; IPVM, [Seos Standard key](https://ipvm.com/reports/seos-standard-staggering).

---
