---
title: Chapitre 30 — Le métier d'expert en social engineering
source: Cyber/02 OSINT/Facteur humain/HUMINT & social engineering.md
note: HUMINT & social engineering
up:
- - HUMINT & social engineering
  - ../index.md
- - Partie VII — Synthèse et cas pratiques
  - index.md
---

## 30.1 Les métiers

Le social engineering professionnel couvre plusieurs métiers distincts.

**Red teamer SE / pentester spécialisé.** Exécution de tests d'intrusion social engineering (phishing, vishing, intrusion physique, élicitation) pour des organisations clientes. Travail en cabinet de conseil en cybersécurité ou en équipe interne de sécurité offensive.

**Consultant en sensibilisation.** Conception et délivrance de programmes de formation adaptés aux profils de risque. Développement de simulations réalistes (campagnes de phishing, exercices de vishing, tabletop exercises).

**Analyste en contre-ingénierie sociale.** Détection et analyse des tentatives de social engineering ciblant l'organisation. Veille sur les menaces, coordination avec les services de renseignement (DGSI pour l'ingérence étrangère), investigation sur les incidents.

**Formateur.** Enseignement des techniques de social engineering et de contre-ingénierie sociale dans un contexte académique ou professionnel.

**Enquêteur spécialisé.** Investigation post-incident, analyse forensique de campagnes de phishing, expertise judiciaire.

## 30.2 Les compétences

Le profil du praticien en social engineering est par nature transversal : psychologie appliquée (compréhension des biais, des leviers d'influence, des dynamiques interpersonnelles), communication (aisance orale, capacité d'adaptation, gestion du stress en situation d'imposture), OSINT (maîtrise des techniques de reconnaissance en sources ouvertes), technique (compréhension des systèmes email, des protocoles d'authentification, des technologies de contrôle d'accès, des outils d'infrastructure), rédaction (capacité à produire des rapports clairs, factuels et actionnables), et éthique (discernement, intégrité, capacité à tracer et respecter des limites).

## 30.3 Les certifications

Plusieurs certifications couvrent le social engineering, avec des niveaux de profondeur variables.

**SANS SEC467, Social Engineering for Security Professionals.** Formation courte (deux jours) consacrée au sujet : reconnaissance, phishing, prétexte, mesure. Pas de certification GIAC dédiée.[^sec467] Elle a porté auparavant le numéro SEC567, encore cité dans beaucoup de listes.

**OSCP / OSCP+ (OffSec).** Certification de pentest technique, sans volet ingénierie sociale évalué. Utile pour travailler en red team, pas pour prouver une compétence sur ce sujet.

**GPEN (GIAC Penetration Tester).** Pentest généraliste, où l'ingénierie sociale reste marginale.

**Formations de Social-Engineer, LLC (Christopher Hadnagy).** Elles ont structuré la discipline, et ses livres restent cités. À savoir : leur auteur a été exclu de la conférence DEF CON en 2022 pour manquement au code de conduite. Il a contesté cette décision en justice ; sa plainte en diffamation a été rejetée en mai 2025.[^hadnagy]

Les certifications spécialisées restent rares. L'expérience pratique (campagnes réelles, rapports de red team, portfolio de missions) reste le critère de différenciation principal pour les recruteurs.

## 30.4 L'éthique comme compétence fondamentale

Le praticien de social engineering possède un savoir-faire de manipulation interpersonnelle. Cette compétence confère un pouvoir — et la responsabilité qui l'accompagne est non négociable. L'éthique n'est pas une contrainte externe imposée au praticien : c'est une compétence interne qui guide chaque décision opérationnelle.

Les questions éthiques récurrentes incluent : jusqu'où aller dans la manipulation pendant un test autorisé ? Comment gérer la découverte de vulnérabilités personnelles d'un employé (addiction, problèmes financiers) pendant la reconnaissance ? Comment rédiger un rapport qui améliore les défenses sans humilier les individus ? Comment gérer la pression d'un commanditaire qui demande des résultats individuels nominatifs pour sanctionner des employés ?

La réponse à ces questions n'est pas dans un code de conduite abstrait — elle est dans le discernement professionnel du praticien, formé par l'expérience, la réflexion et le dialogue avec ses pairs.

## 30.5 Perspectives de carrière

La demande de compétences en social engineering est en croissance structurelle. Les entreprises réalisent que la technologie seule ne suffit pas à protéger contre une menace qui exploite le facteur humain. La réglementation pousse dans le même sens : DORA impose déjà des tests fondés sur la menace à une partie du secteur financier (19.1), et la loi française qui transpose NIS2, adoptée par le Parlement le 15 décembre 2026, concerne environ 15 000 entités.[^resilience] NIS2 cite la formation parmi les mesures de base ; elle n'impose pas de test d'ingénierie sociale en tant que tel. La menace IA (deepfakes, phishing personnalisé) renforce le besoin de praticiens capables de tester et de former.

