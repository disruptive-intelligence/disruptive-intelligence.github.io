---
title: Chapitre 45 — HELIOMED, trois ans plus tard
source: IT/06 Infrastructure & architecture/Cloud/Cloud — briques, flux et rattachement.md
note: Cloud — briques, flux et rattachement
up:
- - Cloud — briques, flux et rattachement
  - ../index.md
- - Partie VII — Décider et gouverner
  - index.md
---

## 45.1 Ce qui a échoué

En 2023, l'annonce était : « tout dans le cloud en dix-huit mois ». Quarante machines ont été copiées sans modification. La facture a doublé. Neuf abonnements échappaient à tout contrôle. Un stockage de notices contenait, par erreur, des réclamations de patients et se trouvait accessible à tous. Un chercheur l'a signalé avant qu'un journaliste ne le trouve. Ce fut le vrai point de départ.

## 45.2 Ce qui a marché

La direction a changé la question. Au lieu de « quand serons-nous dans le cloud ? », elle a demandé : « quel est le meilleur endroit pour chaque application ? »

Onze applications ont été arrêtées. La messagerie, la paie et la gestion des congés sont devenues des SaaS. Le portail client a été reconstruit avec des services gérés, réparti sur trois zones, livré plusieurs fois par semaine. Les données de santé ont rejoint un hébergeur certifié. Le pilotage de l'usine est resté à Saint-Étienne, à côté des machines, avec une copie de ses mesures dans le cloud pour les analyses.

Une équipe de trois personnes tient la plateforme. Les garde-fous refusent les régions hors d'Europe et le stockage public. Chaque ressource a un propriétaire. L'exercice de reconstruction a lieu chaque année.

## 45.3 Ce qui reste

Le serveur de synchronisation de l'annuaire est encore trop accessible. Deux applications anciennes tournent toujours en machines copiées. Le plan de sortie du portail n'a été essayé qu'une fois. Amélie Roux tient cette liste à jour et la présente chaque trimestre.

Personne chez HELIOMED ne parle plus de « passage au cloud ». On parle du portail, de l'usine, des sauvegardes et du budget. C'est peut-être le meilleur signe de maturité : la technique est redevenue un moyen.

## 45.4 Le bilan en chiffres

| | Fin 2023 | Fin 2026 |
|---|---|---|
| Comptes connus | 23, dont 9 hors contrôle | 31, tous rattachés |
| Ressources sans responsable | Environ un tiers | Moins de 3 % |
| Clés permanentes | 64 | 5, avec date de fin |
| Déploiements du portail | 1 par mois, la nuit | 4 par semaine, en journée |
| Restauration vérifiée | Jamais | Deux fois par an |
| Applications arrêtées | 0 | 11 |
| Dépense mensuelle | Référence | 18 % sous la référence |

La dernière ligne fait plaisir à la direction. Pour l'équipe, la plus belle est la troisième. Soixante-quatre portes sont devenues cinq.

## 45.5 Ce qu'Amélie dirait à celle qui commence

« Commence par les identités et les journaux, même si tout le monde te parle de Kubernetes. Dessine les flux à la main, avec les gens qui les utilisent. Ne crois ni ceux qui disent que c'est magique, ni ceux qui disent que c'est toujours pareil. Demande chaque fois qui répond la nuit. Et quand tu ne comprends pas un nom de service, cherche ce qu'il remplace : tu connais presque toujours déjà l'idée. »

> **À retenir de tout le cours.** Le cloud donne des moyens immenses à ceux qui savent ce qu'ils veulent en faire. Les briques changent chaque année. Les questions, elles, restent les mêmes : qui, quoi, par où, à quel prix, et que se passe-t-il si cela s'arrête ?
