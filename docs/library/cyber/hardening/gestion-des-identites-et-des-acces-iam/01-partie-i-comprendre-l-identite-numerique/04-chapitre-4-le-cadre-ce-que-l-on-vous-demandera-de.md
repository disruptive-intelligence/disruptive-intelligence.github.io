---
title: 'Chapitre 4 — Le cadre : ce que l''on vous demandera de prouver'
source: Cyber/05 Hardening/Identités & accès/Gestion des identités et des accès (IAM).md
note: Gestion des identités et des accès (IAM)
up:
- - Gestion des identités et des accès (IAM)
  - ../index.md
- - Partie I — Comprendre l'identité numérique
  - index.md
---

Peu de domaines de la sécurité sont cités dans autant de textes. Le lire comme une contrainte est décourageant. Le lire comme une liste de questions auxquelles il faudra répondre un jour est plus utile, car elles se ressemblent toutes.

## 4.1 Les textes européens et français

Le **RGPD** ne parle pas de gestion des identités, mais son article 32 exige des mesures de sécurité adaptées au risque, et la CNIL en tire des conséquences très concrètes. En janvier 2026, elle a infligé 27 millions d'euros d'amende à Free Mobile et 15 millions à Free, en relevant notamment que l'authentification au réseau privé des salariés n'était pas assez robuste et que la détection des comportements anormaux était inefficace.[^cnil-free] Quelques jours plus tard, France Travail recevait une amende de 5 millions. Des attaquants avaient usurpé des comptes de conseillers d'un organisme partenaire, et la CNIL a retenu trois manquements : une authentification trop faible, une journalisation insuffisante, et des **habilitations définies trop largement**, qui permettaient à un conseiller de consulter des dossiers de personnes qu'il ne suivait pas.[^cnil-ft] Ce dernier point mérite d'être relu. L'attaquant a hérité de droits que personne n'aurait dû avoir.

La CNIL a aussi publié en 2025 une recommandation consacrée à l'authentification multifacteur, qui examine le sujet dans l'autre sens : comment protéger sans collecter plus de données que nécessaire.[^cnil-mfa] La biométrie, l'usage du téléphone personnel et la conservation des journaux de connexion y sont abordés.

La directive **NIS 2** cite explicitement les politiques de contrôle d'accès et l'authentification à plusieurs facteurs. Le règlement d'exécution 2024/2690, qui s'applique directement à certaines catégories comme les fournisseurs de cloud ou de services gérés, est le texte le plus précis dont on dispose. Son annexe consacre une section entière au contrôle d'accès : droits accordés selon le besoin et revus périodiquement, comptes d'administration réservés aux tâches d'administration, identités uniques rattachées à une personne, comptes partagés seulement avec une justification documentée, authentification proportionnée à la sensibilité.[^nis2-2690] Même quand on n'y est pas soumis, cette section constitue une excellente trame de politique interne.

Le règlement **DORA** impose au secteur financier des exigences voisines. En matière d'identification électronique du public, c'est le règlement **eIDAS**, révisé en 2024, qui fixe les règles et crée le portefeuille européen (chapitre 33).

## 4.2 Les référentiels

L'**ANSSI** publie un guide sur l'authentification multifacteur et les mots de passe, un autre sur l'administration sécurisée, et un troisième, paru en octobre 2023, sur l'administration des systèmes reposant sur Active Directory.[^anssi-mfa] [^anssi-ad] Le dernier compte plus de 160 pages et constitue la référence en français sur le cloisonnement d'un annuaire. Il ne traite pas des environnements hybrides, un manque à connaître avant de s'y fier entièrement.

Le **NIST** américain a publié en juillet 2025 la quatrième version de son guide sur l'identité numérique, SP 800-63.[^nist63] Elle définit trois niveaux d'assurance, distincts pour la vérification de l'identité, l'authentification et la fédération. Son vocabulaire s'est imposé partout. On retiendra surtout ses niveaux d'authentification : le premier se contente d'un facteur, le deuxième en exige deux et doit au moins **proposer** une méthode résistante à l'hameçonnage, le troisième impose cette résistance avec une clé qui ne peut pas être extraite de l'appareil.

La norme **ISO/IEC 27001** traite le sujet dans son annexe A, avec des mesures sur la gestion des identités, les informations d'authentification, les droits d'accès et les privilèges. Dans le secteur du paiement, **PCI DSS** est plus directif encore.

## 4.3 Les cinq preuves qu'un auditeur demande toujours

Les textes varient, les demandes convergent. Un auditeur prendra une personne partie il y a trois mois et demandera **la date de fermeture de chacun de ses accès**. Il demandera **la liste des administrateurs** et le motif de chacun. Il voudra voir **la dernière revue des droits**, et surtout les droits qu'elle a permis de retirer : une revue qui ne retire jamais rien n'a pas eu lieu. Il vérifiera **l'approbation d'un accès sensible** pris au hasard. Il cherchera enfin un **compte partagé** et demandera qui l'a utilisé tel jour.

Une organisation capable de répondre à ces cinq questions en une journée est en bonne santé, quel que soit le logiciel qu'elle utilise. Une organisation qui met onze jours, comme Valmorel, a trouvé son sujet.

[^cnil-free]: [CNIL](https://www.cnil.fr/fr/node/168010), sanctions à l'encontre de Free Mobile et de Free, janvier 2026.
[^cnil-ft]: CNIL, [« Violation de données : sanction de 5 millions d'euros à l'encontre de France Travail »](https://cnil.fr/fr/violation-de-donnees-sanction-5millions-france-travail), janvier 2026.
[^cnil-mfa]: CNIL, [« Authentification multifacteur : les recommandations de la CNIL pour mieux protéger les données »](https://www.cnil.fr/fr/recommandation-mfa), 1er avril 2025.
[^nis2-2690]: Règlement d'exécution (UE) 2024/2690 du 17 octobre 2024, annexe, point 11 [« Contrôle d'accès »](https://eur-lex.europa.eu/eli/reg_impl/2024/2690/oj/fra).
[^anssi-mfa]: ANSSI, [*Recommandations relatives à l'authentification multifacteur et aux mots de passe*](https://cyber.gouv.fr/publications/recommandations-relatives-lauthentification-multifacteur-et-aux-mots-de-passe), version 2.0, 2021.
[^anssi-ad]: ANSSI, [*Recommandations relatives à l'administration sécurisée des systèmes d'information reposant sur Microsoft Active Directory*](https://www.it-connect.fr/un-nouveau-guide-de-lanssi-sur-la-securisation-de-lactive-directory-par-le-cloisonnement/), octobre 2023, présenté par IT-Connect.
[^nist63]: NIST, SP 800-63-4, [*Digital Identity Guidelines*](https://csrc.nist.gov/pubs/sp/800/63/4/final), juillet 2025.

---