Les trajectoires de carrière incluent : le consulting (missions de red team SE pour des clients variés), le poste en interne (responsable de la sensibilisation, responsable du red team interne, analyste en contre-ingérence), le management (direction d'un service de sécurité offensive, RSSI avec une spécialité en facteur humain), et la formation/recherche (enseignement, publication, conférences comme DEF CON ou leHACK).

---

> **🔴 FIL ROUGE — Opération CONFIANCE — Épisode final**
>
> **Le rapport.** Après 6 semaines de test, Nathan livre son rapport à Marc Tessier (DG) et Lucie Ferraro (RSSI) lors d'une restitution de 2 heures en comité restreint.
>
> **Résultats :**
>
> - **Phishing** : taux de clic 28,3 % (34/120), 18 identifiants collectés dont 2 comptes admin
> - **Vishing** (Yasmine, semaine 4) : 4 appels au helpdesk pour une réinitialisation, 2 obtenues, dont 1 reset MFA sur un compte à privilèges
> - **Intrusion physique** : réussie sur 2 sites sur 3 (Bordeaux, puis Paris en semaine 5 ; échec à Toulouse, où le gardien a rappelé le prestataire par le numéro du contrat et prévenu le responsable sécurité, bonne pratique citée en premier dans la restitution)
> - **Élicitation** : 4 réussites sur 6 tentatives en contexte informel (cantine, fumoir, café)
> - **Implant réseau** : déployé à Bordeaux, actif 72h avant détection par l'équipe réseau (alerte sur un nouveau device inconnu)
> - **Taux de signalement** : 2,5 % (3 emails signalés au SOC sur 120 envoyés)
>
> **Impact potentiel si exploitation réelle :** les 2 comptes admin compromis auraient permis l'accès au tenant Entra ID, à l'ensemble des emails (Exchange Online), aux fichiers SharePoint (dont les documents du programme de défense) et au VPN. L'implant réseau aurait permis l'exfiltration de données depuis le réseau de production de Bordeaux.
>
> **Cas du « recruteur » étranger :** Nathan intègre le cas de David Chen dans le rapport comme illustration de la menace de niveau étatique. Le rapport souligne que la même vulnérabilité humaine (réceptivité à la flatterie, absence de contre-élicitation) a été exploitée par le red team (exercice contrôlé) et par un acteur de renseignement étranger (menace réelle).
>
> **Recommandations P0 :** (1) Déployer FIDO2 sur tous les comptes à privilèges et supprimer leurs méthodes de secours plus faibles, (2) Renforcer les procédures de helpdesk (rappel sur numéro enregistré, confirmation du manager, jamais mot de passe et MFA dans le même appel), (3) Double validation des virements > 5 000 € et de tout nouveau bénéficiaire, avec rappel du fournisseur pour chaque changement d'IBAN.
>
> **Recommandations P1 :** (4) Formation ciblée par profil de risque (ingénieurs R&D : contre-élicitation, DAF : BEC, helpdesk : pretexting, réception : intrusion physique), (5) Migration du contrôle d'accès vers DESFire EV3 avec clés propres à Helios, et désactivation de l'ancienne technologie sur les lecteurs, (6) Tourniquets anti-tailgating aux accès principaux.
>
> **Recommandations P2 :** (7) Exercices réguliers centrés sur le signalement (email et téléphone), avec bouton relié au SOC, (8) Brief systématique avant les salons professionnels et les voyages, (9) Audit OSINT de la surface d'exposition de l'entreprise (informations accessibles en source ouverte).
>
> Helios lance un programme de remédiation sur 12 mois. Nathan conclut sa restitution : « La meilleure défense technique ne vaut rien si un humain tient la porte. Et la meilleure formation ne vaut rien si la culture d'entreprise punit ceux qui signalent un doute plutôt que de les remercier. »

[^sec467]: SANS, [SEC467, Social Engineering for Security Professionals](https://sans.org/cyber-security-courses/social-engineering-security).
[^hadnagy]: The Register, [Defamation lawsuit against DEF CON dismissed](https://theregister.com/2025/05/16/def_con_defamation_dismissed/), mai 2025.
[^resilience]: Banque des Territoires, [Cybersécurité : le Parlement a enfin adopté le projet de loi](https://www.banquedesterritoires.fr/cybersecurite-le-parlement-enfin-adopte-le-projet-de-loi), décembre 2026.

---
