---
title: Partie VIII — Le programme
source: Cyber/06 Détection & réponse/Détection & SOC/Attaque et détection dans le cloud.md
note: Attaque et détection dans le cloud
up:
- - Attaque et détection dans le cloud
  - index.md
---

## Chapitre 27 — Les garde-fous qui changent tout

Quelques réglages, posés au niveau de l'organisation, suppriment des familles entières d'attaques. Ils s'appliquent à tous les comptes membres, administrateurs compris. Chez AWS, le compte de gestion de l'organisation leur échappe : on n'y héberge donc rien et l'on y entre le moins possible.

- Interdire de couper ou de modifier la journalisation et la détection.
- Interdire à un compte de quitter l'organisation.
- Bloquer l'accès public aux stockages.
- Imposer la seconde version du service de métadonnées.
- Interdire la création de clés permanentes, sauf exception nommée.
- Interdire le partage de copies hors de l'organisation.
- N'autoriser que les régions utilisées.
- Refuser l'accès aux ressources de l'entreprise à toute identité extérieure à l'organisation.
- Protéger les sauvegardes et les clés de chiffrement contre la suppression.

Voici le premier, chez AWS. L'exception vise un rôle réservé, dont l'usage est lui-même surveillé.

```json
{
  "Version": "2012-10-17",
  "Statement": [{
    "Sid": "ProtegerLaJournalisation",
    "Effect": "Deny",
    "Action": [
      "cloudtrail:StopLogging", "cloudtrail:DeleteTrail",
      "cloudtrail:UpdateTrail", "cloudtrail:PutEventSelectors",
      "guardduty:DeleteDetector", "guardduty:UpdateDetector",
      "guardduty:DisassociateFromAdministratorAccount"
    ],
    "Resource": "*",
    "Condition": {
      "ArnNotLike": { "aws:PrincipalArn": "arn:aws:iam::*:role/gestion-journaux" }
    }
  }]
}
```


On les pose un par un, dans un compte d'essai, puis partout. On documente la procédure d'exception : sans elle, quelqu'un supprimera le garde-fou un jour de panne.

---


## Chapitre 28 — Une feuille de route

### 28.1 Premier mois

- [ ] activer la détection native dans tous les comptes et toutes les régions ;
- [ ] centraliser les journaux de gestion et d'annuaire, conservés le temps fixé par votre politique (un an est un point de départ courant), protégés ;
- [ ] traiter les comptes privilégiés sans second facteur résistant ;
- [ ] inventorier les clés permanentes et désactiver celles qui dorment ;
- [ ] poser les trois premiers garde-fous ;
- [ ] écrire les règles 1 à 5 et vérifier qu'elles **réveillent** quelqu'un ;
- [ ] mettre une alerte sur la dépense quotidienne.

### 28.2 Premier semestre

Cartographier les chemins d'élévation et couper les plus partagés. Activer l'audit de Kubernetes, retirer les jetons inutiles, appliquer le profil *baseline*. Donner une identité à chaque application. Poser les leurres. Écrire les règles 6 à 12. Créer le rôle d'intervention et s'exercer.

### 28.3 Première année

Remplacer les droits permanents par une élévation à la demande. Appliquer les politiques réseau et le profil *restricted*. Vérifier la provenance des images. Copier les sauvegardes dans une organisation séparée. Automatiser les réponses sans risque, comme la désactivation d'une clé leurre utilisée ou l'isolement d'une machine de test.

### 28.4 Vérifier que cela fonctionne

Une règle jamais déclenchée est une hypothèse. Des outils libres comme Stratus Red Team exécutent, dans un compte de test, des techniques d'attaque connues, puis nettoient derrière eux. On en choisit une par semaine et l'on regarde : l'événement est-il dans le journal ? L'alerte s'est-elle déclenchée ? Quelqu'un l'a-t-il lue ? En combien de temps ?

| Indicateur | Visée |
|---|---|
| Comptes et régions couverts par la détection | 100 % |
| Clés permanentes humaines | Zéro |
| Identités pouvant devenir administratrices | Connues, en baisse |
| Délai entre un événement critique et une réaction humaine | Moins de quinze minutes |
| Règles vérifiées par une simulation dans le trimestre | Toutes les critiques |
| Délai de coupure d'une identité **et de ses descendantes** | Mesuré en exercice |

> **Fil rouge, épilogue**
>
> La copie de la base a été partagée onze minutes après la désactivation de la clé. Elle était chiffrée avec une clé que le compte inconnu n'avait pas le droit d'utiliser : un réglage par défaut, choisi deux ans plus tôt par quelqu'un qui n'avait pas laissé de commentaire. Les données sont restées illisibles.
>
> Adèle ne s'attribue aucun mérite. Dans son compte rendu, elle recense quatre protections qui ont tenu et six qui manquaient. La première action de la liste est datée du jour même : fermer le ticket de la page 3.

---
