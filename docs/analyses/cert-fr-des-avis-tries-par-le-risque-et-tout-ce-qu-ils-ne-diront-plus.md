---
title: "CERT-FR : des avis triés par le risque, et tout ce qu'ils ne diront plus"
date: 2026-12-27
kind: analysis
theme: "cyber"
slug: "cert-fr-des-avis-tries-par-le-risque-et-tout-ce-qu-ils-ne-diront-plus"
organization: "Agence nationale de la sécurité des systèmes d’information (ANSSI) — CERT-FR"
rubriques:
  - cyber-menaces-cti
tags:
  - CERT-FR
  - ANSSI
  - gestion des vulnérabilités
  - priorisation par le risque
  - CVE
  - KEV
  - maintien en condition de sécurité
source_url: "https://www.cert.cyber.gouv.fr/actualite/CERTFR-2026-ACT-053/"
---

# CERT-FR : des avis triés par le risque, et tout ce qu'ils ne diront plus

## Métadonnées

- **Titre original :** *Evolution des publications vulnérabilités du CERT-FR*.
- **Référence :** CERTFR-2026-ACT-053, bulletin d'actualité.
- **Éditeur :** CERT-FR, le centre de réponse aux incidents de l'ANSSI. Aucun rédacteur n'est nommé.
- **Date :** 17 décembre 2026, version initiale.
- **Source analysée :** PDF original, copie texte de la page relevée le 27 décembre 2026. Les trois graphiques ont été lus sur la page ; les renvois se font aux intertitres, le texte n'étant pas paginé.
- **Nature :** annonce d'un changement de doctrine de publication, avec ses raisons.
- **Méthode de la fiche :** les sections jusqu'aux « Cinq éléments essentiels » restituent le seul bulletin. La dernière le confronte à des sources extérieures et à un relevé des avis publiés avant et après l'annonce.

## Repères pour comprendre le document

Le CERT-FR publie trois sortes de textes sur les vulnérabilités, et l'annonce ne les touche pas de la même façon. Les **avis** relayaient jusqu'ici chaque correctif des produits suivis : ils deviennent sélectifs. Les **alertes** préviennent d'un danger immédiat : elles servent de modèle aux nouveaux avis. Les **bulletins d'actualité** résumaient la semaine : cette synthèse s'arrête.

Le débat de fond porte sur la différence entre **gravité** et **risque**. Une faille très grave sur le papier peut n'être jamais exploitée ; une faille moyenne, exploitée en masse sur un équipement exposé à Internet, est une urgence. Trier par le risque revient à regarder l'exploitation et l'exposition, en plus de la note. Sauf mention contraire, les définitions ci-dessous sont ajoutées pour la lecture.

- **CVE** — identifiant public d'une vulnérabilité (CVE-année-numéro), qui permet à tous de parler de la même faille.
- **CVSS** — note de 0 à 10 qui mesure la gravité technique d'une vulnérabilité, sans dire si elle est exploitée. Le CERT-FR s'en sert pour son critère d'impact.
- **Avis de sécurité** — publication du CERT-FR sur une ou plusieurs vulnérabilités corrigées d'un produit, référencée CERTFR-AAAA-AVI-NNNN.
- **Alerte** — publication destinée, selon le document, à « prévenir de danger immédiat », référencée CERTFR-AAAA-ALE-NNN.
- **Bénéficiaires** — organisations que l'ANSSI accompagne ; leurs équipements pèsent dans le critère d'utilisation.
- **Catalogue de vulnérabilités exploitées** — liste de failles dont l'usage par des attaquants est établi. Le plus connu est le KEV (*Known Exploited Vulnerabilities*) de l'agence américaine CISA.
- **Preuve de concept (PoC)** — code ou démonstration qui montre qu'une faille est exploitable, et qui facilite souvent le travail des attaquants.
- **Analyse de correctif (*patch diffing*)** — comparaison d'un logiciel avant et après sa mise à jour pour retrouver la faille corrigée. Le document y voit une technique ancienne que l'IA fait changer d'échelle.
- **Contournement** — mesure provisoire qui réduit le risque quand le correctif ne peut pas être installé tout de suite.
- **Maintien en condition de sécurité (MCS)** — ensemble des tâches qui gardent un système à jour et protégé dans la durée.

## Résumé exécutif

