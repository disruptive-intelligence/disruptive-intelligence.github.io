---
title: Annexe D — Erreurs fréquentes et faux positifs
source: Cyber/07 Vulnérabilités & MCS/Maintenir dans la durée/Guide des mises à jour Windows et WSUS.md
note: Guide des mises à jour Windows et WSUS
up:
- - Guide des mises à jour Windows et WSUS
  - ../index.md
- - Annexes
  - index.md
---

| # | Situation | Pourquoi c'est trompeur | Bonne lecture |
|---|---|---|---|
| 1 | Machine « 100 % conforme » dans WSUS | elle est en version **hors support** : plus rien n'est applicable | croiser conformité et version (Ch.4) |
| 2 | `ProductName` = « Windows 10 » | valeur figée sur beaucoup de Windows 11 | build ≥ 22000 = Windows 11 |
| 3 | « Installée » dans WSUS | **redémarrage en attente** : correctif inactif | suivre l'état *Pending Reboot* (Ch.8) |
| 4 | Scanner : « KB manquante » | KB **remplacée** par la cumulative suivante, déjà installée | vérifier l'UBR |
| 5 | `Get-HotFix` ne montre pas la KB | ne voit qu'une partie des paquets | `Get-WindowsPackage`, UBR |
| 6 | 24H2 et 25H2 ont le même UBR | même socle, même cumulative | lire build **et** UBR |
| 7 | « Je n'ai rien approuvé et ça s'installe » | source mixte (stratégie cloud), Edge Update libre | vérifier les stratégies de source (Ch.13, 22) |
| 8 | Une machine « clignote » entre deux noms | **SusClientId dupliqué** (clone) | réinitialiser l'identifiant (Ch.13) |
| 9 | Échec massif soudain 0x80244022 | ce n'est pas le poste : **WsusPool arrêté** | IIS, maintenance (Ch.16) |
| 10 | « 2e mercredi = lendemain du Patch Tuesday » | faux quand le mois commence un mercredi | raisonner en J+n (Ch.6) |
| 11 | Supprimer `SoftwareDistribution` en premier | efface les traces, masque la cause | lire les journaux d'abord (Ch.10) |
| 12 | Approuver sur *Tous les ordinateurs* | l'héritage approuve **tout le parc** | approuver par groupe |
| 13 | Refuser une mise à jour pour la « retirer » | refuser ne désinstalle rien | retirer l'approbation / approuver pour suppression / KIR |
| 14 | CVSS 9.8 = urgence absolue | le composant peut être absent ou non exposé | grille de qualification (Ch.7) |
| 15 | Régression lue sur un forum = suspendre tout | cas isolé possible | chercher confirmation, reproduire sur le pilote |
| 16 | `/ResetBase` pour gagner de la place | rend les mises à jour non désinstallables | réservé aux images de référence |
| 17 | Machine « Inconnu » depuis des semaines | elle ne contacte plus WSUS : état périmé | liste des silencieux > 14 jours |
| 18 | Mise à niveau via WSUS sans vérifier les incompatibilités | pas de blocages de protection automatiques hors cloud | consulter Windows release health avant |
| 19 | Postes à jour mais « en retard » d'UBR | le hotpatch a son propre UBR | une valeur par canal (Ch.3) |
| 20 | « WSUS en HTTPS, donc protégé » | modèle de certificat trop ouvert | revue AD CS, épinglage (Ch.19) |
| 21 | Conformité de 99 % | calculée sur les seules machines **vues** par WSUS | donner aussi la couverture (Ch.24) |
| 22 | Taux du mois mesuré le lendemain du Patch Tuesday | les nouvelles mises à jour viennent d'entrer dans le calcul | mesurer à J+22, toujours au même moment |
| 23 | « *Exploited: No* », donc sans urgence | l'avis peut être révisé quelques jours plus tard | relire les révisions et le KEV (Ch.7) |
| 24 | Poste migré vers le cloud, plus aucune mise à jour | une ancienne GPO interdit encore les adresses de Microsoft | retirer les restes de stratégies (Ch.26) |
| 25 | Clé BitLocker demandée après une mise à jour | normal si le démarrage a changé ; ce n'est pas une attaque | clé sauvegardée à l'avance (Ch.11) |
| 26 | Serveur « à jour » juste après la fenêtre | la mise à jour est passée, l'application non | test applicatif par le métier (Ch.21) |
| 27 | Office absent des rapports, donc à jour | WSUS ne voit pas Microsoft 365 Apps | rapport du canal Office (Ch.23) |
| 28 | Échec 404 sur un seul fichier | contenu supprimé, métadonnées présentes | `wsusutil reset` (Ch.16) |

---
