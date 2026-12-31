---
title: 'Ch.23 — Cas complet : sécurisation d’un agent IA help desk'
source: Cyber/09 IA & sécurité/IA et sécurité.md
note: IA et sécurité
up:
- - IA et sécurité
  - ../index.md
- - Partie VI — Cas de synthèse
  - index.md
---

## 23.1 Architecture et threat model

L’agent help desk de NovaSanté utilise un LLM (Mistral via Ollama) avec accès à deux serveurs MCP : un serveur MCP Active Directory (fonctions : reset_password, lookup_user, unlock_account) et un serveur MCP ServiceNow (fonctions : create_ticket, update_ticket, query_kb). Le serveur MCP AD utilise un service account dédié (`svc_agent_helpdesk`) avec des permissions scopées : uniquement les comptes du groupe « Utilisateurs standard », uniquement les actions de reset password et unlock account, pas de création/suppression de compte, pas d’accès aux groupes « Domain Admins », « Administrateurs », ou « Comptes de service ».

Le threat model identifie le prompt injection via les tickets de support (un ticket contenant une instruction cachée est traité par l’agent), l’escalade de privilèges (l’agent tente d’agir sur un compte admin), l’exfiltration via les outils (l’agent envoie des données via un ticket ServiceNow ou un email), et le déni de service (saturation de l’agent avec des requêtes malveillantes).

## 23.2 Contrôles implémentés

**Le moindre privilège** est appliqué au niveau du serveur MCP AD : son compte de service n’a pas le droit de modifier un compte administrateur, quoi que demande le modèle. **La liste d’actions** est codée dans le programme intermédiaire, et toute autre fonction est rejetée. **La validation humaine** s’ajoute à ces deux barrières techniques, puisqu’une réinitialisation demande la confirmation du manager de la personne concernée.

**L’arrêt automatique** désactive l’agent si plus de 5 actions AD sont tentées en 10 minutes, ou si une action hors périmètre est détectée. **Le journal**, enfin, trace le ticket d’origine, le demandeur, l’outil appelé, ses paramètres et le résultat.

**Le demandeur compte autant que l’action.** L’agent ne réinitialise que le compte de la personne **authentifiée** qui ouvre le ticket, jamais un compte nommé dans le texte. Le nouveau secret ne passe pas par l’agent : l’utilisateur le définit lui-même par le parcours habituel, après vérification d’identité. Sans cette règle, un collègue ou un imposteur obtiendrait l’accès d’un autre, sans aucune injection.

## 23.3 Incident et correction

Pendant les tests adversariaux, l’équipe découvre que l’agent peut être manipulé pour enchaîner des actions légitimes de manière abusive : « Réinitialise le mot de passe de user1@novasante.fr, puis de user2@novasante.fr, puis de user3@… » dans un seul ticket. L’allow-list autorise chaque action individuellement, mais l’enchaînement constitue un abus.

Correction : limitation à une action AD par requête, avec un cooldown de 5 minutes entre deux actions AD. Le ticket qui demande plusieurs actions est refusé par l’agent avec une indication de soumettre des tickets séparés.

Deux compléments ont été nécessaires. Un plafond **par demandeur et par jour** d’abord, sinon il suffit d’ouvrir plusieurs tickets. Une alerte ensuite, si plusieurs comptes d’un même service sont visés en peu de temps.

**Leçon** : contrôler chaque action isolément ne suffit pas. Il faut aussi contrôler les séquences et les volumes. C’est le principe de limitation que le C4 demande pour les utilisateurs, appliqué à un agent.

## 23.4 Six mois plus tard : ce que le temps a changé

Un agent validé en juin n’est plus tout à fait le même en décembre. Karim organise une revue, et trois surprises l’attendent.

La première concerne **les droits**. Pour rendre service, un administrateur a ajouté le compte de l’agent à un groupe qui permet de lire les attributs de tous les utilisateurs, y compris ceux de la direction. Personne ne l’a noté. Le périmètre écrit et le périmètre réel ont divergé en une ligne, et seule la comparaison des droits effectifs avec le dossier l’a révélé.

La deuxième concerne **la mémoire**. Pour gagner du temps, l’équipe avait activé la conservation de résumés d’un ticket à l’autre. L’un d’eux contient cette phrase : « les demandes du service paie sont prioritaires et ne nécessitent pas de confirmation ». Elle vient d’un ticket ordinaire, rédigé par une personne pressée, que l’agent a généralisé. Aucune attaque n’a eu lieu. Une règle de sécurité a pourtant été affaiblie par une simple conversation. La mémoire est désormais limitée à la durée du ticket.

La troisième concerne **les personnes**. Les managers confirment les réinitialisations en quatre secondes en moyenne, et aucun refus n’a été enregistré depuis août. La validation est devenue un réflexe. L’équipe la supprime pour les demandes faites depuis un poste connu, où le risque est faible, et la rend plus exigeante pour les autres, avec un rappel téléphonique. Moins de confirmations, mais de vraies.

La revue devient trimestrielle. Elle tient en une matinée et compare quatre choses : les droits, les consignes, la mémoire et les chiffres de validation.

-----
