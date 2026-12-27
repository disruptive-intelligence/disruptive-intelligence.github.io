---
title: 'Chapitre 5 — Sécuriser son téléphone : le maillon central'
source: Cyber/11 Concepts/Au quotidien/Cybersécurité du quotidien.md
note: Cybersécurité du quotidien
up:
- - Cybersécurité du quotidien
  - ../index.md
- - 'Partie II — Fondations : appareils, comptes et continuité'
  - index.md
---

Le téléphone réunit l'email, la banque, le MFA, les messageries, les photos et la localisation. C'est le premier appareil à sécuriser.

## 5.1 Verrouiller, chiffrer, mettre à jour

- **Code** : 6 chiffres minimum, jamais trivial. Encore mieux : un code alphanumérique.
- **Biométrie** : en complément. Elle évite de taper le code en public.
- **Chiffrement** : activé par défaut sur iOS et sur les Android récents, mais il dépend du code. Pas de code, pas de protection réelle.
- **Mises à jour** : automatiques. Un téléphone qui ne reçoit plus de correctifs de sécurité est à remplacer.
- **Écran verrouillé** : masquer l'aperçu des notifications pour les messageries, les SMS et la banque. Un code MFA affiché en clair se lit sans déverrouiller.

## 5.2 Se préparer au vol

Le scénario à craindre n'est plus seulement la perte : le voleur **observe le code**, arrache le téléphone, puis change les mots de passe.

- **iPhone — Protection en cas de vol de l'appareil** : loin des lieux familiers, les actions sensibles exigent Face ID ou Touch ID **sans repli sur le code**, et changer le mot de passe du compte Apple impose un **délai d'une heure**. Elle peut déjà être active : à vérifier dans Réglages > Face ID et code.[^q5-sdp]
- **Android (10 et plus) — Protection contre le vol** : verrouillage automatique si le téléphone est arraché, verrouillage hors connexion, et **verrouillage à distance avec le seul numéro** sur android.com/lock.[^q5-theft]
- **Android (15 et plus) — Contrôle d'identité** : biométrie exigée pour les réglages sensibles hors des lieux de confiance.
- **Localisation et effacement à distance** : *Localiser* sur iPhone, *Localiser* (Find Hub, ex-« Find My Device ») sur Android.[^q5-hub] À activer avant d'en avoir besoin.

## 5.3 Applications et permissions

- **N'accorder que le nécessaire** : une lampe torche n'a besoin ni des contacts, ni du micro.
- **Préférer** « Lorsque l'app est active » à « Toujours » pour la localisation, et une sélection de photos à l'accès complet.
- **Réviser régulièrement** : Réglages > Confidentialité et sécurité (iOS), Paramètres > Sécurité et confidentialité > Gestionnaire d'autorisations (Android).
- **Magasins officiels uniquement** (App Store, Google Play).
    - Ne jamais installer une application envoyée par SMS ou dictée au téléphone.
    - Des applications malveillantes passent parfois sur les magasins officiels, mais elles y sont plus rares et retirées plus vite.
- **Se méfier de l'autorisation « Accessibilité »** sur Android : elle permet de lire l'écran et de cliquer à votre place. C'est la préférée des chevaux de Troie bancaires.
- **Ni root ni jailbreak** sur un appareil du quotidien : on perd le cloisonnement entre applications et une partie des mises à jour.

## 5.4 Ce que votre téléphone sait de vous

- **Historique de localisation** :
    - iPhone : « Lieux importants », chiffré et désactivable.
    - Google : *Vos trajets* est désormais enregistré **sur l'appareil** et non plus dans le compte ; on peut l'effacer ou le couper.[^q5-tl]
- **Permissions abusives** : un jeu gratuit qui demande contacts et micro « pour améliorer l'expérience » collecte des données qu'il pourra revendre.
- **Pistage publicitaire** : un identifiant unique relie votre activité entre applications.
    - iOS : Réglages > Confidentialité et sécurité > Suivi > refuser les demandes.
    - Android : Paramètres > Google > Annonces > supprimer l'identifiant publicitaire.
- **Presse-papiers** : un mot de passe copié peut être lu par une autre application. iOS demande une autorisation depuis iOS 16. Le remplissage automatique du gestionnaire évite le problème.

[^q5-sdp]: Apple, [À propos de la protection en cas de vol de l'appareil](https://support.apple.com/fr-fr/120340).
[^q5-theft]: Google, [Protéger ses données personnelles contre le vol](https://support.google.com/android/answer/15146908?hl=fr).
[^q5-hub]: Google, [Localiser, sécuriser ou effacer un appareil perdu](https://support.google.com/android/answer/6160491?hl=fr).
[^q5-tl]: Google, [Gérer vos trajets Google Maps](https://support.google.com/accounts/answer/3118687?hl=fr).

---

<a id="chapitre-6"></a>
