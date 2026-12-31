---
title: Chapitre 30 — KYC, KYB et fraude à l'identité
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Due diligence.md
note: Due diligence
up:
- - Due diligence
  - ../index.md
- - Partie VI — Tiers, conformité opérationnelle et spécialisations
  - index.md
---

**Objectifs.** Distinguer identification et vérification ; conduire une vigilance à l'égard d'un client personne physique ou personne morale ; comprendre l'apport de l'identité numérique et du portefeuille européen ; appliquer une vigilance renforcée ; reconnaître les principales fraudes à l'identité (faux documents, identités synthétiques, hypertrucages, fraude au faux fournisseur) et les contrôles qui les déjouent ; organiser la revue périodique et les réexamens déclenchés par un événement.

**Prérequis.** Chapitres 3, 19 à 21.

> 📌 **Cas, livrable, erreur, limite.** *Cas* : le dossier KYB de Caspian Gate exigé par la banque de Vercors, et une tentative de fraude au faux fournisseur. *Livrable* : un dossier KYB et une procédure de vérification des changements de coordonnées bancaires. *Erreur fréquente* : se contenter d'une copie de pièce d'identité. *Limite* : les contrôles d'identité à distance peuvent être contournés par des attaques sophistiquées.

## 30.1 Identifier et vérifier

**Identifier**, c'est recueillir les informations sur l'identité du client : nom, date et lieu de naissance, adresse pour une personne physique ; dénomination, forme, numéro d'immatriculation, siège, représentants, bénéficiaires effectifs pour une personne morale.

**Vérifier**, c'est s'assurer que ces informations sont **exactes** et qu'elles correspondent bien à la personne qui se présente, à l'aide de documents, de données ou de moyens fiables et indépendants.

**La vigilance à l'égard de la clientèle** comprend en outre la compréhension de l'**objet et de la nature** de la relation (pourquoi ce client, quelles opérations attendues, quels montants, quels pays) et une **vigilance constante** pendant toute la relation, pour détecter les opérations incohérentes avec ce profil.

Ces obligations s'imposent aux professionnels assujettis à la lutte anti-blanchiment (chapitre 3). Les entreprises non assujetties appliquent souvent une démarche comparable pour leurs clients et partenaires à risque, au titre de Sapin II ou des sanctions, et la subissent de la part de leurs banques.

## 30.2 L'identité numérique

**Le cadre européen.** Le règlement eIDAS 2 impose à chaque État membre de proposer au moins un **portefeuille européen d'identité numérique** : une application qui permet de prouver son identité et de partager des attributs vérifiés (âge, qualification, adresse) sans transmettre l'intégralité d'un document. Les secteurs réglementés, dont la banque, devront ensuite accepter ce portefeuille pour l'authentification.

> 🗓 **Vérifié le 31/12/2026** — L'échéance légale pour la mise à disposition d'au moins un portefeuille par État membre est fixée au 24 décembre 2026 ; la Commission européenne avait indiqué que tous les pays ne seraient pas prêts avec un portefeuille complet. L'échéance est passée ; l'état du déploiement se vérifie pays par pays. L'acceptation par les secteurs réglementés est attendue environ un an plus tard. En France, l'application France Identité, déjà en service, est appelée à évoluer vers le portefeuille européen.

**La vérification d'identité à distance.** En France, l'ANSSI a défini un référentiel pour les **prestataires de vérification d'identité à distance**, qui certifie les solutions capables de vérifier qu'une personne présentant un document à distance est bien son titulaire légitime.

**Ce que l'identité numérique change pour l'analyste** : une vérification plus fiable des personnes physiques, à condition de connaître le niveau de garantie de la solution utilisée ; elle ne dit rien, en revanche, des **bénéficiaires effectifs**, de l'**origine des fonds** ou de la **cohérence** de la relation.

## 30.3 La connaissance de l'entreprise cliente (KYB)

Pour une personne morale, la vigilance porte sur :

| Élément | Méthode (chapitres de référence) |
|---|---|
| Existence et identité | Registres, identifiants, VIES, LEI (chapitre 19) |
| Représentants et pouvoirs | Registres, statuts, délégations (chapitre 20) |
| Bénéficiaires effectifs | Remontée de la chaîne, registres, déclarations (chapitre 20) |
| Filtrage | Entité, dirigeants, actionnaires, bénéficiaires (chapitre 21) |
| Activité réelle | Substance, cohérence avec l'objet de la relation (chapitre 19) |
| Flux attendus | Volumes, pays, devises, contreparties, modes de paiement |
| Origine des fonds | Pour les relations à risque : d'où vient l'argent qui servira à payer ? |