Le CERT-FR met fin à une pratique de plus de vingt-six ans : signaler systématiquement, dans un avis, chaque correctif de sécurité des produits qu'il suit. À compter du 17 décembre 2026, il ne publie plus d'avis que pour les vulnérabilités présentant un **risque significatif**, évalué selon leur exploitation, leur impact et leur utilisation en France. La synthèse hebdomadaire s'arrête, et les publications de plus de trois ans seront retirées du site.

La raison tient au volume. Les vulnérabilités publiées dans le monde ont **triplé en un an** au troisième trimestre 2026, et les avis du CERT-FR ont suivi : 1 142 en 2025, 1 734 en 2026. Ses lecteurs lui ont dit ne plus pouvoir tout traiter. Dans le même temps, le délai entre un correctif et son exploitation se réduit, ce que le document relie aux progrès de l'intelligence artificielle. Un flux trop abondant et un bulletin en retard d'une semaine ne répondaient plus à ce rythme.

En échange, les avis doivent devenir plus riches et plus vivants : score, première exploitation connue, preuve de concept, contournement, éléments de détection, avec des mises à jour quand la situation évolue. Le document partage aussi les rôles. La gestion des mises à jour incombe aux développeurs et aux administrateurs ; le CERT-FR se concentre sur les **risques majeurs**, qui concernent la chaîne de sécurité.

Pour la veille, la conséquence pratique est simple et facile à manquer : **l'absence d'avis ne signifie plus qu'il n'y a rien à corriger**. Le document l'implique sans l'écrire noir sur blanc. Il laisse aussi dans l'ombre la formule de tri et le sort des failles écartées.

## Thèse principale

Le CERT-FR soutient qu'à partir d'un certain volume, **l'exhaustivité dessert la sécurité** : un lecteur noyé réagit plus tard qu'un lecteur averti de peu de choses, mais des bonnes. Mieux vaut donc trier en amont, selon le risque, et consacrer l'effort ainsi libéré à documenter ce qui reste.

Le texte est une annonce institutionnelle argumentée. Il justifie une décision déjà prise, à partir de chiffres et de retours d'utilisateurs, et prévient qu'elle sera ajustée avec l'expérience.

## Informations et arguments importants

### Le constat : trop de failles, pas assez de temps

Deux tendances anciennes se sont accélérées en 2026 (« Evolution du contexte »).

- **Le nombre de vulnérabilités.** Le document parle d'une progression « exponentielle » depuis le début de 2026, avec trois fois plus de CVE au troisième trimestre qu'un an plus tôt. Son premier graphique, tiré de zerodayclock.com, place l'année 2026 au-dessus de 100 000 CVE dès novembre, contre un peu moins de 50 000 pour toute l'année 2025.
- **Le délai d'exploitation.** Il se réduit entre la publication d'une faille, ou de son correctif, et son utilisation par des attaquants. Le CERT-FR reconnaît que le phénomène est « difficile à quantifier ». Il l'explique surtout par l'IA, qui rend l'analyse des correctifs plus rapide, plus facile et praticable en grand nombre.

L'effet sur ses propres publications se lit dans les deux autres graphiques.

| | 2024 | 2025 | 2026 (au 17 décembre) |
| --- | --- | --- | --- |
| Avis publiés | 1 109 | 1 142 | **1 734** |
| CVE mentionnées dans les avis | 11 445 | 16 196 | **41 321** |

Le nombre d'avis a augmenté de moitié en un an, celui des CVE citées a été multiplié par 2,5. Un avis couvre donc en moyenne 24 CVE en 2026, contre 14 en 2025 : ce sont surtout les avis eux-mêmes qui ont gonflé.

### Trois critères pour décider qu'une faille mérite un avis

Le tri combine trois critères en un score de priorisation (« Priorisation des avis »).

1. **L'exploitation.** C'est le critère qui discrimine le mieux, puisque seule une faible part des failles est exploitée. Il s'appuie sur plusieurs catalogues de vulnérabilités exploitées, sur les avis des éditeurs et sur la surveillance de dépôts de code et de blogs.
2. **L'impact.** Il part du niveau CVSS, de bas à critique. Quand plusieurs failles s'enchaînent, c'est l'effet de toute la chaîne qui compte, ce qui évite de sous-estimer deux failles moyennes redoutables ensemble.
3. **L'utilisation.** Une faille pèse plus lourd si l'équipement est exposé sur Internet ou joue un rôle important dans l'infrastructure. Le CERT-FR l'évalue à partir de statistiques sur l'Internet français et sur les produits des principaux bénéficiaires de l'agence.

Ni les valeurs, ni les pondérations, ni le seuil ne sont donnés. Le document précise qu'ils évolueront.

