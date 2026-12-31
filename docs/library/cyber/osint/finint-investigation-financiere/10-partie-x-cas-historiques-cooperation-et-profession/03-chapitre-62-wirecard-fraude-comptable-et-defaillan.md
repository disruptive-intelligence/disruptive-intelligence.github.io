---
title: 'Chapitre 62 — Wirecard : fraude comptable et défaillance systémique'
source: Cyber/02 OSINT/Finance & cryptoactifs/FININT — investigation financière.md
note: FININT — investigation financière
up:
- - FININT — investigation financière
  - ../index.md
- - Partie X — Cas historiques, coopération et professionnalisation
  - index.md
---

## Contexte et faits

**Wirecard AG** était un fleuron allemand du paiement digital. Coté au DAX, valorisé à plus de 24 milliards € en 2018. En juin 2020, la société reconnaît que **1,9 milliard €** de trésorerie déclarée aux Philippines et à Singapour **n’existe pas**. La société dépose le bilan. Son CEO Markus Braun est arrêté ; le COO Jan Marsalek prend la fuite et reste fugitif.

## Mécanisme financier

Wirecard a, pendant des années, **gonflé son chiffre d’affaires et sa trésorerie** par des opérations fictives :

- Faux clients revendiqués en Asie du Sud-Est (notamment des « TPA » — Third Party Acquirers).
- Faux comptes bancaires bloqués (« escrow accounts ») prétendant détenir des liquidités.
- Faux audits, faux contrats.
- Activités probablement réelles dans des secteurs « adultes » et « jeux d’argent en ligne » mal documentés.

Le ratio entre flux financiers réels et flux déclarés était massivement dégradé. Le commissaire aux comptes (EY) a, pendant des années, accepté des documents non vérifiés.

## Méthodes d’enquête

L’enquête a été déclenchée principalement par :

- **Le Financial Times** (Dan McCrum) qui a publié pendant 5 ans des enquêtes étayées, malgré pressions juridiques massives de Wirecard.
- **Vendeurs à découvert** (short sellers) qui ont identifié les anomalies et publié des analyses.
- **Lanceurs d’alerte internes**.

L’investigation officielle (Bafin, parquet de Munich) a longtemps **sous-estimé** ou **mal interprété** les signaux. La Bafin a même un temps **interdit les ventes à découvert** sur l’action Wirecard et porté plainte contre des journalistes du FT — réaction qui s’est avérée catastrophiquement à contre-courant.

## Conséquences

- **Faillite de Wirecard** en juin 2020.
- **Markus Braun** est jugé à Munich depuis décembre 2022. Le parquet a requis 13 ans de prison, et le jugement est annoncé pour le 14 janvier 2027. Il conteste les faits et reste présumé innocent.[^braun]
- **Jan Marsalek** : en fuite, soupçons d’activités de renseignement et liens avec services russes (révélations 2024+).
- **EY** : poursuites en cours, sanction probable des autorités d’audit.
- **Bafin** : réforme en profondeur, renforcement des pouvoirs.
- **Réformes** : législation allemande sur l’audit et la supervision financière.

## Pourquoi personne n’a appelé la banque ?

La question est un peu injuste, car plusieurs personnes ont effectivement posé de bonnes questions. Elle résume pourtant l’affaire. L’entreprise affirmait que d’énormes sommes se trouvaient sur des comptes en Asie. Des documents semblaient le confirmer. Quand une vérification indépendante a enfin été menée, les banques ont répondu que ces comptes n’existaient pas.

La réputation du groupe avait renversé la charge du doute. Une entreprise technologique, allemande et cotée paraissait crédible ; ses critiques semblaient intéressés, étrangers ou jaloux. Le régulateur a même interdit temporairement de parier sur la baisse de l’action. L’analyste doit repérer ce moment où l’on discute davantage de la personne qui pose la question que de la réponse.

Utilisez l’affaire comme exercice. Choisissez une affirmation essentielle d’une entreprise et cherchez une confirmation qui ne passe **pas** par elle : client, banque, transporteur, organisme public. Si toutes les preuves arrivent du même service, vous ne possédez qu’une source, quelle que soit l’épaisseur du dossier.

Le procès de l’ancien dirigeant n’est pas terminé. Il affirme avoir lui-même été trompé. Jusqu’au jugement attendu en janvier 2027, la note distingue donc la disparition établie des 1,9 milliard d’euros et la responsabilité pénale des personnes, sur laquelle le tribunal doit encore se prononcer.

## Leçons FININT

- **Les analystes externes** (FT, short sellers, lanceurs d’alerte) peuvent voir ce que les autorités officielles ne voient pas — quand le système institutionnel est défaillant ou capturé.
- **La fraude comptable à grande échelle** peut prospérer des années même dans une juridiction développée, si auditeurs et régulateurs sont défaillants.
- **La pression juridique** sur les enquêteurs (procès en diffamation, harcèlement) est une **technique de défense classique** des fraudeurs — il faut savoir y résister.
- **La supervision** dépend autant des autorités que des contre-pouvoirs (presse, marchés, lanceurs d’alerte).
- **La dimension géopolitique** émerge a posteriori : Jan Marsalek et liens avec services russes — illustrant que la criminalité financière peut s’imbriquer avec d’autres enjeux.

-----

[^braun]: t-online, [le jugement Wirecard attendu le 14 janvier](https://www.t-online.de/finanzen/aktuelles/id_101559698/wirecard-urteil-soll-am-14-januar-fallen.html) ; bluewin, [réquisitions du parquet](https://www.bluewin.ch/en/news/prosecutors-seek-13-years-in-prison-for-former-wirecard-ceo-braun-li.3706358).
