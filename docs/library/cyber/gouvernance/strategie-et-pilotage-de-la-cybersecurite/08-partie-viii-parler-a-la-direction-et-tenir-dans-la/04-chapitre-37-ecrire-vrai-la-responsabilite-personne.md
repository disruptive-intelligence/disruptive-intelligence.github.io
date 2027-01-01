---
title: 'Chapitre 37 — Écrire vrai : la responsabilité personnelle'
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Stratégie et pilotage de la cybersécurité.md
note: Stratégie et pilotage de la cybersécurité
up:
- - Stratégie et pilotage de la cybersécurité
  - ../index.md
- - Partie VIII — Parler à la direction et tenir dans la durée
  - index.md
---

## 37.1 Trois affaires, trois limites

L'affaire Uber montre la limite la plus nette : dissimuler. Celle de TSB (chapitre 27) en montre une autre : certifier sans avoir vérifié. La troisième est plus nuancée.

En octobre 2023, le gendarme boursier américain (SEC) poursuit l'éditeur SolarWinds et, pour la première fois, son responsable de la sécurité en personne. Il leur reproche d'avoir présenté aux investisseurs une sécurité meilleure que la réalité décrite dans les échanges internes. En 2024, le juge écarte la plupart des griefs. Il laisse subsister ceux qui visent une « déclaration de sécurité » publiée sur le site de l'entreprise, à propos des mots de passe et des accès. Le 20 novembre 2025, la SEC abandonne les poursuites restantes[^c37-sw].

L'issue est favorable au responsable. Elle est arrivée après deux ans de procédure, et elle n'efface pas la question de fond : la page commerciale sur la sécurité dit-elle ce que l'équipe écrit en interne ?

## 37.2 Une hygiène d'écriture

- **Relire tout ce qui est publié en votre nom** : page « sécurité » du site, réponses aux questionnaires, clauses, dossier d'assurance. Une affirmation inexacte dans un questionnaire d'assurance peut aussi coûter l'indemnisation.
- **Remplacer les absolus.** « Toutes nos données sont chiffrées » est probablement faux. « Les données des clients sont chiffrées sur nos serveurs et pendant leur transfert » peut être vérifié.
- **Écrire les désaccords calmement.** « Je recommande X. Le comité a retenu Y pour telle raison. Le risque restant est Z. » Sans ironie ni prophétie.
- **Éviter les formules de colère** dans les messageries internes. Elles seront lues hors contexte, par des personnes qui ne vous connaissent pas.
- **Signer ce que l'on a vérifié**, et dire ce que l'on n'a pas vérifié.

Cette discipline ne consiste pas à écrire moins. Une organisation où l'on n'ose plus écrire les problèmes ne les corrige plus. Le conseil d'un juriste est utile pour fixer ce qui doit être tracé, et où.

## 37.3 En France

La responsabilité pèse d'abord sur l'organisation et sur ses dirigeants. Un responsable de la sécurité peut toutefois être concerné, par exemple s'il a reçu une **délégation de pouvoirs** : le dirigeant lui transfère alors une part de sa responsabilité pénale. Les tribunaux exigent que le délégataire ait la compétence, l'autorité et les moyens nécessaires. Accepter une délégation sans budget ni pouvoir de décision revient donc à prendre un risque sans contrepartie. Avant de signer, on demande l'avis d'un avocat, et l'on vérifie si l'assurance des dirigeants de l'entreprise couvre la fonction.

## 37.4 Exercice : relire sa propre page

Voici la page « sécurité » d'Ardelane à l'arrivée de Sofia Renard, et la version qui l'a remplacée.

| Avant | Ce qui ne va pas | Après |
|---|---|---|
| « Vos données sont protégées par un chiffrement de niveau militaire » | L'expression n'a pas de sens précis | « Les échanges avec notre portail sont chiffrés (TLS 1.2 ou plus récent) » |
| « Nos systèmes sont surveillés 24 h/24 » | Faux à cette date : la surveillance s'arrêtait à 18 heures | Retiré, puis rétabli en septembre quand c'est devenu vrai |
| « Nous respectons les normes les plus strictes » | Lesquelles ? | « Nous suivons le cadre NIST CSF 2.0. Nous ne sommes pas certifiés ISO 27001 » |
| « Tous nos salariés sont formés » | Personne n'avait le chiffre | « 91 % des salariés ont suivi la formation de l'année » |

Le service commercial craignait de perdre des clients. Deux acheteurs ont au contraire cité cette page comme un motif de confiance. Une limite reconnue rend le reste crédible.

[^c37-sw]: Harvard Law School Forum on Corporate Governance, [SolarWinds Dismissed: What the SEC's U-Turn Signals for Cyber Enforcement](https://corpgov.law.harvard.edu/2025/12/07/solarwinds-dismissed-what-the-secs-u-turn-signals-for-cyber-enforcement/), 7 décembre 2025 ; SEC, [Litigation Release 26423](https://www.sec.gov/enforcement-litigation/litigation-releases/lr-26423).

---
