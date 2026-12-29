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

Tout ce qui se connecte à la maison passe par la box, et presque personne ne l'a jamais configurée. Une demi-heure suffit pourtant à régler l'essentiel.

Le **mot de passe Wi-Fi** d'abord. Celui de l'étiquette est souvent long, mais il a été vu par tous ceux qui ont approché la box : technicien, voisin, visiteur, ancien locataire. Le changer en particulier après une colocation, une séparation, des travaux ou une location de courte durée.

Le **chiffrement** ensuite : WPA3 si disponible, ou le mode mixte WPA2/WPA3 quand des appareils anciens doivent se connecter. Ne JAMAIS utiliser WEP ni un réseau ouvert. Désactiver aussi le **WPS**, ce raccourci qui permet de se connecter en appuyant sur un bouton ou avec un code à huit chiffres, et qui est fragile.

L'**interface d'administration** de la box (une adresse locale, ou le site de l'opérateur) a son propre mot de passe, distinct du Wi-Fi. Beaucoup de gens ne l'ont jamais changé. Or, depuis cette interface, on peut modifier le DNS (rediriger tout le trafic du foyer vers des serveurs malveillants), ouvrir des ports vers Internet, et voir les appareils connectés. Ce mot de passe se change dès l'installation.

Les **mises à jour** sont automatiques sur les box d'opérateur ; un redémarrage de temps en temps les aide à s'installer. Un routeur acheté soi-même doit en revanche être suivi à la main, et remplacé quand le fabricant ne le maintient plus.

Reste la **liste des appareils connectés**, à lire deux fois par an. Si un inconnu y figure, changer le mot de passe Wi-Fi le déconnecte aussitôt. C'est aussi l'occasion de découvrir combien d'objets de la maison parlent à Internet.

## 36.2 Caméras, babyphones, sonnettes connectées

On imagine un pirate très habile derrière chaque caméra détournée. La plupart du temps, il a simplement essayé un **mot de passe réutilisé**, trouvé dans une fuite. Un mot de passe unique et le MFA sur le compte de la caméra écartent donc l'essentiel du risque.

Les appareils laissés avec leur mot de passe d'usine posent un problème plus ancien. Des moteurs comme Shodan recensent les équipements exposés sur Internet, et des babyphones ou des caméras domestiques y restent visibles de n'importe qui. Avant l'achat, vérifier aussi la durée de support : une caméra sans mises à jour devient un risque accroché au mur.

Le **placement** compte autant que les réglages. Pas de caméra dans une chambre ni dans une salle de bain, et un cache ou une prise coupée quand on est présent. Ainsi, même si le compte est un jour piraté, il n'y a rien d'intime à voir.

Les **sonnettes connectées** (Ring, Nest, etc.) filment surtout **sur détection de mouvement**, et stockent dans le cloud. Vérifier qui a accès aux images (le compte principal et les utilisateurs invités), la durée de conservation, et activer le **chiffrement de bout en bout** quand le modèle le propose : il n'est pas actif par défaut.

La loi s'applique aussi au pas de la porte. En France, une caméra privée ne doit filmer ni la rue, ni le terrain du voisin.

![Sonnette connectée Ring posée debout, avec sa caméra et son bouton](../../../../assets/cybersecurite-du-quotidien-sonnette-connectee.webp)

*Une sonnette connectée est aussi une caméra, reliée à un compte en ligne. Photo : [CrabcakesCreator](https://commons.wikimedia.org/w/index.php?curid=115611410), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr), pivotée.*

## 36.3 Assistants vocaux

Alexa, Google et Siri écoutent en permanence pour détecter le mot d'éveil. Seul ce qui suit est traité, et pour Alexa, ce traitement se fait **dans le cloud** : l'option qui gardait les enregistrements sur l'appareil a été supprimée en mars 2025.[^q36-alexa] Il arrive aussi que l'appareil croie entendre son nom, et enregistre une conversation qui ne lui était pas destinée.

On peut demander à ne pas conserver les enregistrements, et supprimer l'historique (application Alexa > Confidentialité ; myactivity.google.com pour Google). Pour une conversation sensible, le plus sûr reste de **couper le micro** avec le bouton physique. Mieux vaut éviter d'installer l'appareil dans la chambre ou le bureau.

Deux précautions concernent l'usage : protéger les achats par un code vocal, et ne pas relier une serrure sans code. Une voix qui passe par la fenêtre ouverte suffirait à donner l'ordre.

![Enceinte connectée Amazon Echo Dot avec son anneau lumineux](../../../../assets/cybersecurite-du-quotidien-enceinte-connectee.webp)

*L'anneau lumineux d'un Echo Dot indique son état ; le bouton « micro coupé » est sur le dessus. Photo : [goatandtable](https://www.flickr.com/photos/131292477@N08/25219116374), domaine public.*

## 36.4 NAS, imprimantes, et stockage familial

Le **NAS** (Network Attached Storage — Synology, QNAP, etc.) est un mini-serveur de stockage à la maison, souvent utilisé pour centraliser les photos et documents familiaux. Son interface ne doit pas être exposée sur Internet : on y accède depuis le réseau local, ou par un VPN. Désactiver le compte `admin` par défaut, activer le MFA et les mises à jour automatiques. Des rançongiciels visent ces appareils : Qlocker a chiffré de nombreux NAS QNAP en 2021, et avec eux des années de photos de famille.

Une confusion fréquente coûte cher : **un NAS n'est pas une sauvegarde à lui seul**, même avec deux disques. Le second disque protège d'une panne du premier, pas d'un rançongiciel, d'un vol ou d'un dégât des eaux. Prévoir une copie débranchée, ou située ailleurs.

![Petit serveur de stockage Synology blanc à deux disques](../../../../assets/cybersecurite-du-quotidien-nas-synology.webp)

*Un NAS familial à deux disques : pratique, mais ce n'est pas une sauvegarde à lui seul. Photo : [DYVER](https://commons.wikimedia.org/wiki/File:Synology_Disk_Station_DS223J_-_NAS-Server.jpg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr).*

L'**imprimante connectée** : elle a souvent une interface d'administration, dont le mot de passe d'usine est à changer, et qui n'a rien à faire sur Internet. La mémoire interne de certaines imprimantes conserve des copies des documents imprimés, scannés, ou faxés — point d'attention en cas de revente de l'imprimante (cf. Ch.43).

Les **clés USB familiales** qui circulent (celle du grand-père, qui sert à transférer les photos et passe par l'ordinateur de chacun) transportent aussi les infections. Si un appareil de la famille est touché, la clé qui passe partout la propage. Réflexe : ne pas brancher de clé USB inconnue, et idéalement n'avoir qu'une clé dédiée par usage (sauvegarde, transfert, etc.).

## 36.5 La segmentation simple

On ne peut pas rendre chaque ampoule parfaitement sûre. On peut en revanche décider de ce qu'elle atteint si elle est compromise. La plupart des box récentes permettent de créer un **Wi-Fi invité** : les objets connectés (caméras, télévision, ampoules, prises, aspirateur, assistant vocal) y vont, tandis que les ordinateurs et les téléphones restent sur le réseau principal. Un objet compromis n'atteint alors pas le reste. C'est le geste qui réduit le plus le risque domestique pour un coût d'effort minime.

Deux appareils font exception. Le **NAS** et l'**imprimante** restent sur le réseau principal, sinon vos ordinateurs ne pourraient plus les joindre. Certains objets doivent par ailleurs se trouver sur le même réseau que le téléphone pour être pilotés, par exemple pour diffuser une vidéo vers la télévision. Il faut essayer, puis arbitrer.

[^q36-alexa]: TechCrunch, [Amazon's Echo will send all voice recordings to the cloud](https://techcrunch.com/2025/03/15/amazons-echo-will-send-all-voice-recordings-to-the-cloud-starting-march-28), mars 2025.

---

<a id="chapitre-37"></a>
