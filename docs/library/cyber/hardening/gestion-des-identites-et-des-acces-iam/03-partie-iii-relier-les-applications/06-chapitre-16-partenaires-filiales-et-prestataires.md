---
title: Chapitre 16 — Partenaires, filiales et prestataires
source: Cyber/05 Hardening/Identités & accès/Gestion des identités et des accès (IAM).md
note: Gestion des identités et des accès (IAM)
up:
- - Gestion des identités et des accès (IAM)
  - ../index.md
- - Partie III — Relier les applications
  - index.md
---

Aucune entreprise ne travaille seule. La question est de savoir comment accueillir des personnes que l'on ne gère pas.

## 16.1 Créer un compte ou faire confiance

Créer un compte interne à chaque partenaire donne une impression de maîtrise. En pratique, on prend en charge le cycle de vie de personnes dont on ignore tout, y compris le départ. Accueillir un **invité** qui s'authentifie auprès de sa propre organisation est préférable, puisque son accès tombe avec son contrat. On garde la décision d'autorisation, on délègue l'authentification.

Cette délégation suppose une confiance qui doit être réglée finement. Accepte-t-on le second facteur du partenaire, ou exige-t-on le sien ? Reconnaît-on ses appareils ? Autorise-t-on toutes les organisations du monde, ou une liste ? Par défaut, les plateformes sont accueillantes. Il faut passer d'une ouverture générale à une **liste d'organisations connues**, avec un parrain et une revue au moins semestrielle des invités. Dans beaucoup d'environnements, la moitié d'entre eux ne se sont pas connectés depuis un an.

## 16.2 Les relations entre annuaires

Entre domaines Active Directory, une **relation d'approbation** permet aux utilisateurs de l'un d'accéder à l'autre. Après un rachat, on la crée en urgence, dans les deux sens et sans filtrage. Elle demeure ensuite vingt ans. Si la filiale est compromise, la maison mère l'est par le même chemin.

La même prudence s'applique aux fournisseurs de services qui administrent votre environnement. Leur accès délégué est commode et ils servent des dizaines de clients, ce qui en fait une cible idéale. On exige des droits limités et temporaires, des comptes individuels, une authentification résistante, et l'on conserve les journaux chez soi.

## 16.3 Les rachats

Une acquisition est le moment où l'on découvre tout ce qui précède, en accéléré. La bonne séquence commence **avant** la signature, par quelques questions simples : combien d'administrateurs, quel second facteur, quelle procédure de départ, quel dernier test d'intrusion ? Cet examen porte un nom, la *due diligence*, et mérite un volet consacré aux identités. Après la signature, on relie les personnes par des invitations avant de relier les réseaux, et l'on n'établit d'approbation entre annuaires qu'après avoir assaini celui que l'on rejoint.

> **Fil rouge, épisode 3**
> En traçant les approbations, Inès découvre que le domaine d'une filiale vendue quatre ans plus tôt est toujours relié à celui du groupe. L'acheteur l'exploite encore. Des inconnus peuvent donc, techniquement, demander des tickets chez Valmorel. La coupure prend quatre minutes. La recherche de ce qui pourrait en dépendre en a pris neuf jours, et n'a rien trouvé.

---
