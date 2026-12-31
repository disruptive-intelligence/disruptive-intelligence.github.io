---
title: Chapitre 25 — Le coffre, le bastion et l'élévation temporaire
source: Cyber/05 Hardening/Identités & accès/Gestion des identités et des accès (IAM).md
note: Gestion des identités et des accès (IAM)
up:
- - Gestion des identités et des accès (IAM)
  - ../index.md
- - Partie VI — Les comptes qui peuvent tout
  - index.md
---

La gestion des accès à privilèges, ou *PAM*, a connu trois âges. Le premier a mis les mots de passe au coffre. Le deuxième a filmé les sessions. Le troisième cherche à supprimer les droits permanents.

## 25.1 Le coffre

Un **coffre** conserve les secrets des comptes puissants. L'administrateur l'ouvre avec sa propre identité, emprunte un secret, et le coffre le change après usage. On gagne une **trace nominative** de l'emploi d'un compte partagé et un secret qui ne vit que quelques heures. Le coffre devient évidemment une cible de premier ordre, et rejoint le niveau 0.

## 25.2 Le bastion

Le **bastion** se place entre l'administrateur et la machine. Il ouvre la connexion à sa place, sans lui montrer le secret, et enregistre ce qui se passe. Il est particulièrement utile pour les prestataires : on sait qui a fait quoi, et l'on coupe d'un geste. Sa limite est connue. S'il existe un autre chemin réseau vers les serveurs, le bastion n'est qu'une suggestion. Il faut fermer les autres routes.

L'enregistrement des sessions concerne des salariés. Il suppose une information préalable, une durée de conservation limitée et un accès restreint aux enregistrements.

## 25.3 L'élévation à la demande

Le modèle actuel part d'un constat : un administrateur n'utilise ses droits que quelques heures par semaine, mais les détient en permanence. L'idée est de les rendre **éligibles** plutôt qu'actifs. Au moment du besoin, il demande l'activation, s'authentifie de nouveau, indique un motif ou un numéro de ticket, et reçoit le rôle pour deux heures. Un rôle très sensible exige l'accord d'un collègue. L'expression anglaise *just in time* résume le procédé, et celle de *zero standing privilege* son horizon.

L'effet sur l'attaquant est réel. Un compte volé à 14 heures ne possède rien. Activer un rôle déclenche une notification et laisse une trace. Pour que cela fonctionne, l'activation doit **exiger une nouvelle authentification forte**, sans quoi le détenteur d'une session volée active le rôle aussi facilement que l'administrateur.

## 25.4 Le faire accepter

Les administrateurs vivent ces mesures comme une défiance, et le projet échoue quand on les traite comme des suspects. Deux arguments sont honnêtes et efficaces. La trace les **protège** : le jour où une base disparaît, elle montre que ce n'était pas eux. Et le premier attaquant qui obtiendra leur compte fera ses dégâts en leur nom. On les associe au choix de l'outil, on mesure le temps que coûte une activation, et on s'assure qu'elle prend moins d'une minute.

## 25.5 Les limites à connaître

L'élévation temporaire protège contre l'usage **futur** d'un compte volé, pas contre un attaquant patient qui attend l'activation. Une activation systématiquement approuvée devient une formalité. Un motif « maintenance » répété deux cents fois n'informe personne. On regarde donc, une fois par mois, un échantillon d'activations avec les intéressés, sans chercher de coupable, pour vérifier que la durée, le rôle et le motif ont un sens.

Il faut aussi surveiller les **chemins parallèles**. Un administrateur sans droit permanent peut rester propriétaire d'une application qui, elle, possède des droits permanents. Il lui suffit d'ajouter un secret à cette application pour retrouver, à toute heure, le pouvoir que l'on croyait lui avoir retiré. Le même détour existe par un script planifié, un compte de service ou une chaîne de déploiement. Les droits se mesurent toujours au résultat.

---