### Des avis plus complets et mis à jour

Un avis doit répondre à trois questions : suis-je concerné, quel est mon risque, que faire ? (« Contenu et structure des avis »)

- **Identifier :** éditeurs, produits et conditions particulières de vulnérabilité.
- **Évaluer :** impacts, CVSS, première exploitation connue, première publication qui facilite l'exploitation.
- **Réagir :** correctifs, contournement, éléments de détection d'une exploitation ou d'une compromission.

Les avis seront complétés « autant que possible » quand un fait nouveau le justifie : un autre produit touché, une exploitation plus ancienne que prévu, des indicateurs de compromission. Leur version JSON, destinée au traitement automatique, évoluera dans les prochains mois avec des champs dédiés.

### Ce qui disparaît

Deux suppressions figurent en fin de texte (« Autres évolutions »). La synthèse hebdomadaire des vulnérabilités s'arrête, son contenu passant dans les avis ; les bulletins d'actualité porteront sur le CERT-FR et la menace. Les avis, alertes et bulletins de **plus de trois ans** seront supprimés du site, pour en « fluidifier la génération et la consultation ».

## Points particulièrement intéressants pour la veille

- **Le silence change de sens.** Le document recentre les avis sur les vulnérabilités « les plus à risque ». *Inférence pour la veille :* une procédure du type « pas d'avis du CERT-FR, donc rien à faire » devient dangereuse. Il faut une source éditeur pour chaque produit de l'inventaire.
- **Un avis vaut désormais une présélection.** Il signale une faille que l'agence juge exploitée, exposée ou grave. *Inférence pour la veille :* un avis sur un produit présent dans le parc se qualifie le jour même, et non lors de la revue de la semaine.
- **La date de parution ne suffit plus.** Un avis peut changer de gravité après coup. *Inférence pour la veille :* il faut suivre les révisions, surtout dans les outils qui ne lisent que les nouveautés d'un flux.
- **Le critère d'utilisation est national.** Il reflète l'Internet français et les grands bénéficiaires de l'ANSSI. *Inférence pour la veille :* un logiciel de niche ou une application interne peut rester sans avis alors qu'il est critique pour une organisation donnée.
- **Les archives deviennent périssables.** *Inférence pour la veille :* un avis cité dans une décision, un audit ou une analyse doit être copié, car son lien peut cesser de fonctionner au bout de trois ans.

## Faits, opinions et interprétations

### Faits rapportés par la source

Le CERT-FR suit **plus de 600 produits** de **plus de 120 éditeurs** et relayait chacun de leurs correctifs. Il a publié **1 734 avis** en 2026 au moment de l'annonce, contre 1 142 en 2025, et cité 41 321 CVE contre 16 196. Il rapporte un triplement des CVE publiées au troisième trimestre 2026 par rapport à celui de 2025, et des retours de « plusieurs bénéficiaires » jugeant le flux trop abondant. Il annonce des mesures applicables progressivement à partir du 17 décembre 2026.

### Opinions ou positions de l'auteur

Le CERT-FR juge que la priorisation et le suivi du risque sont « plus nécessaires que jamais » et que son principe historique « rencontre ses limites ». Il considère la gestion des mises à jour comme la responsabilité des développeurs et des administrateurs, et se place du côté de la chaîne de sécurité. Il attribue la réduction du délai d'exploitation « en particulier » à l'intelligence artificielle, sans donnée à l'appui.

### Interprétations et inférences

Le document présente le tri comme un service rendu au lecteur. Pour la présente analyse, il s'agit aussi d'un **transfert de charge** : ce que le CERT-FR ne relaie plus, chaque organisation doit le suivre elle-même. Celles qui disposent d'un inventaire et d'outils y gagneront en clarté. Celles qui utilisaient les avis comme liste de correctifs, souvent les plus petites, perdent un filet. Le texte ne traite pas ce cas.

## Limites et points à vérifier

