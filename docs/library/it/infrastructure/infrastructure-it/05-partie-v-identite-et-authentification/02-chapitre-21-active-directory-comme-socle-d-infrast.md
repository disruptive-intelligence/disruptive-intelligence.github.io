---
title: Chapitre 21 — Active Directory comme socle d'infrastructure
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Infrastructure IT.md
note: Infrastructure IT
up:
- - Infrastructure IT
  - ../index.md
- - Partie V — Identité et authentification
  - index.md
---

*Ce chapitre ne redouble pas le cours AD — il traite l'AD comme brique d'infrastructure centrale dont la compréhension est indispensable même sans être spécialiste AD.*

## 21.1 Ce que l'AD fait réellement

AD n'est pas « un annuaire » — c'est le **socle de l'infrastructure Windows**. AD = **LDAP** (annuaire des utilisateurs, groupes, machines — chaque objet a des attributs, des appartenances, des permissions) + **Kerberos** (protocole d'authentification — TGT, TGS, Service Ticket ; les mots de passe ne transitent jamais sur le réseau après l'authentification initiale) + **DNS** (résolution de noms intégrée — les machines trouvent leur DC via les enregistrements SRV DNS ; si le DNS AD tombe, plus rien ne fonctionne) + **GPO** (Group Policy Objects — configuration centralisée de tous les postes et serveurs : politique de mots de passe, restriction d'exécution, mapping de lecteurs, configuration du firewall Windows, déploiement de logiciels) + **SYSVOL** (réplication des politiques et scripts de login entre les DC) + **trusts** (relations de confiance entre domaines et forêts — un trust mal configuré = un chemin d'attaque inter-domaines).

## 21.2 Le rôle des contrôleurs de domaine

Les DC (Domain Controllers) sont les serveurs les plus critiques de l'infrastructure — ils stockent **tous les comptes**, **tous les mots de passe** (sous forme de hashes NTLM), et délivrent les tickets Kerberos. Un DC compromis = tout ce qui fait confiance au domaine est compromis. C'est pourquoi le **tiering model** est le contrôle fondamental : **Tier 0** (DC, comptes admin domaine, AD CS, AD Connect — la zone la plus protégée), **Tier 1** (serveurs applicatifs, comptes admin serveur), **Tier 2** (postes de travail, comptes utilisateurs). La règle : un compte d'un niveau ne se connecte jamais à une machine d'un autre niveau. Le sens le plus dangereux est celui qu'on oublie : un administrateur du domaine qui ouvre une session sur un poste de travail y laisse de quoi voler son identité.

## 21.3 Les dépendances de l'écosystème Windows

Exchange dépend d'AD (les boîtes mail sont des objets AD). SQL Server peut utiliser l'authentification AD (authentification intégrée Windows). Les partages de fichiers utilisent les groupes AD pour les ACL. Le VPN authentifie contre AD (via RADIUS/NPS). Les applications métier délèguent l'authentification à AD (SSO via Kerberos ou SAML). Le SIEM collecte les logs AD (Event Logs Security). **Quand AD tombe, TOUT tombe.** Un problème AD n'est jamais « un sujet annuaire » — c'est un sujet infrastructure central.

## 21.4 Les attaques qui exploitent l'AD

Vue d'ensemble (le cours AD de la bibliothèque couvre en profondeur) : **Kerberoasting** (demander des TGS pour des comptes de service et cracker les hashes offline), **AS-REP Roasting** (cibler les comptes sans pré-authentification Kerberos), **Pass-the-Hash** (utiliser le hash NTLM volé pour s'authentifier sans le mot de passe), **Golden Ticket** (forger un TGT avec le hash krbtgt → accès illimité au domaine), **Silver Ticket** (forger un Service Ticket), **DCSync** (simuler un DC pour demander la réplication des hashes de tous les comptes), **NTLM relay** (relayer une authentification NTLM vers un autre service). Pourquoi désactiver NTLM quand possible : NTLM est un protocole legacy vulnérable au relay et au pass-the-hash, Kerberos est plus sécurisé.

## Le domaine n'est pas la vraie frontière

On crée parfois un second domaine en pensant isoler une filiale. Dans une même forêt, cette séparation facilite la gestion, mais elle n'arrête pas un attaquant : celui qui contrôle un domaine peut généralement prendre toute la forêt. La vraie frontière de sécurité est la forêt. Cette nuance change des projets entiers, par exemple lors du rachat d'une entreprise dont on ne connaît pas encore l'état.

Les relations d'approbation demandent la même prudence. Elles servent à partager des accès, et elles ouvrent un chemin dans l'autre sens que l'on n'avait pas prévu. Avant de relier deux annuaires, posez une question simple : si l'autre était compromis ce matin, que pourrait-on atteindre chez nous ?

## Les chemins que l'on ne voit pas dans la liste des administrateurs

Le groupe des administrateurs du domaine contient quatre personnes, et tout semble en ordre. Mais un technicien du support peut réinitialiser le mot de passe de l'une d'elles. Un serveur de supervision possède un agent qui exécute des commandes sur les contrôleurs de domaine. Le logiciel de sauvegarde peut lire leur disque. L'hyperviseur peut copier la machine entière. Chacun de ces éléments est, en fait, un administrateur du domaine.

C'est ce que signifie vraiment le Tier 0 : tout ce qui permet de prendre le contrôle, et pas seulement les contrôleurs. Des outils comme BloodHound dessinent ces chemins, et servent autant aux défenseurs qu'aux attaquants. La première lecture est souvent désagréable. Il faut la refaire après les changements, car un seul droit donné trop vite recrée un raccourci.

## La fin de RC4 dans Kerberos

Le Kerberoasting est d'autant plus efficace que les tickets sont protégés par RC4, un algorithme ancien. En 2026, Microsoft a changé le comportement des contrôleurs de domaine en plusieurs étapes, pour ne plus utiliser RC4 par défaut avec les comptes de service.[^rc4] Les anciens équipements qui ne connaissent rien d'autre peuvent cesser de s'authentifier.

Le travail utile consiste à lire les événements d'audit, à identifier les comptes concernés et à renouveler leur mot de passe pour créer des clés AES. On corrige ensuite les machines plutôt que d'autoriser RC4 pour tout le monde. Les comptes de service gérés par le domaine, les gMSA, règlent une bonne partie du problème : leur mot de passe est très long et change tout seul.

## Savoir reconstruire l'annuaire

Restaurer un contrôleur de domaine isolé est assez simple, car les autres lui rendent ses données. Restaurer une forêt entière, quand tous sont chiffrés, est une opération rare et délicate, avec un ordre précis à respecter. Très peu d'équipes l'ont pratiquée. Un essai annuel dans un réseau isolé montre combien de temps il faut, quels mots de passe manquent, et si la sauvegarde était réellement utilisable. Rien d'autre ne permet de le savoir.

[^rc4]: Microsoft, [gestion de l'usage de RC4 par le KDC Kerberos, CVE-2026-20833](https://support.microsoft.com/kb/5073381), 2026.

---
