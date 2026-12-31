---
title: Chapitre 20 — LDAP et annuaires
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Infrastructure IT.md
note: Infrastructure IT
up:
- - Infrastructure IT
  - ../index.md
- - Partie V — Identité et authentification
  - index.md
---

Un annuaire est une base de données hiérarchique optimisée pour la lecture — il stocke les utilisateurs, les groupes, les machines et les services. **LDAP** (Lightweight Directory Access Protocol — port 389, LDAPS port 636) est le protocole standard. La structure DIT (Directory Information Tree) : DC (Domain Component — dc=corp,dc=com), OU (Organizational Unit — ou=Users), CN (Common Name — cn=Alice Dupont), DN (Distinguished Name — chemin complet : cn=Alice,ou=Users,dc=corp,dc=com). Les opérations : Bind (authentification), Search (recherche), Add, Modify, Delete.

OpenLDAP vs Active Directory : OpenLDAP est un annuaire LDAP léger sous Linux. Active Directory est un annuaire enrichi sous Windows — LDAP + Kerberos + DNS + GPO (traité au Ch.21). Les risques LDAP : **anonymous bind** (connexion sans credentials → lecture complète de l'annuaire — tous les utilisateurs, groupes, attributs), **LDAP sans TLS** (port 389 — credentials en clair sur le réseau → toujours utiliser LDAPS 636 ou STARTTLS), **injection LDAP** (similaire à l'injection SQL mais sur les requêtes LDAP).

## Pourquoi une recherche LDAP intéresse autant l'attaquant

L'annuaire répond volontiers aux questions, c'est son métier. Dans un domaine Active Directory, n'importe quel compte ordinaire peut par défaut lire une grande partie de l'annuaire : noms, services, groupes, machines, descriptions. Un attaquant qui vole le compte d'un stagiaire obtient donc en quelques minutes le plan de l'organisation et la liste des administrateurs.

Le champ « description » réserve des surprises. Des équipes y ont noté un mot de passe pour ne pas l'oublier, en pensant que seuls les administrateurs le voyaient. Une recherche dans son propre annuaire, faite une fois par trimestre, retire ces trésors avant que quelqu'un d'autre ne les trouve. La surveillance, elle, repère un compte bureautique qui demande soudain la totalité de l'annuaire.

## Chiffrer LDAP, et vérifier à qui l'on parle

Une connexion simple en LDAP transmet le mot de passe tel quel. Les applications anciennes et les copieurs utilisent encore souvent ce mode. LDAPS ou STARTTLS chiffrent l'échange, à condition que l'application vérifie le certificat du serveur. Beaucoup de documentations proposent de désactiver cette vérification « en cas d'erreur ». Le trafic reste chiffré, mais peut-être vers un faux serveur.

Du côté d'Active Directory, exiger la signature des échanges et relier l'authentification au canal chiffré empêche qu'une connexion soit relayée par un attaquant. Avant d'imposer ces réglages, on active la journalisation qui montre quelles applications ne les respectent pas. On trouve presque toujours une imprimante, un vieux logiciel et un script oublié.

## Le compte de service de l'application

Pour chercher un utilisateur, une application a besoin d'un compte dans l'annuaire. Il doit seulement pouvoir lire. On rencontre pourtant des comptes de ce type membres des administrateurs du domaine, parce que l'installation avait échoué une première fois et que cela « réglait le problème ». Son mot de passe figure en clair dans un fichier de configuration : celui qui lit ce fichier devient administrateur de tout. C'est l'une des vérifications les plus rentables d'un audit.

---