1. **Une formule de tri non publiée.** Les trois critères sont nommés, pas leur poids ni le seuil. Un lecteur ne peut pas savoir si une faille a été évaluée puis écartée, ou simplement pas encore vue.
2. **Aucune liste des failles écartées.** Le document ne prévoit ni liste minimale ni mention des correctifs non retenus. Un index sans analyse aurait gardé la trace du reste sans noyer les lecteurs.
3. **Une couverture annoncée comme variable.** Le CERT-FR prévient que la complétude des avis dépendra de la « densité de l'actualité ». C'est honnête, mais cela signifie que la couverture peut baisser les semaines les plus chargées, quand le besoin est le plus fort.
4. **Un délai d'exploitation non chiffré.** L'argument central de l'urgence repose sur une tendance que le document dit lui-même difficile à mesurer.
5. **Un décompte de CVE peu défini.** Le graphique ne précise pas si une CVE reprise dans plusieurs avis est comptée une ou plusieurs fois, ce qui compte pour les noyaux Linux, corrigés distribution par distribution.
6. **Une suppression d'archives peu justifiée.** Accélérer un site web est un motif mince pour effacer des références citées dans des rapports, des audits et des travaux de recherche. Aucune archive de remplacement n'est mentionnée.
7. **Peu de repères pour la transition.** Aucun calendrier détaillé, aucune consigne aux organisations dont les procédures ou les outils reposent sur l'ancien flux.

## Sources et références mentionnées

Le bulletin ne comporte pas de bibliographie. Il cite une seule source extérieure, zerodayclock.com, pour l'évolution du nombre de CVE ; les deux autres graphiques viennent de ses propres publications. Il s'appuie sur le standard CVSS et évoque sans les nommer « plusieurs catalogues de vulnérabilités connues pour être exploitées ». Les retours des bénéficiaires, qui motivent une partie de la décision, sont mentionnés sans nombre ni méthode.

## Cinq éléments essentiels à retenir

1. Depuis le 17 décembre 2026, le CERT-FR ne publie d'avis que pour les vulnérabilités à **risque significatif** ; il ne relaie plus tous les correctifs.
2. Le tri combine **exploitation, impact et utilisation en France**, selon une formule qui n'est pas publiée.
3. Les avis gagnent en contenu et seront **mis à jour** quand la situation change : il faut suivre leurs révisions.
4. La **synthèse hebdomadaire s'arrête** et les publications de plus de trois ans seront retirées du site.
5. La couverture complète des correctifs revient aux organisations, à partir de leur **inventaire** et des avis des **éditeurs**.

## État de l'art et regards extérieurs

Recherches effectuées le 2026-12-27. Les constats ci-dessous ne modifient pas les sections précédentes, fondées sur le seul bulletin.

### Travaux de référence