## 30.4 La vigilance renforcée

La vigilance renforcée s'applique aux situations à risque élevé (chapitre 3) : personnes politiquement exposées, pays tiers à haut risque, structures complexes, opérations inhabituelles. Elle comporte :

- des informations supplémentaires sur le client et ses bénéficiaires effectifs ;
- la justification de l'**origine des fonds** (d'où vient l'argent utilisé dans la relation) et, pour les personnes physiques à risque, de l'**origine du patrimoine** (comment la personne a constitué sa fortune) ;
- l'**approbation** de l'entrée en relation par un niveau hiérarchique élevé ;
- un **suivi renforcé** des opérations.

## 30.5 La fraude à l'identité et la fraude au paiement

| Fraude | Mécanisme | Contrôles efficaces |
|---|---|---|
| **Faux documents** | Falsification d'un vrai document, contrefaçon complète, document volé ou perdu utilisé par un tiers | Lecture de la puce électronique des titres d'identité récents ; vérification des éléments de sécurité ; consultation des bases de documents perdus ou volés lorsque c'est possible |
| **Identités synthétiques** | Combinaison d'éléments réels et fictifs pour créer une personne qui n'existe pas | Cohérence des données entre sources ; historique ; vérification par des sources indépendantes |
| **Hypertrucages** (*deepfakes*) et attaques par injection | Vidéo ou voix générée par IA ; injection d'un flux vidéo falsifié à la place de la caméra lors d'un contrôle à distance | Solutions certifiées de détection du vivant et de détection d'injection ; double canal ; vérifications hors ligne pour les cas sensibles |
| **Fraude au président** | Un faux dirigeant demande un virement urgent et confidentiel | Procédure écrite : aucun virement hors circuit ; rappel sur un numéro connu |
| **Fraude au faux fournisseur** | Un fraudeur se fait passer pour un fournisseur et demande un changement de coordonnées bancaires | Vérification par rappel sur un numéro déjà connu, jamais celui du message ; contrôle de concordance entre le nom du bénéficiaire et le compte |
| **Comptes de passage** (« mules ») | Comptes de personnes réelles utilisés pour faire transiter des fonds | Cohérence entre client, payeur, bénéficiaire et pays (chapitre 3) |

> 🗓 **Point durable.** Dans l'Union, le règlement sur les virements instantanés a rendu obligatoire, depuis octobre 2025, la **vérification du bénéficiaire** : avant un virement, la banque du payeur indique si le nom saisi correspond au titulaire du compte. C'est un contrôle utile contre la fraude au faux fournisseur, à condition que les équipes ne passent pas outre un avertissement de non-concordance.

> ⚠️ **Erreur fréquente.** Se contenter d'une **copie** de pièce d'identité, ou d'un selfie, comme preuve. Une copie se falsifie facilement, et une vidéo peut être générée. La vérification exige un moyen fiable, proportionné au risque.

## 30.6 La revue périodique et les réexamens déclenchés

Le dossier KYC ou KYB n'est pas figé. Il est **réexaminé** :

- **périodiquement**, selon le niveau de risque (par exemple chaque année pour un risque élevé, tous les trois ans pour un risque faible) ;
- **à l'occasion d'événements** : changement d'actionnaire ou de dirigeant, nouvelle inscription sur une liste, opération inhabituelle, information défavorable, changement de coordonnées bancaires (chapitre 12).

Avec l'application de l'AMLR en juillet 2027 (chapitre 3), les exigences de vigilance seront harmonisées dans l'Union ; les normes techniques de l'AMLA en préciseront le contenu.

## Le fil rouge

> 🧵 **Fil rouge — lundi 22 février 2027.** Deux épisodes la même semaine.
>
> **Le dossier KYB de Caspian Gate.** La banque de Vercors refuse d'accepter tout nouveau paiement de Caspian Gate ou de Silk Meridian sans dossier complet : bénéficiaires effectifs avec justificatifs, origine des fonds de l'avance de 180 000 dollars, contrats avec les clients finaux. Caspian Gate fournit les passeports de ses deux actionnaires, mais rien sur Silk Meridian, qu'elle présente comme « un partenaire financier ». Léa note que la condition de la banque rejoint les conclusions d'Altaris (chapitre 33).
>
> **La fraude au faux fournisseur.** Le service comptable de Vercors reçoit un courriel, apparemment du directeur financier d'un fournisseur italien, annonçant un changement de banque. Un appel suit, avec une voix qui ressemble à celle du directeur. La comptable applique la procédure : rappel sur le numéro figurant dans le dossier fournisseur. Le vrai directeur financier n'est au courant de rien. Par ailleurs, lors du test de virement, la banque avait signalé que le nom du titulaire du nouveau compte ne correspondait pas à celui du fournisseur. Hélène Marchetti demande à Léa d'intégrer l'incident dans la formation des équipes : « La voix était probablement générée. La procédure, elle, a fonctionné. »

