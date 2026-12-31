---
title: Chapitre 66 — Gel, saisie, confiscation et asset recovery
source: Cyber/02 OSINT/Finance & cryptoactifs/FININT — investigation financière.md
note: FININT — investigation financière
up:
- - FININT — investigation financière
  - ../index.md
- - Partie X — Cas historiques, coopération et professionnalisation
  - index.md
---

## Objectif

Comprendre les **étapes du recouvrement d’avoirs** : gel administratif, saisie pénale, confiscation, restitution.

## Le concept

L’**asset recovery** est l’ensemble des procédures permettant de retirer aux criminels les produits de leurs infractions. Cycle :

1. **Identification** : asset tracing (chapitre 59).
1. **Gel** (mesure rapide, conservatoire, parfois administrative).
1. **Saisie** (mesure judiciaire, retient juridiquement l’actif).
1. **Confiscation** (transfert définitif à l’État après condamnation).
1. **Restitution / partage** : aux victimes, à l’État, ou partage international.

## Cadre français

**Gel administratif** :

- **Droit d’opposition de TRACFIN** (article L.561-24 du CMF) : le service peut s’opposer à l’exécution d’une opération pendant dix jours ouvrables. Le président du tribunal judiciaire de Paris peut prolonger ce délai ou ordonner le séquestre des fonds, après avis du parquet.[^opposition] En 2025, TRACFIN l’a utilisé pour la première fois sur des cryptoactifs.
- **Gel des avoirs sanctions** : par décret ou arrêté ministériel (sanctions UE, ONU, OFAC en partie).

**Saisie pénale** :

- **Article 706-141 et suivants du CPP** : saisie de tous biens, en valeur ou en nature.
- Conduite par le juge d’instruction ou le procureur sous autorité juridictionnelle.

**Confiscation** :

- Après condamnation, transfert à l’État (article 131-21 du Code pénal).
- **Confiscation élargie** : possibilité de confisquer les avoirs d’origine inconnue d’une personne condamnée pour certaines infractions, sans avoir à prouver le lien individuel.

**AGRASC** (Agence de Gestion et de Recouvrement des Avoirs Saisis et Confisqués) : gère les biens saisis pendant la procédure, organise leur vente, gère les flux financiers de l’AGRASC.

## Coopération internationale

- **Saisie pénale internationale** : via MLA, EPPO, Eurojust.
- **Reconnaissance mutuelle UE** : décisions de saisie et de confiscation reconnues entre États membres (règlements 2018/1805).
- **Conventions** : OCDE, Mérida, Strasbourg / Varsovie organisent les coopérations en matière d’asset recovery.

## Méthode — chaîne de l’asset recovery

1. **Identifier** : asset tracing rigoureux (chapitre 59).
1. **Documenter** : fiches actifs (chapitre 30) avec juridiction, valeur, support juridique.
1. **Prioriser** : actifs les plus saisissables d’abord (France, UE, pays coopératifs).
1. **Geler rapidement** : actions immédiates pour stopper la dissipation.
1. **Lancer les coopérations** : MLA, Egmont, Eurojust, EPPO selon contexte.
1. **Suivre dans le temps** : asset recovery est un effort de plusieurs années.

## Mini-walkthrough — cas RIVIÈRE (cf. chapitre 59)

Sur les ~10,4 M€ identifiés :

- Gel français immédiat (~3,8 M€ immobilier + ~280 K€ comptes + 850 K€ assurance-vie = ~5 M€).
- Coopération MLA Suisse pour gel compte (~3,2 M€) : délai 3-6 mois.
- Coopération MLA Émirats : délai 6-18 mois, succès incertain.
- Yacht Malte : coopération MLA + reconnaissance mutuelle UE.

Estimation de recouvrement à 24 mois : ordre de grandeur de quelques millions d’euros (fourchette pédagogique, dépendant de la coopération suisse, émiratie et maltaise).

## Geler, saisir, confisquer : trois verbes différents

**Geler** ou s’opposer à une opération empêche provisoirement l’argent de bouger. **Saisir** place le bien sous le contrôle de la justice pendant la procédure. **Confisquer** retire définitivement la propriété, en principe après une décision sur le fond. Dans le langage courant, les trois se mélangent. Dans un rapport, une erreur modifie complètement la situation : la personne dont le bien est saisi en reste propriétaire et peut contester la mesure.

L’écart entre les chiffres illustre ce chemin. En 2025, les juridictions françaises ont saisi 1,44 milliard d’euros d’avoirs. Les confiscations définitives ont atteint 212 millions d’euros, dont 145 millions versés au budget de l’État, et 27 millions ont servi à indemniser des victimes.[^agrasc] On ne peut pas calculer un taux de réussite en divisant simplement ces nombres, puisqu’une confiscation concerne souvent une saisie réalisée des années auparavant.

Pensez aux victimes dès le premier jour. Un bien peut être vendu, son prix consigné et une partie leur revenir. Pour cela, le préjudice doit être documenté, les personnes identifiées et leurs demandes présentées dans les délais. Un beau dossier patrimonial qui oublie cette étape atteint seulement la moitié de son but.

## Erreurs fréquentes

- **Sous-estimer l’urgence** : la dissipation est rapide, l’asset recovery est lent. La vitesse de gel initial est critique.
- **Ne pas prioriser** : disperser ses efforts sur tous les actifs simultanément retarde tout.
- **Ignorer les frais et la dépréciation** : un yacht confisqué peut perdre 50 % de sa valeur entre saisie et vente.

## Limites

L’asset recovery n’est jamais total. Les criminels les plus expérimentés ont des stratégies de protection (multi-juridictionnel, prête-noms, juridictions non coopératives). Un recouvrement **partiel** d’une fraction significative du préjudice est un résultat satisfaisant en pratique. Les pourcentages cités dans le cours sont **pédagogiques** ; la performance réelle dépend fortement du dossier.

## Points clés à retenir

- Cycle : identification → gel → saisie → confiscation → restitution.
- France : AGRASC est l’acteur central.
- UE : reconnaissance mutuelle accélère les procédures.
- Coopération internationale = lente, à anticiper.
- Recouvrement partiel est la norme.

-----

[^opposition]: TRACFIN, [fiche sur le droit d'opposition](https://test.tracfin.finances.gouv.fr/Documentation/FicheFocus-DroitDoppositionVF.pdf).
[^agrasc]: Ministère de la Justice, [bilan 2025 de l'AGRASC](https://www.justice.gouv.fr/actualites/espace-presse/saisies-confiscations-biens-criminels-gerald-darmanin-dresse-bilan-2025-lagrasc), janvier 2026.