- **Le NIST a ouvert la voie en avril.** Depuis le 15 avril 2026, la base américaine NVD n'enrichit plus en priorité que trois catégories de CVE : celles du catalogue KEV, celles des logiciels utilisés par l'administration fédérale et celles des logiciels critiques. Les autres restent listées, avec la mention « priorité la plus basse ». Le NIST invoque une hausse de 263 % des soumissions entre 2020 et 2025 ([NIST](https://www.nist.gov/news-events/news/2026/04/nist-updates-nvd-operations-address-record-cve-growth), 15 avril 2026). La différence avec le CERT-FR est nette : au NVD, une faille non prioritaire **reste visible**.
- **La CISA a formalisé la logique en juin.** Sa directive BOD 26-04 fonde les délais de correction sur quatre questions : l'actif est-il exposé, la faille est-elle au KEV, l'attaque est-elle automatisable, le contrôle obtenu est-il total ? Le cas le plus grave impose trois jours, avec une recherche de compromission ([CISA](https://www.cisa.gov/news-events/directives/bod-26-04-prioritizing-security-updates-based-risk), 10 juin 2026). Les critères du CERT-FR s'en rapprochent, mais la directive publie sa grille et y attache des échéances.
- **La CISA a aussi arrêté son bulletin hebdomadaire**, le 28 septembre 2026, en renvoyant vers le KEV, ses alertes et les avis des éditeurs ([CISA](https://content.govdelivery.com/accounts/USDHSCISA/bulletins/42b055b), 16 septembre 2026). Le CERT-FR suit le même chemin trois mois plus tard.

### Compléments sur le sujet

Le bulletin annonce une intention. Dix jours après, les avis eux-mêmes permettent d'en mesurer l'effet, et d'autres sources éclairent ses deux arguments, le volume et la vitesse.

- **Le flux a été divisé par cinq.** Un relevé des avis dans leur version JSON, fait pour cette analyse, donne une dizaine d'avis par jour ouvré du 19 novembre au 11 décembre, puis environ deux du 14 au 24 décembre. La baisse commence trois jours avant l'annonce, et la période des fêtes peut l'accentuer. L'écart est plus spectaculaire en nombre de failles : les 168 avis de la première période citaient environ **11 600 CVE différentes**, les 17 de la seconde en citent **26**. Cette masse venait de quelques avis très volumineux : l'un d'eux citait plus de 4 000 CVE, alors que la moitié en citaient cinq ou moins.
- **Le contenu suit, avec des trous.** Sur les neuf avis parus depuis le 18 décembre, tous affichent un score CVSS et huit signalent une exploitation ou la publication de détails qui la facilitent, avec un niveau de confiance. L'avis sur [Evidian Web Access Manager](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1751/) (23 décembre) indique même une exploitation connue du CERT-FR lui-même. Le passage de relais avec le bulletin est moins net : le [dernier numéro hebdomadaire](https://www.cert.cyber.gouv.fr/actualite/CERTFR-2026-ACT-052/) (14 décembre) classait comme exploitée la faille CVE-2026-126124 d'Ivanti Virtual Traffic Manager, mais l'[avis correspondant](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1704/), révisé le 23 décembre, ne le mentionne pas.
- **Les mises à jour passent inaperçues dans le flux RSS.** L'[avis VMware](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1622/) du 25 novembre a reçu le 16 décembre une information d'exploitation. Dans le flux, il garde son titre et sa date d'origine. Un lecteur qui trie par date ne le verra pas remonter, alors que la mise à jour est l'un des trois axes de la réforme.
- **L'exploitation augmente moins vite que les publications.** VulnCheck compte environ 1,4 % de failles exploitées parmi les CVE du premier semestre 2026, contre 2,7 % fin 2023, et environ 200 failles exploitées dans le mois suivant leur publication, comme en 2024 et 2025 ([VulnCheck](https://www.vulncheck.com/blog/state-of-exploitation-1h-2026), 28 juillet 2026). C'est le meilleur argument en faveur du tri : la charge utile n'a pas triplé, seul le bruit autour d'elle l'a fait.
- **L'analyse de correctifs par l'IA est documentée.** Le 16 novembre, Google a décrit un système découvert sur le serveur d'un attaquant, qui comparait en continu les versions d'applications web avant et après correctif, rédigeait des exploits et les lançait sans intervention humaine ([GTIG](https://cloud.google.com/blog/topics/threat-intelligence/agentic-threat-activity-crosses-a-significant-threshold), 16 novembre 2026). Le CERT-FR n'avance pas de preuve ; celle-ci va dans son sens. Le sujet est développé dans l'analyse [« Google : ARTEX et les cadres offensifs agentiques »](https://disruptive-intelligence.github.io/analyses/google-artex-et-les-cadres-offensifs-agentiques-quand-l-intrusion-passe-a-la-vitesse-machine/).

### Vérification des affirmations de la source

| Affirmation du document | Verdict | Source de la vérification |
| --- | --- | --- |
| Trois fois plus de CVE au T3 2026 qu'au T3 2025 | **Confirmé** : 37 712 contre 12 207, soit 3,1 fois plus | [API du NVD](https://nvd.nist.gov/developers/vulnerabilities), interrogée le 27 décembre 2026 |
| Progression « exponentielle » depuis début 2026 | **Nuancé** : forte accélération au second semestre ; une partie vient de l'attribution automatique de CVE, notamment pour le noyau Linux (environ 5 000 de janvier à août) | [SecurityWeek, d'après Google](https://www.securityweek.com/google-ai-is-changing-the-pace-and-profile-of-vulnerability-discovery/), 30 septembre 2026 |
| Le délai avant exploitation se réduit | **Confirmé en tendance** : médiane de 120 jours en 2025, 80 jours au premier semestre 2026 | [VulnCheck](https://www.vulncheck.com/blog/state-of-exploitation-1h-2026), 28 juillet 2026 |
| L'IA explique en particulier cette réduction | **Plausible, non mesuré** : des cas sont documentés, mais Google parle seulement d'une possibilité | [CSO](https://www.csoonline.com/article/4230247/ai-accelerates-n-day-attacks-as-flaw-disclosures-and-exploits-double.html), 6 octobre 2026 |
| Seule une faible part des failles est exploitée | **Confirmé** : de 0,23 % (Google) à 1,4 % (VulnCheck), selon la méthode | [SecurityWeek](https://www.securityweek.com/google-ai-is-changing-the-pace-and-profile-of-vulnerability-discovery/) ; [VulnCheck](https://www.vulncheck.com/blog/state-of-exploitation-1h-2026) |
| Les avis reprennent ce que disait le bulletin hebdomadaire | **Nuancé** : vrai pour la plupart des failles exploitées du dernier numéro, pas pour Ivanti Virtual Traffic Manager | [Bulletin ACT-052](https://www.cert.cyber.gouv.fr/actualite/CERTFR-2026-ACT-052/) ; [avis AVI-1704](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1704/) |
| Les publications de plus de trois ans seront supprimées | **Pas encore appliqué** : des textes de 2014, 2021 et 2022 étaient en ligne le 27 décembre | [Bulletin de 2014](https://www.cert.cyber.gouv.fr/actualite/CERTFR-2014-ACT-004/) |

### Contrepoints et critiques

- **Attendre l'exploitation, c'est parfois attendre trop.** Au premier semestre 2026, 23 % des failles exploitées suivies par VulnCheck l'étaient déjà le jour de leur publication, ou avant ([VulnCheck](https://www.vulncheck.com/blog/state-of-exploitation-1h-2026)). Un tri qui donne beaucoup de poids à l'exploitation constatée repère bien ces failles-là. Il protège moins contre celles qui seront exploitées dans les jours suivants, d'où l'importance des deux autres critères, dont le poids reste inconnu.
- **Le CERT-EU insiste sur la prévention.** Il cite une estimation de Google selon laquelle l'exploitation précède en moyenne le correctif de sept jours, et recommande de réduire la surface exposée, de renforcer la détection et de prévoir des mesures compensatoires ([CERT-EU](https://cert.europa.eu/blog/ai-vulnerability-discovery-defenders-must-adapt), 21 avril 2026). Cette moyenne et la médiane de 80 jours de VulnCheck ne mesurent pas la même chose : les délais d'exploitation dépendent beaucoup de la méthode.
- **Un tri national ne remplace pas un tri local.** Trois jours avant l'annonce, le bulletin hebdomadaire rappelait encore que « toutes les vulnérabilités évoquées dans les avis » devaient être prises en compte ([CERT-FR](https://www.cert.cyber.gouv.fr/actualite/CERTFR-2026-ACT-052/), 14 décembre 2026). La nouvelle doctrine allège cette liste, mais seul l'inventaire d'une organisation dit ce qui est exposé et critique chez elle.

### Cadre juridique et éthique

- **Loi Résilience (transposition de NIS 2).** La loi n° 2026-1234 du 23 décembre 2026 étend les obligations de cybersécurité à près de 15 000 entités ; leur détail dépend de décrets et d'un référentiel de l'ANSSI ([cabinet HLC](https://www.hlc.com/fr/publications/loi-resilience-ce-que-la-transposition-de-nis2-change-pour-15-000-entites), décembre 2026). Le calendrier est délicat : l'agence réduit son relais systématique au moment où des milliers d'organisations nouvelles doivent structurer leur gestion des risques.
- **Règlement européen sur la cyberrésilience (CRA).** Depuis le 11 septembre 2026, les fabricants doivent notifier les vulnérabilités activement exploitées de leurs produits : alerte sous 24 heures, notification complète sous 72 heures, rapport final au plus tard 14 jours après la mise à disposition d'une correction ([Commission européenne](https://digital-strategy.ec.europa.eu/en/policies/cra-reporting)). Ces notifications passent par une plateforme de l'ENISA. Elles pourraient, à terme, nourrir le critère d'exploitation des centres nationaux.

### Pour aller plus loin

- [CERT-FR — « Evolution des publications vulnérabilités du CERT-FR »](https://www.cert.cyber.gouv.fr/actualite/CERTFR-2026-ACT-053/) — le bulletin analysé et ses trois graphiques.
- [CISA — directive BOD 26-04](https://www.cisa.gov/news-events/directives/bod-26-04-prioritizing-security-updates-based-risk) — une grille de priorité publique, réutilisable hors des États-Unis.
- [VulnCheck — « State of Exploitation 1H-2026 »](https://www.vulncheck.com/blog/state-of-exploitation-1h-2026) — les chiffres de l'exploitation réelle, avec leur méthode.
- [CERT-EU — « AI is changing the economics of vulnerability discovery »](https://cert.europa.eu/blog/ai-vulnerability-discovery-defenders-must-adapt) — ce que l'accélération change pour la défense, en huit actions.
- [Veille vulnérabilités du portail](https://disruptive-intelligence.github.io/veille/ressources/vulnerabilites/) — alertes, avis du CERT-FR avec leur état d'exploitation, KEV et autres flux, relus plusieurs fois par jour.
