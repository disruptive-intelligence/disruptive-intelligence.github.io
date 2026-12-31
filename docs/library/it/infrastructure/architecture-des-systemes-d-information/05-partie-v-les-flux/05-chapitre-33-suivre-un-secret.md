---
title: Chapitre 33 — Suivre un secret
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE V — Les flux
  - index.md
---

## 33.1 Ce qu'on appelle un secret

Un mot de passe de service, une clé d'interface applicative, la clé privée d'un certificat, un jeton d'accès, une chaîne de connexion à une base : tous ces objets ont une propriété commune. Celui qui les détient est authentifié *sans être un utilisateur*.

C'est ce qui les rend dangereux. L'usage d'un secret volé ne déclenche en général aucun second facteur, et rarement une alerte. Il fonctionne exactement comme prévu.

## 33.2 Où ils vivent, et qui les voit en clair

Dans un **fichier de configuration**, cas très fréquent, le secret est lisible par toute personne qui accède au serveur, et par toute personne qui accède à ses sauvegardes. Dans le **code source**, il est visible de tous ceux qui ont accès au dépôt. Dans une **variable d'environnement**, il l'est du processus, de certains outils de diagnostic et parfois des journaux de démarrage. Dans un **coffre à secrets**, seule l'application le lit, au moment où elle en a besoin : c'est le modèle à viser. Dans un **ticket, un courriel ou un tableur**, il est visible de tous les destinataires, pour longtemps ; c'est fréquent et rarement avoué.

Deux cas méritent qu'on insiste. Un secret retiré du code source reste dans l'*historique* du dépôt : le supprimer ne le supprime pas, seul son remplacement le rend inoffensif. Et un secret placé dans un fichier de configuration se retrouve dans *toutes les sauvegardes* du serveur. Une sauvegarde de trois ans conserve un secret de trois ans, qui n'a peut-être jamais été changé.

## 33.3 Le chemin d'un secret

1. **Création** : qui le génère, et avec quelle qualité ?
2. **Stockage** : dans un fichier, un coffre ou le code ?
3. **Distribution** : comment arrive-t-il sur le serveur ? Souvent à la main, par quelqu'un qui l'a vu.
4. **Usage** : il est chargé en mémoire, et parfois écrit dans un journal par mégarde.
5. **Rotation** : il est changé, ou ne l'est jamais.
6. **Révocation** : que se passe-t-il s'il fuit ?

Les deux dernières étapes manquent très souvent. Un secret que l'on ne renouvelle pas reste valable indéfiniment, et sa révocation n'a jamais été testée.

La troisième est la plus sous-estimée. Un secret distribué à la main a été vu par au moins une personne, et figure probablement dans un échange écrit. Sa confidentialité est rompue dès la mise en service.

### Exemple — changer un mot de passe que quatre applications partagent

Un compte de service de base de données doit être renouvelé après le départ d'un prestataire. Sur le papier, c'est une commande. En réalité, quatre applications l'utilisent, dont une que personne n'avait recensée. Le mot de passe est changé à midi ; à midi une, l'export comptable s'arrête, et on ne le découvrira qu'à la fin du mois.

La méthode sûre est de créer un *second* compte avec les mêmes droits, d'y basculer les applications une à une, puis d'observer l'ancien compte. Tant qu'il est utilisé, il reste une application à trouver. Quand il ne sert plus depuis un cycle complet, on le supprime. Et l'on en profite pour donner un compte différent à chacune.

## 33.4 Le coffre à secrets, et son paradoxe

Un coffre évite de stocker des secrets en clair, permet de les renouveler automatiquement et garde la trace de qui accède à quoi. Il coûte un composant de plus, une intégration dans les applications qui n'est pas toujours possible, et une exploitation supplémentaire.

Il crée aussi un paradoxe. Un coffre indisponible peut empêcher de démarrer tout ce qui en dépend. Et il a lui-même besoin d'un secret pour s'ouvrir : c'est une dépendance circulaire, que l'on résout avec un matériel dédié, un service cloud ou plusieurs personnes détenant chacune une partie de la clé.

En pratique, les applications gardent souvent le secret en mémoire après l'avoir obtenu. Une panne du coffre n'arrête donc pas ce qui tourne : elle empêche ce qui redémarre. La panne est différée, comme celle du DHCP au [§15.3](../02-partie-ii-les-composants-d-infrastructure/09-chapitre-15-le-dhcp-attribution-d-adresses.md#153-le-bail-et-pourquoi-la-panne-est-differee). Dans le cloud, une autre réponse existe : supprimer le secret. La plateforme attribue une identité à la machine ou au conteneur et lui délivre des jetons de courte durée, si bien qu'il n'y a plus rien à stocker.

### Scénario — l'application ne redémarre plus

L'application tourne. Après un redémarrage planifié, elle refuse de se lancer. On accuse la mise à jour. En réalité, le coffre est injoignable, ou le secret a expiré. Le schéma aurait dû montrer que l'application dépend du coffre *au démarrage*. Le signe distinctif est celui-ci : elle fonctionnait, elle ne redémarre plus, et rien d'autre n'a changé.

## 33.5 Sur un schéma

Un secret n'est ni un composant ni un flux. C'est un attribut d'un flux existant, et il n'est donc presque jamais représenté. Une simple annotation sur un trait, « compte de service, secret dans le coffre, renouvelé tous les 90 jours », vaudrait pourtant bien des paragraphes.

### Vocabulaire de réunion

| Ce que vous entendrez | Ce que la personne veut dire | À vérifier |
|---|---|---|
| « Le mot de passe est dans le fichier de conf » | Le secret est en clair sur le serveur | Et dans toutes les sauvegardes |
| « On l'a mis dans le vault » | Un coffre est utilisé | Est-il un point de rupture au démarrage ? |
| « On va le changer » | Une rotation ponctuelle est prévue | À combien d'endroits faut-il le modifier ? |
| « C'est un compte de service » | L'identité n'est pas humaine | Depuis quand son secret n'a-t-il pas changé ? |
