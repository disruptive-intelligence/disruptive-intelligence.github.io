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

## 12.1 Recharge et USB

- **Ports de recharge publics (*juice jacking*)** : un port modifié pourrait en théorie lire des données.
    - Risque **faible** : très peu de cas documentés, et les téléphones récents demandent l'autorisation avant tout échange de données.
    - Réflexe gratuit : son propre chargeur sur une prise murale, une batterie externe, ou un adaptateur qui ne laisse passer que le courant.
    - Si le téléphone demande « Faire confiance à cet ordinateur ? » : **non**.
- **Câbles trafiqués** (type O.MG Cable) : un implant dans un câble d'apparence normale. Ne pas utiliser un câble trouvé ou offert par un inconnu.
- **Clés USB trouvées** : ne jamais les brancher. Une clé piégée peut se faire passer pour un clavier et taper des commandes en quelques secondes (BadUSB).

![Port USB et prise électrique intégrés à un siège d'aéroport, un câble y est branché](../../../../assets/cybersecurite-du-quotidien-port-usb-aeroport.webp)

*Port USB public dans un aéroport. La prise électrique juste à côté, avec son propre chargeur, ne transporte que du courant. Photo : [cyanocorax](https://www.flickr.com/photos/20462444@N00/5720172450), [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0/deed.fr).*

## 12.2 QR codes : le *quishing*

- Un QR code n'est qu'un lien qu'on ne sait pas lire à l'œil nu. Le piège : un **autocollant collé par-dessus le vrai**.[^q12-qr]
- Lieux typiques : parkings, bornes de recharge, tables de restaurant, affiches, faux avis de contravention sur le pare-brise, faux avis de passage dans la boîte aux lettres.
- **Vérifier** :
    1. passer le doigt : y a-t-il un autocollant ?
    2. scanner et **lire l'adresse affichée** avant d'ouvrir ;
    3. comparer avec le contexte : le parking doit mener à la société de stationnement, pas à `parking-paiement-securise.com`.
- **Le plus sûr** : passer par l'application officielle ou l'automate, et ne jamais saisir sa carte sur une page ouverte depuis un QR code de rue.
- **Un QR code peut aussi servir à relier un appareil** à votre WhatsApp ou à votre Signal : ne jamais scanner un code reçu d'un tiers depuis le menu « Appareils liés » (cf. Ch.24).

![QR code imprimé sur un autocollant, collé sur une paroi noire dans la rue](../../../../assets/cybersecurite-du-quotidien-qr-code-autocollant.webp)

*Un simple autocollant suffit : rien ne dit qui l'a posé. Photo : [secretlondon123](https://www.flickr.com/photos/25834786@N03/6024102996), [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0/deed.fr), code flouté.*

## 12.3 Sans contact (NFC)

- **Lecture à distance de la carte** : possible en théorie, très limitée en pratique (quelques centimètres, montants plafonnés). Un étui bloquant est un confort, pas une nécessité.
- **Le vrai risque actuel : le relais NFC.**
    1. Un faux conseiller vous fait installer une application « de sécurité » de la banque.
    2. Il vous demande d'**approcher votre carte du téléphone** et de taper votre code.
    3. L'application transmet en direct les données à un complice, qui paie ou retire à un distributeur.[^q12-nfc]
- **La règle** : aucune banque ne demande de passer sa carte derrière son téléphone ni de saisir le code de la carte dans une application pour « l'annuler » ou « la vérifier ».
- **Au paiement** : toujours lire le montant sur le terminal avant d'approcher la carte.

> **🔵 Lina — Épisode 5 :** Lina scanne un QR code sur une borne de parking à Marseille pour payer le stationnement. Le QR code est un autocollant collé par-dessus le vrai. Elle est redirigée vers un faux site de paiement qui imite parfaitement le site de la société de stationnement. Elle entre ses coordonnées bancaires. Elle ne s'en rend compte que le lendemain quand elle voit un prélèvement de 89 € sur un site qu'elle ne connaît pas. L'opposition est faite, le remboursement est obtenu après 3 semaines — mais le stress et le temps perdu sont réels.

[^q12-qr]: Cybermalveillance.gouv.fr, [Le « quishing » : l'hameçonnage par QR code](https://www.cybermalveillance.gouv.fr/tous-nos-contenus/actualites/quishing-hameconnage-qr-code).
[^q12-nfc]: Malwarebytes, [Un logiciel malveillant Android utilise votre carte bancaire en temps réel](https://www.malwarebytes.com/fr/blog/mobile/2026/08/new-android-malware-lets-criminals-use-your-bank-card-in-real-time), août 2026.

---

<a id="chapitre-13"></a>
