---
title: Chapitre 10 — Construire sa continuité numérique personnelle
source: Cyber/11 Concepts/Au quotidien/Cybersécurité du quotidien.md
note: Cybersécurité du quotidien
up:
- - Cybersécurité du quotidien
  - ../index.md
- - 'Partie II — Fondations : appareils, comptes et continuité'
  - index.md
---

*Que se passe-t-il si votre téléphone disparaît demain matin ? Si vous ne pouvez pas répondre en 30 secondes, ce chapitre est pour vous.*

## 10.1 L'effet domino

- Plus de téléphone → plus de MFA → plus d'email → plus de réinitialisation → plus de banque, de cloud, de messageries.
- Chaque compte dépend d'un autre. La continuité consiste à **casser cette chaîne** pour que la perte d'un maillon ne fasse pas tout tomber.

## 10.2 L'ordre de reprise après une perte ou un vol

1. **Verrouiller** le téléphone à distance et le passer en mode Perdu (icloud.com/find, google.com/android/find ou android.com/lock).
2. **Bloquer la SIM** en appelant l'opérateur.
3. **Changer le mot de passe de l'email maître** depuis un autre appareil.
4. **Fermer les sessions** sur les comptes critiques.
5. **Prévenir la banque** si l'application bancaire ou le paiement mobile étaient installés.
6. **Changer les autres mots de passe sensibles.**
7. **Prévenir l'employeur** si le téléphone avait un usage professionnel.

*L'effacement à distance vient en dernier recours : après lui, la localisation peut ne plus fonctionner. Détails au Ch.42.*

- **À traiter d'abord** : email maître, banque, gestionnaire, cloud, messageries principales.
- **Peuvent attendre** : Netflix, Spotify, Vinted.

## 10.3 Le kit de survie numérique

À préparer maintenant :

- [ ] codes de récupération MFA imprimés, en lieu sûr ;
- [ ] mot de passe du gestionnaire mémorisé, avec une copie papier sous enveloppe fermée ;
- [ ] second appareil avec les applications critiques ;
- [ ] numéro de blocage de la SIM ;
- [ ] numéros d'opposition bancaire ;
- [ ] email de récupération chez un autre fournisseur ;
- [ ] numéro IMEI du téléphone.

> **🔵 Lina — Épisode 4 :** Lina perd son téléphone dans le métro à Lyon. Elle n'a pas configuré Find My iPhone. Elle n'a pas ses codes de récupération MFA. Son email principal a le MFA par SMS — et la SIM est dans le téléphone perdu. Résultat : 3 jours pour reprendre le contrôle de ses comptes, un stress considérable, et 2 abonnements frauduleux souscrits entre-temps avec son compte compromis. Le chapitre montre ce qu'elle aurait dû préparer — et ce qu'elle met en place après l'incident pour que ça ne se reproduise plus.

---

> ### 🟦 Réflexes — Fin de Partie II
>
> **À configurer une fois pour toutes** :
> - Code 6+ chiffres + biométrie sur le téléphone, protection contre le vol activée
> - Mises à jour automatiques sur tous les appareils
> - Localisation à distance activée (*Localiser*, sur iPhone comme sur Android)
> - Chiffrement du disque de l'ordinateur, clé de récupération rangée à part
> - Gestionnaire de mots de passe avec mot de passe maître unique et mémorisé
> - Passkey ou application de codes sur les 5 comptes critiques (le SMS en dernier choix)
> - Email de récupération secondaire chez un autre fournisseur
> - Espace client de l'opérateur protégé (mot de passe unique, double authentification)
> - Code PIN sur la carte SIM
>
> **À éviter absolument** :
> - Le même mot de passe sur deux comptes
> - Codes de récupération stockés uniquement dans le téléphone
> - Cracks et logiciels piratés
> - Macros Office « activées » sans raison
> - Coller une commande dans « Exécuter » ou un terminal parce qu'un site le demande
>
> **À vérifier tous les 6 mois** :
> - Sessions actives et appareils liés sur les comptes critiques et les messageries
> - Permissions des applications mobiles
> - Extensions de navigateur (supprimer celles inutilisées)
> - Have I Been Pwned (votre email apparaît-il dans une nouvelle fuite ?)
>
> **Si quelque chose arrive** :
> - Perte soudaine de réseau → appeler l'opérateur depuis un autre téléphone (SIM swap ?)
> - Notification MFA non sollicitée → refuser, changer le mot de passe immédiatement
> - Compte compromis : voir Ch.41

---
