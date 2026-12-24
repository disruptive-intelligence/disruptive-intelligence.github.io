---
title: Chapitre 21 — Modèles économiques criminels
source: Cyber/01 CTI & renseignement/Menace cyber/Dark Web.md
note: Dark Web
up:
- - Dark Web
  - ../index.md
- - Partie IV — Économie clandestine
  - index.md
---

Synthèse des modèles économiques observés sur le dark web. Ce chapitre articule les rôles de la Partie III en modèles financiers cohérents.

## 21.1 Le modèle du vendeur individuel

**Acteur** : individu ou petite équipe (1-5 personnes).

**Produit** : spécialisé — drogues, fullz, credentials, documents contrefaits, petits services.

**Volumes** : dizaines à centaines de transactions par mois.

**Revenus annuels** : mal connus. Les dossiers judiciaires, qui montrent surtout les plus gros, vont de quelques dizaines de milliers à plusieurs millions de dollars.

**Risques** : identification via patterns (timing, OPSEC faible), erreurs opérationnelles (réutilisation pseudonyme, leaks personnels), dispute avec un gros acheteur qui dox.

**Exemples publics** : les vendeurs condamnés sont nombreux aux États-Unis, au Royaume-Uni et en Allemagne. Les données d'un marché saisi servent des années : TorNado a conduit à 354 arrestations de vendeurs et d'acheteurs en 2026[^tor-nado-2].

## 21.2 Le modèle de l'opérateur de plateforme

**Acteur** : équipe structurée (5-20 personnes).

**Produit** : infrastructure + arbitrage pour la communauté.

**Revenus** : commissions sur transactions + fees + services premium. Quelques millions à dizaines de millions USD/an pour les grandes plateformes.

**Risques** : saisie (multiple précédents), exit scam devenant la sortie rationnelle, conflits internes, DDoS concurrents.

**Exemples** : Ulbricht (Silk Road), Cazes (AlphaBay), Rui-Siang Lin (Incognito), Conor Fitzpatrick (BreachForums).

## 21.3 Le modèle RaaS

**Acteur** : équipe opérationnelle (10-50 personnes au core).

**Produit** : ransomware + infrastructure + service aux affiliés.

**Revenus** : 10 à 20 % des rançons sur les programmes récents, davantage sur les plus anciens.

**Exemples**, chiffres à ne pas additionner (périodes et méthodes différentes) : LockBit, au moins 500 M USD de rançons selon l'acte d'accusation américain ; Black Basta, au moins 107 M USD selon Elliptic (2023) ; ALPHV, plus de 300 M USD selon le FBI (2023), avant les 22 M USD de Change Healthcare.

**Risques** : saisies d'infrastructure, inculpations nominales (LockBitSupp), conflits d'affiliés, érosion après une saisie (LockBit), **fuite des échanges internes** (Conti, Black Basta).

## 21.4 Le modèle de l'IAB

**Acteur** : individu ou petite équipe.

**Produit** : accès préqualifiés.

**Volumes** : de quelques accès à plusieurs dizaines par an.

**Revenus** : quelques centaines de dollars en médiane par accès, beaucoup plus pour une grande cible (§14.2). Certains préfèrent un pourcentage de la rançon.

**Risques** : identification via l'accès lui-même (si l'acheteur est infiltré, les comms peuvent remonter à l'IAB), erreurs d'OPSEC dans la compromission initiale.

## 21.5 Le modèle du service provider (CaaS)

**Acteur** : opérateur d'un service — phishing kit, DDoS booter, malware-as-service, etc.

**Produit** : service récurrent avec abonnement.

**Revenus** : abonnements (de quelques dizaines à plus d'un millier de dollars par mois).

**Exemples** : Lumma (abonnement à partir de 250 USD par mois avant son déclin), LabHost avant démantèlement (environ 10 000 utilisateurs dans le monde selon Europol).

**Risques** : saisies (LabHost démantelé avril 2024), inculpations d'opérateurs.

## 21.6 Le modèle de blanchiment

**Acteur** : spécialistes financiers, souvent liés à l'écosystème crypto.

**Produit** : conversion crypto → fiat utilisable.

**Revenus** : commission selon le risque, le volume et la vitesse. Garantex et ChipMixer ont traité des milliards de dollars avant leur chute ; les réseaux sinophones, 16,1 milliards en 2025[^cmln-2].

**Risques** : sanctions OFAC (Suex, Garantex, Grinex), saisies (Chipmixer mars 2023, Samourai avril 2024), inculpations (Larry Harmon condamné pour Helix, Alexey Pertsev pour Tornado Cash).

## 21.7 Le modèle de l'hébergeur bulletproof

**Acteur** : opérateur d'infrastructure.

**Produit** : hosting résistant.

**Revenus** : abonnements de hosting premium. Tarif plusieurs fois supérieur à celui d'un hébergeur ordinaire.

**Risques** : saisies (Cyberbunker 2019, multiples avant), sanctions financières (Aeza, Media Land), pression des opérateurs de transit.

## 21.8 La convergence des modèles

Les modèles se chevauchent et convergent. Un acteur peut opérer comme IAB **et** affilié RaaS, comme développeur malware **et** opérateur d'un service CaaS, comme plateforme **et** commanditaire de ransomware. Cette **polymorphie économique** rend l'attribution fine complexe.

Le dark web économique 2025-2026 est mieux décrit comme un **réseau de spécialistes interconnectés** que comme un écosystème de rôles purs. Un même individu ou groupe peut jouer plusieurs rôles selon les opportunités, les contraintes, les rythmes.

## 21.9 Implications analytiques

Pour l'analyste, cette structure économique suggère plusieurs focus.

**Suivre les flux financiers** : chaque modèle produit des patterns crypto distinctifs. Les IAB reçoivent des paiements moyens, les RaaS reçoivent de très gros paiements épisodiques, les stealer operators reçoivent des flux constants de petits paiements. Ces profils orientent une hypothèse, ils ne désignent pas un métier à coup sûr.

**Reconstruire les chaînes de valeur** : identifier le modèle économique d'un acteur aide à identifier ses partenaires amont/aval. Un IAB peut vendre à plusieurs groupes à la fois ; un opérateur de stealer logs alimente des IAB multiples.

**Anticiper les transformations** : les modèles évoluent. Un vendeur individuel peut devenir IAB en montant en gamme, un IAB peut fonder son propre groupe RaaS, un opérateur RaaS peut se retirer en blanchisseur. L'analyste suit ces trajectoires pour anticiper les tendances.

**Calibrer l'attribution** : chaque modèle a ses OPSEC typiques. Un vendeur individuel fait plus d'erreurs personnelles ; un opérateur RaaS opère avec plus de rigueur ; un service provider a des infrastructures plus visibles. L'attribution est plus facile sur certains profils que sur d'autres.

[^tor-nado-2]: BleepingComputer, [354 vendeurs et acheteurs arrêtés](https://www.bleepingcomputer.com/news/security/police-arrest-354-vendors-buyers-in-global-cybercrime-crackdown/), 2026.
[^cmln-2]: Chainalysis, [les réseaux de blanchiment sinophones](https://www.chainalysis.com/blog/2026-crypto-money-laundering/), 27 janvier 2026.

---
