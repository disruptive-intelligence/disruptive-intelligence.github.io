---
title: Chapitre 36 — Maison connectée et objets du quotidien
source: Cyber/11 Concepts/Au quotidien/Cybersécurité du quotidien.md
note: Cybersécurité du quotidien
up:
- - Cybersécurité du quotidien
  - ../index.md
- - Partie VII — Maison connectée, famille et frontière pro/perso
  - index.md
---

## 36.1 La box Internet : la porte d'entrée du foyer

- **Mot de passe Wi-Fi** : celui de l'étiquette est souvent long, mais il a été vu par tous ceux qui ont approché la box. Le changer après une colocation, une séparation, des travaux ou une location courte durée.
- **Chiffrement** : WPA3 si disponible, ou mode mixte WPA2/WPA3. Jamais WEP, jamais de réseau ouvert.
- **WPS** : le désactiver, c'est un raccourci de connexion fragile.
- **Interface d'administration** (adresse locale de la box ou site de l'opérateur) : son mot de passe est **distinct** du Wi-Fi.
    - Qui y entre peut changer le DNS, et donc rediriger tout le foyer, ouvrir des ports, voir les appareils.
- **Mises à jour** : automatiques sur les box d'opérateur ; redémarrer de temps en temps. Un routeur acheté soi-même doit être suivi à la main, et remplacé quand il n'est plus maintenu.
- **Liste des appareils connectés** : la lire deux fois par an. Un inconnu ? Changer le mot de passe Wi-Fi.

## 36.2 Caméras, babyphones, sonnettes connectées

- **Mot de passe unique et MFA** sur le compte : c'est par des mots de passe réutilisés que la plupart des caméras domestiques sont « piratées ».
- **Jamais le mot de passe d'usine**. Des moteurs comme Shodan recensent les appareils exposés.
- **Mises à jour** activées. Avant l'achat, vérifier la durée de support.
- **Placement** : pas dans une chambre ni une salle de bain. Un cache ou une prise coupée quand on est là.
- **Sonnettes** (Ring, Nest…) : elles filment surtout **sur détection de mouvement**, et stockent dans le cloud.
    - Vérifier qui a accès, la durée de conservation, et activer le **chiffrement de bout en bout** quand le modèle le propose : il n'est pas actif par défaut.
    - En France, une caméra privée ne doit pas filmer la rue ni le terrain du voisin.

![Sonnette connectée Ring posée debout, avec sa caméra et son bouton](../../../../assets/cybersecurite-du-quotidien-sonnette-connectee.webp)

*Une sonnette connectée est aussi une caméra, reliée à un compte en ligne. Photo : [CrabcakesCreator](https://commons.wikimedia.org/w/index.php?curid=115611410), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr), pivotée.*

## 36.3 Assistants vocaux

- Alexa, Google et Siri écoutent en permanence le mot d'éveil. Ce qui suit est traité, pour Alexa, **dans le cloud** : l'option qui gardait les enregistrements sur l'appareil a été supprimée en mars 2025.[^q36-alexa]
- **Régler** : ne pas conserver les enregistrements, supprimer l'historique (application Alexa > Confidentialité ; myactivity.google.com).
- **Couper le micro** avec le bouton physique pour une conversation sensible, et éviter la chambre et le bureau.
- **Protéger les achats** par un code vocal, et ne pas relier une serrure sans code.

![Enceinte connectée Amazon Echo Dot avec son anneau lumineux](../../../../assets/cybersecurite-du-quotidien-enceinte-connectee.webp)

*L'anneau lumineux d'un Echo Dot indique son état ; le bouton « micro coupé » est sur le dessus. Photo : [goatandtable](https://www.flickr.com/photos/131292477@N08/25219116374), domaine public.*

## 36.4 NAS, imprimantes, et stockage familial

**NAS** (Synology, QNAP…) : un petit serveur qui réunit souvent toutes les photos de la famille.

- Ne pas exposer son interface sur Internet : accès local, ou VPN.
- Désactiver le compte `admin` par défaut, MFA, mises à jour automatiques.
- Des rançongiciels les visent : Qlocker a chiffré de nombreux NAS QNAP en 2021.
- **Un NAS n'est pas une sauvegarde à lui seul**, même avec deux disques : prévoir une copie débranchée ou ailleurs.

![Petit serveur de stockage Synology blanc à deux disques](../../../../assets/cybersecurite-du-quotidien-nas-synology.webp)

*Un NAS familial à deux disques : pratique, mais ce n'est pas une sauvegarde à lui seul. Photo : [DYVER](https://commons.wikimedia.org/wiki/File:Synology_Disk_Station_DS223J_-_NAS-Server.jpg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr).*

**Imprimante** :

- mot de passe d'administration changé, mises à jour, pas d'exposition sur Internet ;
- certaines gardent en mémoire les documents imprimés ou scannés : à effacer avant de la revendre (cf. Ch.43).

**Clés USB familiales** : celle qui passe d'un ordinateur à l'autre transporte aussi les infections. Une clé par usage, et pas de clé inconnue.

## 36.5 La segmentation simple

- **Le principe** : mettre les objets connectés sur le **Wi-Fi invité**, et garder ordinateurs et téléphones sur le réseau principal. Un objet compromis n'atteint pas le reste.
- **À mettre sur l'invité** : caméras, télévision, ampoules, prises, aspirateur, assistant vocal.
- **À garder sur le réseau principal** : le **NAS** et l'**imprimante**. Sur le réseau invité, vos ordinateurs ne pourraient plus les joindre.
- **Limites** : certains objets doivent être sur le même réseau que le téléphone pour être pilotés (diffusion vers la télévision, par exemple). Tester, puis arbitrer.

[^q36-alexa]: TechCrunch, [Amazon's Echo will send all voice recordings to the cloud](https://techcrunch.com/2025/03/15/amazons-echo-will-send-all-voice-recordings-to-the-cloud-starting-march-28), mars 2025.

---

<a id="chapitre-37"></a>
