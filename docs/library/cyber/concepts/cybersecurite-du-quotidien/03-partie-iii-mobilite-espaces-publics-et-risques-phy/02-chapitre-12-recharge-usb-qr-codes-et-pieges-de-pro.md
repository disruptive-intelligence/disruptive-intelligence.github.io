---
title: Chapitre 12 — Recharge, USB, QR codes et pièges de proximité
source: Cyber/11 Concepts/Au quotidien/Cybersécurité du quotidien.md
note: Cybersécurité du quotidien
up:
- - Cybersécurité du quotidien
  - ../index.md
- - Partie III — Mobilité, espaces publics et risques physiques
  - index.md
---

Ce chapitre réunit des pièges très différents, qui ont un point commun : il faut être **physiquement** à côté de vous, ou avoir laissé quelque chose sur votre passage. Certains sont célèbres et presque inoffensifs, d'autres sont peu connus et vident réellement des comptes.

## 12.1 Recharge et USB

Les **ports de recharge publics** (aéroport, gare, hôtel) ont fait naître le terme de *juice jacking* : un port USB modifié pourrait en théorie lire des données ou installer un logiciel malveillant quand on y branche son téléphone. Le risque est **faible** en pratique. Très peu de cas sont documentés, et les téléphones récents demandent l'autorisation avant tout échange de données. Si l'écran affiche « Faire confiance à cet ordinateur ? », la réponse est donc **non**.

Le réflexe est de toute façon simple et gratuit : utiliser son propre chargeur sur une prise murale, une batterie externe, ou un adaptateur qui ne transmet que l'alimentation, pas les données.

![Port USB et prise électrique intégrés à un siège d'aéroport, un câble y est branché](../../../../assets/cybersecurite-du-quotidien-port-usb-aeroport.webp)

*Port USB public dans un aéroport. La prise électrique juste à côté, avec son propre chargeur, ne transporte que du courant. Photo : [cyanocorax](https://www.flickr.com/photos/20462444@N00/5720172450), [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0/deed.fr).*

Les **câbles trafiqués**, comme l'O.MG Cable, cachent un minuscule ordinateur dans un câble d'apparence normale. Ils existent réellement et se vendent, mais visent surtout des cibles choisies. La précaution est évidente : ne pas utiliser un câble trouvé, offert par un inconnu ou abandonné dans un lieu public.

Pour les **clés USB trouvées**, la règle est plus stricte : ne JAMAIS les brancher. Une clé piégée (BadUSB) se fait passer pour un clavier et tape des commandes malveillantes en quelques secondes, sans que l'on ait ouvert le moindre fichier. La curiosité, « à qui est-elle ? », est exactement ce sur quoi compte celui qui l'a laissée là.

## 12.2 QR codes : le *quishing*

Un QR code n'est qu'un lien qu'on ne sait pas lire à l'œil nu. Le piège, appelé *quishing*, consiste le plus souvent à coller un **autocollant par-dessus le vrai**.[^q12-qr] Visuellement, rien ne le distingue. On le rencontre sur les parkings, les bornes de recharge de véhicules, les tables de restaurant et les affiches, mais aussi sur de faux avis de contravention glissés sous l'essuie-glace ou de faux avis de passage dans la boîte aux lettres.

![QR code imprimé sur un autocollant, collé sur une paroi noire dans la rue](../../../../assets/cybersecurite-du-quotidien-qr-code-autocollant.webp)

*Un simple autocollant suffit : rien ne dit qui l'a posé. Photo : [secretlondon123](https://www.flickr.com/photos/25834786@N03/6024102996), [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0/deed.fr), code flouté.*

La vérification prend quelques secondes :

1. passer le doigt : y a-t-il un autocollant ?
2. scanner et **lire l'adresse affichée** avant d'ouvrir ;
3. comparer avec le contexte : le QR code du parking doit mener au site de la société de stationnement, pas vers `parking-paiement-securise.com`.

Le plus sûr reste de passer par l'application officielle ou par l'automate, et de ne jamais saisir sa carte sur une page ouverte depuis un QR code de rue.

Un QR code peut enfin servir à tout autre chose : **relier un appareil** à votre WhatsApp ou à votre Signal. Quelqu'un vous envoie un code « pour rejoindre un groupe », vous le scannez, et il lit désormais vos conversations. Ne jamais scanner un code reçu d'un tiers depuis le menu « Appareils liés » (cf. Ch.24).

## 12.3 Sans contact (NFC)

La **lecture à distance** d'une carte bancaire dans la poche d'un passant existe en théorie, mais elle est très limitée en pratique : la distance est de quelques centimètres, les montants sont plafonnés, et il faut un terminal de paiement enregistré, donc traçable. Un étui bloquant est un confort, pas une nécessité.

Le vrai risque actuel est le **relais NFC**, et il commence par un coup de téléphone :

1. Un faux conseiller vous fait installer une application « de sécurité » de la banque.
2. Il vous demande d'**approcher votre carte du téléphone** et de taper votre code.
3. L'application transmet en direct les données à un complice, qui paie ou retire à un distributeur.[^q12-nfc]

Votre carte n'a jamais quitté votre main, et quelqu'un retire de l'argent avec, à l'autre bout de la ville. La règle est simple : aucune banque ne demande de passer sa carte derrière son téléphone, ni de saisir le code de la carte dans une application pour « l'annuler » ou « la vérifier ».

Au quotidien, l'erreur la plus fréquente est beaucoup plus banale. C'est un montant mal saisi sur le terminal : toujours le lire avant d'approcher la carte.

> **🔵 Lina — Épisode 5 :** Lina scanne un QR code sur une borne de parking à Marseille pour payer le stationnement. Le QR code est un autocollant collé par-dessus le vrai. Elle est redirigée vers un faux site de paiement qui imite parfaitement le site de la société de stationnement. Elle entre ses coordonnées bancaires. Elle ne s'en rend compte que le lendemain quand elle voit un prélèvement de 89 € sur un site qu'elle ne connaît pas. L'opposition est faite, le remboursement est obtenu après 3 semaines — mais le stress et le temps perdu sont réels.

[^q12-qr]: Cybermalveillance.gouv.fr, [Le « quishing » : l'hameçonnage par QR code](https://www.cybermalveillance.gouv.fr/tous-nos-contenus/actualites/quishing-hameconnage-qr-code).
[^q12-nfc]: Malwarebytes, [Un logiciel malveillant Android utilise votre carte bancaire en temps réel](https://www.malwarebytes.com/fr/blog/mobile/2026/08/new-android-malware-lets-criminals-use-your-bank-card-in-real-time), août 2026.

---

<a id="chapitre-13"></a>
