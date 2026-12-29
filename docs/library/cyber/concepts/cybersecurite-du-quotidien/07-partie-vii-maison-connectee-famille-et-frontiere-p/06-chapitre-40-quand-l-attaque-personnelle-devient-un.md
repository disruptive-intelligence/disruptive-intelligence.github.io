---
title: Chapitre 40 — Quand l'attaque personnelle devient un problème d'entreprise
source: Cyber/11 Concepts/Au quotidien/Cybersécurité du quotidien.md
note: Cybersécurité du quotidien
up:
- - Cybersécurité du quotidien
  - ../index.md
- - Partie VII — Maison connectée, famille et frontière pro/perso
  - index.md
---

Les entreprises investissent dans leurs défenses, et les attaquants le savent. Il est souvent plus simple de passer par un salarié, chez lui, un dimanche soir. Ce n'est pas lui la cible finale, mais c'est par lui que l'on entre.

## 40.1 Quatre chemins de la vie privée vers l'entreprise

Le **mot de passe réutilisé** est le chemin le plus court. La fuite d'un site de loisirs ouvre le VPN ou la messagerie de l'entreprise, s'il n'y a pas de MFA. L'attaquant ne pirate rien : il se connecte.

L'**ordinateur familial infecté** est plus discret. Un voleur de mots de passe, arrivé avec un jeu téléchargé, récupère les identifiants et les sessions professionnelles enregistrés dans le navigateur. Ils sont ensuite revendus, parfois des semaines avant l'attaque elle-même.

Le **profil usurpé** exploite la confiance entre collègues. Un faux compte LinkedIn à votre nom contacte l'équipe ou les clients : « bonjour, je suis X, nouveau chez Y, est-ce que tu peux m'envoyer le fichier Z ? ».

L'**hameçonnage sur mesure**, enfin, se nourrit de ce que vous publiez. « Bonjour, j'ai vu que vous étiez au salon X la semaine dernière… » : le détail est exact, et le message paraît donc légitime.

## 40.2 La fraude au président, version IA

L'attaquant clone la voix ou l'image d'un dirigeant à partir de ses interventions publiques (interviews, podcasts, conférences sur YouTube) et appelle un comptable pour autoriser un virement « urgent et confidentiel ». Dans l'affaire **Arup**, en 2024, environ 25 millions de dollars ont été virés après une visioconférence entièrement truquée (cf. Ch.20).

La défense ne consiste pas à reconnaître la fausse voix, mais à rendre la demande inefficace, même si elle paraît vraie :

- aucun virement sur un seul canal : rappel sur un numéro **déjà connu** ;
- double validation au-delà d'un seuil, **sans exception** pour l'urgence ou la hiérarchie ;
- même règle pour un **changement de RIB** de fournisseur ou de salarié ;
- formation des personnes qui paient, avec la garantie qu'on ne leur reprochera jamais d'avoir vérifié.

Le dernier point décide souvent de l'issue. Un comptable qui craint de déplaire à son directeur ne le rappellera pas, quelle que soit la procédure affichée au mur.

## 40.3 Les bons réflexes du salarié

Des mots de passe différents et le MFA partout règlent déjà les deux premiers chemins. Le reste est une affaire de vitesse.

**Signaler vite** à l'employeur tout incident personnel qui peut toucher le travail : compte piraté, téléphone volé, hameçonnage réussi. Une heure gagnée peut éviter la propagation, alors qu'un signalement tardif laisse à l'attaquant le temps de s'installer. Pour cela, il faut connaître **avant** l'adresse ou le numéro à utiliser ; on ne les cherche pas sereinement le jour où l'on en a besoin.

Et **ne pas avoir honte** de signaler un hameçonnage dans lequel on est tombé. La honte fait taire, et le silence est l'allié de l'attaquant.

---

> ### 🟦 Réflexes — Fin de Partie VII
>
> **À configurer** :
> - Box Internet : WPA2/WPA3, WPS désactivé, mot de passe d'administration changé
> - Réseau invité pour les objets connectés (caméras, TV, assistants) ; NAS et imprimante sur le réseau principal
> - Caméras et babyphones : mot de passe unique, MFA, mises à jour
> - Contrôle parental et validation des achats sur les appareils d'enfants
> - Mots de passe pro et perso strictement séparés
>
> **À éviter** :
> - Documents pro dans Google Drive / WhatsApp perso
> - Documents d'identité stockés en clair dans le cloud familial
> - Partage familial actif avec un proche dont la confiance est rompue
> - Session personnelle synchronisée sur le navigateur professionnel
>
> **À vérifier** :
> - Partages de localisation actifs (Localiser, Google Maps, Snapchat)
> - Sessions actives et appareils liés
> - Balises inconnues signalées par le téléphone
> - Profils ou applications d'administration sur le téléphone
> - Liste des appareils connectés à la box
>
> **Si quelque chose arrive** :
> - Soupçon de surveillance par un proche → ne pas agir seule, 3919 / France Victimes ; danger : 17, 112, 114 par SMS
> - Sextorsion d'un adolescent → 3018, conserver les preuves, pas de paiement, plainte
> - Compte perso compromis avec mot de passe réutilisé au travail → signaler à l'employeur immédiatement
> - Alerte de balise inconnue répétée → ne pas ignorer, vérifier sac et véhicule

---
