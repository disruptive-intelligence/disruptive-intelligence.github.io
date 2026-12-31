---
title: Partie VII — Répondre
source: Cyber/06 Détection & réponse/Détection & SOC/Attaque et détection dans le cloud.md
note: Attaque et détection dans le cloud
up:
- - Attaque et détection dans le cloud
  - index.md
---

## Chapitre 24 — Contenir sans détruire

### 24.1 Le réflexe à perdre

Sur un réseau classique, on débranche une machine. Dans le cloud, on est tenté de supprimer l'instance. On détruit alors la preuve, et la porte reste ouverte, puisque l'attaquant tient une identité.

On traite dans cet ordre : **identités, persistances, ressources**.

### 24.2 Couper une identité

| Type | Geste | Piège |
|---|---|---|
| Clé permanente | La désactiver | Les sessions déjà obtenues survivent |
| Session d'un rôle | Refuser tout accès aux sessions ouvertes avant maintenant | Les nouvelles sessions restent possibles si la source n'est pas coupée |
| Utilisateur Entra | Bloquer, révoquer les sessions, réinitialiser, contrôler les méthodes | Un jeton d'accès déjà émis peut vivre encore environ une heure |
| Application | Retirer le secret inconnu, désactiver le principal | D'autres secrets peuvent exister |
| Compte de service Google | Le désactiver | Le supprimer rend le retour difficile |
| Compte de service Kubernetes | Retirer ses droits, supprimer les pods qui l'utilisent | Un jeton lié disparaît avec son pod |

Pour les sessions AWS, la console ajoute au rôle une politique qui ressemble à celle-ci. Elle n'affecte que les sessions antérieures à l'heure indiquée.

```json
{
  "Version": "2012-10-17",
  "Statement": [{
    "Effect": "Deny",
    "Action": "*",
    "Resource": "*",
    "Condition": {
      "DateLessThan": { "aws:TokenIssueTime": "2026-11-03T02:41:00Z" }
    }
  }]
}
```


### 24.3 Isoler une ressource

Pour une machine : on prend une copie de ses disques, on capture sa mémoire si c'est possible, puis on lui applique un groupe de sécurité vide, sans règle d'entrée ni de sortie. On retire son rôle. On l'étiquette pour que personne ne la supprime.

Pour un pod : on lui applique une politique réseau qui coupe tout, on l'extrait du service en changeant ses étiquettes, et l'on interdit au nœud de recevoir de nouveaux pods. Supprimer le pod ferait disparaître ses fichiers ; le contrôleur en recréerait un autre, tout aussi vulnérable.

### 24.4 Prévoir

Tout cela se prépare : un **rôle d'intervention** déjà créé dans chaque compte, un compte d'enquête séparé, des scripts essayés, un accès au support du fournisseur avec le bon niveau de contrat. On n'improvise pas une politique de révocation à trois heures du matin.

---


## Chapitre 25 — Enquêter

### 25.1 Le fil

On part d'un événement certain et l'on tire dans les deux sens.

**Vers l'arrière** : quelle identité ? Qui l'a créée, ou lui a donné cette session ? D'où venait la première utilisation anormale ? Où cette clé se trouvait-elle ?

**Vers l'avant** : qu'a-t-elle créé, modifié, partagé, lu ? Pour chaque identité créée, on recommence.

On s'arrête quand il ne reste plus d'identité inexpliquée. On travaille sur **toutes** les régions et tous les comptes, avec les heures en temps universel.

### 25.2 Ce qu'ils ont pris

Si les événements de données étaient actifs, on compte les lectures, les octets, les objets. Sinon, on cherche des indices : volumes facturés de sortie réseau, métriques du stockage, copies partagées. Le journal de facturation est une source d'enquête sous-estimée, et personne ne pense à l'effacer.

### 25.3 Les preuves

On exporte les journaux dans un espace verrouillé, avec leurs empreintes. CloudTrail sait fournir une preuve d'intégrité de ses fichiers. On note qui a fait quoi pendant l'enquête, car les gestes des enquêteurs apparaissent dans les mêmes journaux que ceux de l'attaquant. Le cours [Investigation numérique (forensic)](../../forensic/investigation-numerique-forensic/index.md) présente la méthode générale.

> **Fil rouge, épisode 3**
>
> Le mardi 3 novembre, à 2 h 14, la clé `ci-ancien` se réveille. Le ticket d'Adèle était à la page 3.
>
> À 2 h 17, elle est administratrice. À 2 h 19, elle essaie de couper le journal. Refusé : la politique d'organisation, posée en octobre, l'interdit à tous. La tentative déclenche une alerte critique. À 2 h 26, le téléphone d'Adèle sonne.
>
> À 2 h 41, elle désactive la clé. À 2 h 52, une copie de la base est partagée avec un compte inconnu. L'utilisateur créé à 2 h 16 travaille toujours, et il porte un autre nom.
>
> « J'ai coupé la main qui tenait la porte, écrira-t-elle dans le compte rendu, pas celle qui était déjà entrée. »

---


## Chapitre 26 — Rattraper et reconstruire

### 26.1 La liste de sortie

Avant de déclarer l'incident terminé, on reprend les cachettes du chapitre 12, et l'on coche.

- [ ] utilisateurs, clés et mots de passe créés pendant la période ;
- [ ] politiques modifiées, y compris les versions anciennes que l'on peut réactiver ;
- [ ] politiques de confiance des rôles ;
- [ ] fournisseurs d'identité et domaines fédérés ;
- [ ] secrets d'applications, consentements ;
- [ ] fonctions, tâches planifiées, images, modèles de démarrage ;
- [ ] partages de copies, politiques de stockage ;
- [ ] règles réseau et liaisons entre réseaux ;
- [ ] rôles, comptes de service et contrôleurs d'admission de Kubernetes ;
- [ ] clés de chiffrement dont la suppression est programmée ;
- [ ] toutes les régions.

L'avant-dernière ligne est urgente. Une clé de chiffrement « en attente de suppression » détruira toutes les données qu'elle protège à l'échéance. On annule d'abord, on enquête ensuite.

### 26.2 Reconstruire à partir du code

Quand l'infrastructure est décrite dans des fichiers, on compare l'état réel à l'état voulu. Chaque écart est soit une modification manuelle oubliée, soit une trace. Un compte trop abîmé se remplace : on en ouvre un neuf et l'on y déploie le code. C'est l'un des rares avantages du cloud sur une salle de serveurs, à condition que le code et les données soient sauvegardés **ailleurs**.

---
