---
title: Chapitre 16 — Gestion des identités et des accès vue GRC
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Gouvernance, risques et conformité (GRC).md
note: Gouvernance, risques et conformité (GRC)
up:
- - Gouvernance, risques et conformité (GRC)
  - ../index.md
- - Partie IV — Sécurité opérationnelle vue GRC
  - index.md
---

## 16.1 Trois principes à défendre

La gouvernance des identités et des accès (IAM) repose sur trois principes. Le **moindre privilège** consiste à ne donner que les droits nécessaires à la fonction. La **séparation des devoirs** veut que celui qui approuve ne soit pas celui qui exécute : la personne qui crée un fournisseur dans l'outil de comptabilité ne doit pas pouvoir valider son paiement. Le **besoin d'en connaître** conditionne l'accès à une information à une nécessité de travail, et non au grade ou à la curiosité.

Ces principes sont admis par tous et contournés tous les jours, pour une raison simple : accorder un droit résout un problème immédiat, alors que le refuser en crée un. Au fil des années, chacun accumule les accès de ses postes successifs. La gouvernance sert à créer une force contraire, avec des processus qui retirent les droits aussi naturellement que d'autres les accordent.

## 16.2 Le cycle de vie d'un compte : arrivée, mobilité, départ

**À l'arrivée**, le *provisioning* crée le compte avec les droits associés au profil de poste, si possible automatiquement à partir de l'outil des ressources humaines. Le raisonnement par profil évite la formule la plus dangereuse de l'informatique : « donnez-lui les mêmes droits que son collègue ».

**À la mobilité**, les anciens droits doivent être retirés au moment où les nouveaux sont accordés. C'est l'étape la plus négligée, parce que personne ne la réclame. Un comptable devenu contrôleur interne qui garde ses droits de saisie contrôle ses propres écritures.

**Au départ**, le *deprovisioning* désactive les comptes le jour même. Le délai entre le départ d'un collaborateur et la désactivation de ses comptes est un bon indicateur de maturité. On pense aussi à ce qui n'est pas dans l'annuaire : outils SaaS souscrits par un service, accès aux réseaux sociaux de l'entreprise, clés d'API, jetons d'accès, badge, ordinateur. Pour un départ conflictuel, l'heure de la coupure se convient à l'avance avec les ressources humaines.

Les prestataires méritent une règle propre. Leur compte porte une date de fin, renouvelée sur demande d'un responsable interne. Sans cette date, leurs comptes survivent au contrat.

## 16.3 La revue des accès

La revue des accès vérifie que les droits accordés sont encore justifiés. Un rythme courant est trimestriel pour les accès privilégiés et semestriel pour les accès standards ; ReCyF attend au minimum une revue annuelle des comptes. Elle se conclut par un compte rendu signé par le **propriétaire des données**, pas par l'informatique : l'informatique sait qui a accès, seul le métier sait qui devrait l'avoir.

Une revue échoue presque toujours de la même manière. On envoie à un responsable un tableau de 800 lignes avec des noms de groupes illisibles, il coche tout et le renvoie. Pour obtenir une vraie décision, on lui présente une liste courte, traduite en langage clair, qui met en avant les anomalies : comptes inactifs depuis 90 jours, personnes parties, accès jamais utilisés, cumuls incompatibles. On mesure ensuite le nombre de droits retirés. Une revue qui ne retire jamais rien n'a sans doute pas eu lieu.

## 16.4 Les comptes à privilèges

Un compte d'administration compromis vaut tous les autres. La gestion des accès à privilèges (PAM) combine un coffre-fort de mots de passe, l'enregistrement des sessions d'administration, la rotation automatique des secrets et l'octroi de droits pour une durée limitée.

Avant l'outil, la gouvernance fixe des règles que tout le monde peut appliquer sans acheter quoi que ce soit : chaque administrateur dispose d'un compte dédié, distinct de son compte de messagerie ; aucun compte n'est partagé ; les comptes d'administration ne naviguent pas sur Internet et ne lisent pas de courriels ; les comptes de service ont un propriétaire et une liste d'usages. Un ou deux comptes de secours, protégés physiquement et surveillés, permettent de reprendre la main si tout le reste tombe. L'ANSSI détaille cette organisation dans ses recommandations sur l'administration sécurisée[^c16-admin].

## 16.5 Authentification : MFA et mots de passe

La politique d'authentification multifacteur précise d'abord **quels comptes** sont concernés : tous les administrateurs, tous les accès distants, tous les utilisateurs qui accèdent à des données sensibles, puis l'ensemble du personnel. Elle précise ensuite **quel type de facteur**. Les méthodes résistantes au phishing, comme les clés FIDO2, les passkeys ou les cartes à puce, sont exigées pour les administrateurs. Un code temporaire ou une notification avec saisie d'un numéro reste acceptable, à titre transitoire, pour les utilisateurs standards, car un site frauduleux peut les relayer en temps réel. Le SMS vient en dernier choix.

La politique de mots de passe a beaucoup évolué. La longueur compte davantage que la complexité, et la rotation périodique imposée est abandonnée, parce qu'elle conduit à des variantes prévisibles. La révision 4 des recommandations du NIST fixe un minimum de 15 caractères lorsque le mot de passe est le seul facteur, et de 8 lorsqu'il s'accompagne d'un second. Elle écarte les règles de composition et le changement à date fixe, mais impose de comparer chaque nouveau mot de passe à une liste de secrets connus comme compromis[^c16-nist]. Le changement reste obligatoire en cas de soupçon de compromission. L'ANSSI va dans le même sens sur la longueur et la multifacteur, avec ses propres critères[^c16-anssi]. La politique met aussi à disposition un gestionnaire de mots de passe et interdit la réutilisation : une interdiction sans outil pour la respecter produit des carnets et des fichiers Excel.

[^c16-admin]: ANSSI, [Recommandations relatives à l'administration sécurisée des SI](https://messervices.cyber.gouv.fr/guides/recommandations-relatives-ladministration-securisee-des-si).
[^c16-nist]: NIST, [SP 800-63B-4, Authentication and Authenticator Management](https://pages.nist.gov/800-63-4/sp800-63b.html), 2025.
[^c16-anssi]: ANSSI, [Recommandations relatives à l'authentification multifacteur et aux mots de passe](https://messervices.cyber.gouv.fr/guides/recommandations-relatives-lauthentification-multifacteur-et-aux-mots-de-passe).

---
