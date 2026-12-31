---
title: Chapitre 11 — La connexion unique, et ce qu'elle déplace
source: Cyber/05 Hardening/Identités & accès/Gestion des identités et des accès (IAM).md
note: Gestion des identités et des accès (IAM)
up:
- - Gestion des identités et des accès (IAM)
  - ../index.md
- - Partie III — Relier les applications
  - index.md
---

Un salarié de Valmorel utilise onze applications par jour. S'il doit se connecter onze fois, il choisira onze fois le même mot de passe. La **connexion unique**, ou *SSO* pour *Single Sign-On*, lui permet de prouver son identité une fois le matin et de passer ensuite d'une application à l'autre.

## 11.1 Le guichet et les attestations

Toutes les technologies de connexion unique reposent sur la même mise en scène. L'utilisateur se présente à un **guichet** auquel tout le monde fait confiance. Le guichet vérifie, puis remet une **attestation** valable pour un seul usage. L'application lit l'attestation, vérifie qu'elle émane bien du guichet, et ouvre.

Trois choses rendent l'attestation crédible. Elle est **signée**, donc impossible à fabriquer sans la clé du guichet. Elle est **destinée** à une application précise, donc inutilisable ailleurs. Elle est **datée**, donc périmée en quelques minutes. Chaque faille connue de la fédération revient à avoir négligé l'un de ces trois contrôles : une application qui oublie de vérifier la signature, le destinataire ou la date accepte des attestations qui ne lui étaient pas adressées.

## 11.2 Kerberos, l'ancêtre qui fonctionne toujours

Dans un réseau Windows, ce guichet existe depuis l'an 2000. Il s'appelle **Kerberos**. À l'ouverture de session, le poste obtient du contrôleur de domaine un premier ticket, qui prouve que l'utilisateur s'est identifié. Pour ouvrir un partage de fichiers, le poste présente ce ticket et en reçoit un second, propre au serveur visé. Le mot de passe ne circule pas.

Le protocole est solide, ses usages le sont moins. Un ticket de service est chiffré avec une clé dérivée du mot de passe du compte de service. Si ce mot de passe est faible, un attaquant demande le ticket, l'emporte et le casse tranquillement chez lui. L'attaque s'appelle *kerberoasting* et elle est détaillée dans [Active Directory](../../../../it/active-directory/active-directory/index.md). L'algorithme RC4, qui facilitait beaucoup ce travail, est en voie de disparition : Microsoft a commencé à durcir les contrôleurs de domaine en janvier 2026, a activé le blocage par défaut en avril, puis supprimé en juillet la possibilité de revenir au simple audit. Depuis, un ticket RC4 n'est émis que pour un compte explicitement configuré ainsi.[^rc4] Les comptes qui portent encore cette exception constituent une excellente liste de travail.

Son prédécesseur, **NTLM**, survit par compatibilité. Il n'authentifie pas le serveur, se prête au relais, et Microsoft a annoncé qu'il serait désactivé par défaut dans la prochaine version majeure de Windows Server.[^ntlm] Rien n'oblige à attendre. L'audit de ses usages prend quelques semaines et fait remonter surtout de vieilles imprimantes, des partages appelés par leur adresse IP et des applications oubliées.

## 11.3 Ce que la connexion unique concentre

La connexion unique est une bonne chose pour la sécurité, à condition de regarder la contrepartie en face. Elle remplace cinquante portes médiocres par **une seule, qu'il faut rendre excellente**. Celui qui contrôle le guichet contrôle tout ce qui lui fait confiance.

Trois conséquences pratiques suivent. Le fournisseur d'identité devient l'actif le plus sensible de l'entreprise, au même rang que l'annuaire, et ses administrateurs sont les plus surveillés. Sa **clé de signature** ne doit jamais fuiter, car elle permettrait de fabriquer des attestations au nom de n'importe qui. L'incident Storm-0558, en 2023, l'a illustré à grande échelle : un groupe rattaché à la Chine par Microsoft a obtenu une clé de signature de l'éditeur et consulté des boîtes de messagerie d'administrations américaines et européennes.[^storm0558] Enfin, sa **panne** arrête l'entreprise entière. Il faut l'avoir prévu (chapitre 27).

## 11.4 Les applications qui ne savent pas

Il reste toujours une dizaine d'applications incapables de parler à un fournisseur d'identité. Certaines ont vingt ans. D'autres appartiennent à un éditeur qui n'en voit pas l'intérêt. Trois traitements existent.

Le premier place devant l'application un **mandataire** qui exige la connexion moderne, puis transmet la requête. L'application ne change pas, elle n'est simplement plus joignable autrement. C'est une excellente solution, à condition que l'accès direct soit réellement coupé sur le réseau.

Le deuxième confie le mot de passe à un **gestionnaire** d'entreprise, qui le saisit à la place de l'utilisateur. Celui-ci ne le connaît pas et ne peut ni le réutiliser ni le donner. Le secret existe toujours, mais il est long, unique et renouvelable.

Le troisième consiste à **isoler et programmer la fin**. L'application n'est accessible que depuis un petit groupe de postes, son remplacement figure au budget, et la dérogation porte une date. L'inventaire de ces cas particuliers, tenu à jour, est un excellent argument lorsqu'un métier hésite à financer une migration.

## 11.5 Forger des attestations

La clé qui signe les attestations mérite un paragraphe à elle seule. Un attaquant qui la dérobe n'a plus besoin de se connecter. Il **fabrique** l'attestation de son choix, au nom de qui il veut, avec la mention « plusieurs facteurs vérifiés ». L'attaque est connue sous le nom de *Golden SAML*. Elle visait surtout les serveurs de fédération installés dans les entreprises, où la clé se trouve sur une machine que l'on peut atteindre.

Une variante ne vole rien : l'attaquant, devenu administrateur, **déclare un nouveau domaine fédéré** qu'il contrôle, et le système accepte ensuite ses attestations. Le groupe Storm-0501 a procédé ainsi.[^storm0501] La trace existe pourtant, sous la forme d'un événement d'ajout ou de conversion de domaine, si rare dans la vie normale qu'il doit réveiller quelqu'un.

La meilleure protection est de ne plus héberger soi-même de serveur de fédération. Tant qu'il existe, il appartient au niveau 0, sa clé vit dans un module matériel, et l'on rapproche régulièrement les connexions vues par le cloud de celles que le serveur a réellement délivrées. Une attestation sans connexion d'origine est une fausse.

[^rc4]: Microsoft, [*What changed in RC4 with the January 2026 Windows update*](https://techcommunity.microsoft.com/t5/core-infrastructure-and-security/what-changed-in-rc4-with-the-january-2026-windows-update-and-why/ba-p/4504732), 23 mars 2026.
[^ntlm]: Microsoft, [*Advancing Windows security: disabling NTLM by default*](https://techcommunity.microsoft.com/blog/windows-itpro-blog/advancing-windows-security-disabling-ntlm-by-default/4489526), 2026.
[^storm0558]: Microsoft, [« Analysis of Storm-0558 techniques for unauthorized email access »](https://www.microsoft.com/en-us/security/blog/2023/07/14/analysis-of-storm-0558-techniques-for-unauthorized-email-access/), 14 juillet 2023.
[^storm0501]: Microsoft, [« Storm-0501's evolving techniques lead to cloud-based ransomware »](https://www.microsoft.com/en-us/security/blog/2025/08/27/storm-0501s-evolving-techniques-lead-to-cloud-based-ransomware/), 27 août 2025.

---
