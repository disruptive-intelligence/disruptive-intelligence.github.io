---
title: Chapitre 9 — L'identité et les droits
source: IT/06 Infrastructure & architecture/Cloud/Cloud — briques, flux et rattachement.md
note: Cloud — briques, flux et rattachement
up:
- - Cloud — briques, flux et rattachement
  - ../index.md
- - Partie II — Les briques
  - index.md
---

## 9.1 Qui demande quoi, sur quoi

La gestion des identités et des accès, ou **IAM**, répond à chaque instant à la même question : *cette identité a-t-elle le droit de faire cette action sur cette ressource, dans ces conditions ?*

Les identités sont de deux sortes. Les **humains** se connectent à une console ou à un outil. Les **machines** (applications, fonctions, pipelines) agissent sans personne devant l'écran. Elles sont souvent dix ou cent fois plus nombreuses que les humains, et beaucoup moins surveillées.

## 9.2 Les politiques

Un droit s'écrit dans une **politique**. En voici une au format d'AWS, volontairement simple :

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": ["s3:GetObject"],
      "Resource": "arn:aws:s3:::heliomed-notices/*",
      "Condition": {
        "Bool": { "aws:SecureTransport": "true" }
      }
    }
  ]
}
```


Elle se lit ainsi : on *autorise* la *lecture* d'objets, *seulement* dans l'espace « heliomed-notices », *à condition* que la connexion soit chiffrée. Tout ce qui n'est pas écrit est refusé.

Il faut apprendre à craindre l'astérisque. `"Action": "*"` et `"Resource": "*"` donnent tous les droits sur tout. Cette ligne apparaît « pour débloquer » un vendredi soir et reste cinq ans.

Azure raisonne autrement : on attribue un *rôle* prédéfini, comme « lecteur » ou « contributeur », à une identité, sur une *étendue*, qui peut être une ressource, un groupe ou un abonnement entier. L'erreur équivalente consiste à donner « propriétaire » sur l'abonnement.

## 9.3 Les rôles et les accès temporaires

Une bonne architecture évite les clés permanentes. Une machine virtuelle qui doit lire un stockage ne reçoit pas de mot de passe. On lui attribue une **identité**, nommée *rôle* chez AWS, *identité managée* chez Azure, *compte de service* chez Google. Elle obtient auprès de la plateforme un jeton valable quelques heures, renouvelé automatiquement. Rien n'est écrit dans un fichier, et rien n'est à voler durablement.

Les humains suivent le même principe. Ils se connectent avec l'annuaire de l'entreprise, puis *endossent* un rôle pour une durée limitée. L'accès d'administrateur s'active sur demande, avec une justification, pour une heure.

## 9.4 Les chemins d'élévation

Certains droits semblent modestes et sont en réalité immenses. Celui qui peut *modifier une politique* peut s'attribuer tout le reste. Celui qui peut *attacher un rôle puissant* à une machine qu'il contrôle obtient ce rôle. Celui qui peut *réinitialiser le mot de passe* d'un administrateur devient administrateur.

On cherche donc ces chemins, et non seulement les comptes marqués « administrateur ». Des outils dessinent ces relations. Les résultats surprennent presque toujours.

## 9.5 Le compte racine

À la création, chaque compte AWS possède un utilisateur **racine**, qui peut tout. Azure et Google ont des équivalents, comme l'*administrateur général* du tenant Microsoft. On le protège par une clé physique, on le range, on ne l'utilise jamais au quotidien, et son usage déclenche une alerte. On prévoit deux comptes de secours, dont les clés se trouvent dans deux coffres.

## 9.6 Lire une décision d'accès

Quand un accès est refusé, on accuse volontiers « l'IAM ». Il faut pourtant suivre un raisonnement précis. Chez AWS, dans un cas simple, il se déroule ainsi.

1. Une règle d'organisation interdit-elle cette action ? Si oui, tout s'arrête.
2. Un refus explicite existe-t-il quelque part ? Il l'emporte toujours sur les autorisations.
3. Une politique de l'identité ou de la ressource autorise-t-elle l'action ? Sinon, c'est refusé par défaut.
4. Une limite de permissions ou une condition de session réduit-elle encore ce droit ?

L'ordre explique des situations déroutantes. Un administrateur, avec tous les droits, se voit refuser la création d'une machine à Tokyo : la règle d'organisation passe avant lui. Un simulateur, proposé par les fournisseurs, permet de tester une décision sans toucher à la production.

## 9.7 Réduire les droits sans tout casser

Partir d'un droit large et le réduire fait peur, avec raison. Une méthode progressive fonctionne.

On active d'abord les journaux et l'on attend un cycle complet, au moins un mois, pour capter les traitements mensuels. On compare ensuite les droits *accordés* et les droits *utilisés*, avec les outils d'analyse des fournisseurs. L'écart est généralement immense. On retire enfin par paliers, en commençant par les droits dangereux et jamais utilisés, avec un retour arrière prêt.

Un cas demande de la prudence : le droit employé une fois par an, pour la clôture comptable ou l'exercice de reprise. On interroge donc le responsable avant de conclure à l'inutilité.

## 9.8 Les comptes de machines, angle mort

Une personne part et le service des ressources humaines prévient. Une application s'arrête et personne ne dit rien. Son compte reste, avec ses droits, parfois pendant dix ans.

On tient donc pour chaque identité de machine une fiche de quatre lignes : à quoi elle sert, qui en répond, d'où elle doit être utilisée, à quand remonte son dernier usage. Une identité inutilisée depuis quatre-vingt-dix jours est désactivée, puis supprimée un mois plus tard. L'attente intermédiaire évite les mauvaises surprises.

> **À retenir.** Des droits minimaux, des accès temporaires, une authentification forte. Si vous ne deviez soigner qu'une seule brique, ce serait celle-ci.
