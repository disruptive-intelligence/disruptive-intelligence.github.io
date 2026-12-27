---
title: 'Chapitre 15 — Email, SMS et messageries : reconnaître les pièges'
source: Cyber/11 Concepts/Au quotidien/Cybersécurité du quotidien.md
note: Cybersécurité du quotidien
up:
- - Cybersécurité du quotidien
  - ../index.md
- - Partie IV — Communications, arnaques et ingénierie sociale
  - index.md
---

## 15.1 Les canaux

- **Email (*phishing*)** : faux message de la banque, des impôts, de La Poste, de Netflix, de PayPal, d'Amazon.
- **SMS (*smishing*)** : faux colis, fausse carte Vitale, faux CPF, fausse contravention, faux péage.
- **Messageries** : « ton compte va être supprimé, vérifie-toi ici », ou « maman, j'ai changé de numéro ».
- **Téléphone (*vishing*)** : cf. Ch.16.
- **QR code (*quishing*)** : cf. Ch.12.
- **Faux CAPTCHA** : cf. Ch.6.3.

![Mémo officiel sur l'hameçonnage : but, méthode et réactions conseillées](../../../../assets/cybersecurite-du-quotidien-memo-hameconnage.webp)

*Mémo « L'hameçonnage », à imprimer ou à transmettre. Source : [Cybermalveillance.gouv.fr](https://www.cybermalveillance.gouv.fr/tous-nos-contenus/kit-de-sensibilisation), [Licence ouverte 2.0](https://www.etalab.gouv.fr/licence-ouverte-open-licence/).*

## 15.2 Les signaux d'alerte

- **Urgence** ou menace : « action requise immédiatement ».
- **Adresse d'expéditeur** : regarder l'adresse complète, pas le nom affiché.
- **Lien** qui ne mène pas au domaine officiel.
    - Ordinateur : survoler sans cliquer. Mobile : appui long.
    - Lire le domaine de droite à gauche depuis la première barre oblique (cf. Ch.8.3).
- **Demande de code, de mot de passe ou de carte** : aucun service légitime ne le fait par message.
- **Pièce jointe inattendue** : PDF, ZIP, HTML, fichier Office.
- **Petite somme à payer** (1,99 € pour un colis) : le but n'est pas la somme, mais votre numéro de carte, puis l'appel du faux conseiller quelques jours plus tard.

## 15.3 Ce qui n'est plus une preuve

- **L'orthographe** : l'IA écrit et traduit proprement.
- **Des informations exactes sur vous** : elles viennent souvent d'une fuite de données.
- **Le fil de conversation** : un faux SMS peut s'afficher **dans la même conversation** que les vrais SMS de votre banque, car le nom d'expéditeur se falsifie.
- **Le numéro affiché** : il se falsifie aussi (cf. Ch.16).
- **HTTPS** : les faux sites l'ont également.

## 15.4 Les bons réflexes

1. Ne pas cliquer. Aller sur le site par un favori, l'application ou l'adresse tapée.
2. Ne pas appeler le numéro indiqué. Utiliser celui du site officiel ou du dos de la carte.
3. Ne pas répondre, même « STOP » à un message frauduleux : cela confirme que le numéro est actif.
4. **Signaler** :
    - email : signal-spam.fr ;
    - SMS et appels : transférer au **33700** ou passer par 33700.fr ;[^q15-33700]
    - site d'hameçonnage : phishing-initiative.fr.
5. Supprimer.

## 15.5 J'ai cliqué : est-ce grave ?

| Situation | Que faire |
|---|---|
| Cliqué, rien saisi, rien installé | Fermer la page, mettre à jour l'appareil, rester attentif |
| Saisi un mot de passe | Le changer partout où il sert, fermer les sessions, activer le MFA (Ch.41) |
| Saisi une carte bancaire | Opposition immédiate, puis surveiller le compte |
| Donné un code reçu | Appeler la banque ou le service **tout de suite** |
| Installé une application | Couper le réseau, la supprimer, changer les mots de passe depuis un autre appareil (Ch.42) |
| Collé une commande | Traiter l'ordinateur comme compromis (Ch.6.3) |

**Limite** : les copies sont parfois parfaites et aucun réflexe ne protège à 100 %. D'où l'intérêt des passkeys, du MFA et des alertes bancaires, qui rattrapent l'erreur.

[^q15-33700]: [33700](https://www.33700.fr/), plateforme de signalement des SMS et appels indésirables.

---

<a id="chapitre-16"></a>