## Erreurs fréquentes et faux sentiments de sécurité

| Erreur | Correction |
|---|---|
| Confondre identification et vérification | Vérifier par un moyen fiable et indépendant |
| Croire qu'une identité numérique règle tout | Elle ne dit rien des bénéficiaires effectifs ni de l'origine des fonds |
| Accepter un changement de coordonnées bancaires sur la foi d'un courriel ou d'un appel | Rappeler sur un numéro déjà connu |
| Passer outre un avertissement de non-concordance du bénéficiaire | Le traiter comme une alerte bloquante |
| Figer le dossier KYC après l'entrée en relation | Organiser la revue périodique et les réexamens déclenchés |

## Bonnes pratiques

- ✅ **P0** — Écrire et appliquer une procédure de vérification de tout changement de coordonnées bancaires, par rappel sur un numéro déjà connu.
- ✅ **P0** — Pour les relations à risque, exiger l'origine des fonds et la cohérence entre client, payeur et bénéficiaire.
- ✅ **P1** — Utiliser des solutions de vérification d'identité à distance certifiées, et connaître leur niveau de garantie.
- ✅ **P1** — Former les équipes aux fraudes utilisant des contenus générés par IA.
- ✅ **P2** — Préparer l'intégration du portefeuille européen d'identité numérique.

## Limites

Aucun contrôle d'identité n'est infaillible : les attaques par hypertrucage et par injection progressent, et une identité réelle peut être utilisée par un prête-nom consentant. La vigilance repose donc sur la **combinaison** des contrôles (identité, cohérence, origine des fonds, comportement) et sur la vigilance constante.

## Exercice guidé

> 📝 **Exercice.** Un nouveau client, société de négoce récemment créée, envoie par courriel la copie du passeport de son gérant, un extrait de registre et demande à payer une première commande de 400 000 € depuis le compte d'une autre société, « pour des raisons de trésorerie du groupe ». Proposez les vérifications.

**Corrigé.**

- Vérifier l'**identité** du gérant par un moyen fiable (pas une simple copie), et l'existence et la substance de la société (registre, VIES, adresse, activité).
- Identifier les **bénéficiaires effectifs** et les filtrer, ainsi que la société payeuse.
- Exiger la **justification du lien** entre la société cliente et la société payeuse, et l'**origine des fonds**.
- Comparer la commande au profil attendu (volume, produits, pays de livraison) ; vérifier les risques de sanctions selon les produits et la destination (chapitre 33).
- À défaut de justification, refuser le paiement par un tiers et exiger un paiement depuis le compte du client.

## Synthèse

- **Identifier** n'est pas **vérifier** ; la vigilance inclut l'objet de la relation et le suivi constant.
- L'**identité numérique** (portefeuille européen, vérification à distance certifiée) renforce la vérification des personnes, sans remplacer le reste.
- Le **KYB** examine existence, représentants, bénéficiaires, filtrage, substance, flux et origine des fonds.
- La **fraude à l'identité** et la **fraude au paiement** utilisent de plus en plus l'IA ; les procédures simples (rappel, vérification du bénéficiaire) restent les plus efficaces.
- Le dossier se **réexamine** périodiquement et à chaque événement.

## Auto-évaluation

1. Quelle différence entre identifier et vérifier ?
2. Que ne permet pas de savoir une identité numérique fiable ?
3. Qu'est-ce qu'une attaque par injection ?
4. Quelle procédure protège contre la fraude au faux fournisseur ?
5. Qu'apporte la vérification du bénéficiaire prévue par le règlement sur les virements instantanés ?

*Réponses : (1) identifier, c'est recueillir l'identité ; vérifier, c'est s'assurer de son exactitude par un moyen fiable ; (2) les bénéficiaires effectifs, l'origine des fonds, la cohérence de la relation ; (3) le remplacement du flux de la caméra par une vidéo falsifiée lors d'un contrôle à distance ; (4) le rappel sur un numéro déjà connu avant tout changement de coordonnées bancaires ; (5) un contrôle de concordance entre le nom saisi et le titulaire du compte avant le virement.*

---
