---
title: Chapitre 32 — Extorsion, rançon et arbitrages stratégiques
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - Partie VI — Éradication, reconstruction et reprise
  - index.md
---

## 32.1 Le paysage de l'extorsion en 2025-2026

L'extorsion cyber a considérablement évolué. La **simple extorsion** (chiffrement seul) est devenue rare — la plupart des victimes qui ont de bonnes sauvegardes refusent de payer. La **double extorsion** (chiffrement + menace de publication des données exfiltrées) est le standard depuis 2020 — même si la victime peut restaurer ses systèmes, la menace de publication de données sensibles crée une pression supplémentaire. La **triple extorsion** (chiffrement + publication + pression directe sur les clients, employés, ou partenaires de la victime) se développe — certains groupes contactent directement les clients de la victime pour les informer de la fuite, ou menacent les employés individuellement. Certains groupes abandonnent le chiffrement et ne pratiquent que l'exfiltration avec menace de publication (**pure data extortion**) — ce modèle nécessite moins de compétences techniques et génère des revenus significatifs.

La tendance est nette du côté des victimes : elles paient de moins en moins. Au troisième trimestre 2026, **près de 80 %** des incidents suivis par la société Coveware se sont conclus sans paiement[^c32-cov]. Le même rapport s'appuie sur la fuite des échanges internes d'un groupe d'extorsion, et il éclaire un point sur lequel on ne pouvait jusqu'ici que spéculer : la promesse d'effacer les données ne peut pas être vérifiée, et la revente ou une nouvelle demande restent possibles après le paiement.

## 32.2 Payer ou ne pas payer : les arguments

**Arguments pour ne pas payer :** position de principe (ne pas financer le crime), pas de garantie que le déchiffreur fonctionnera, pas de garantie que les données ne seront pas publiées (les attaquants mentent), signal envoyé que l'organisation est une « bonne payeuse » (risque de reciblage), risque de sanctions OFAC/UE (si l'opérateur est sanctionné), et positionnement éthique (l'ANSSI et les autorités françaises recommandent de ne pas payer).

**Arguments pour payer :** quand les sauvegardes sont détruites et que l'activité ne peut pas reprendre autrement (survie de l'entreprise en jeu), quand des vies sont en danger (hôpital sans accès aux dossiers patients), quand le coût de la non-reprise dépasse significativement le montant de la rançon. Payer n'est pas interdit en soi en France, où les autorités recommandent de ne pas le faire ; les régimes de sanctions et les règles sur le financement du terrorisme s'appliquent en revanche. Et c'est une décision stratégique avec des implications juridiques, éthiques et réputationnelles.

La discussion devient plus claire quand on sépare deux choses que l'attaquant vend ensemble. Paye-t-on pour un **outil de déchiffrement** ? Il peut être lent, incomplet ou défectueux, et une restauration depuis des sauvegardes va souvent plus vite. Paye-t-on pour un **silence** ? Rien ne le garantit, et les obligations de notification demeurent entières : les données sont sorties, que l'attaquant les publie ou non.

Un dernier point est souvent perdu de vue dans l'urgence : **payer ne supprime pas l'accès**. L'attaquant est toujours dans le réseau, et l'éviction reste entièrement à faire. Quant à la décision, elle revient à la direction, par écrit, avec son conseil juridique. Ce n'est ni au RSSI ni au prestataire de la prendre.

| Question | Si la réponse est… |
|---|---|
| Peut-on restaurer ? | Oui : l'intérêt du paiement s'effondre |
| Des vies ou la survie de l'organisation sont-elles en jeu ? | Oui : la direction doit être conseillée, vite |
| Paye-t-on pour un outil de déchiffrement ? | Il peut être lent, incomplet ou défectueux |
| Paye-t-on pour le silence ? | Rien ne le garantit, les obligations de notification demeurent |
| Le groupe est-il sous sanctions ? | Le paiement peut être une infraction |
| Que dit l'assurance ? | Clause, accord préalable, plainte sous 72 h |

## 32.3 Si la décision est de payer

Si la direction décide malgré tout de payer, l'opération se conduit avec la même rigueur que le reste de la réponse. Les enquêteurs et l'assureur sont prévenus **avant** tout échange. On engage ensuite un négociateur spécialisé : certains PRIS ou courtiers offrent ce service, et la négociation est un métier, pas une improvisation.

Un juriste vérifie les listes de sanctions américaines (OFAC) et européennes, car payer une entité sanctionnée expose à des sanctions pénales. Vient ensuite la négociation du montant ; la première somme annoncée est rarement la dernière. Avant tout versement, on exige des preuves : quelques fichiers déchiffrés et une liste des données volées. L'outil reçu se teste enfin sur des **copies**, dans un environnement isolé, car il a été écrit par des gens dont ce n'est pas le métier de réparer.

Tout est conservé pour l'assureur : échanges, adresses de portefeuille, montants. Encore faut-il que la police couvre la rançon, ce qui n'est pas toujours le cas, et que la plainte ait été déposée dans les 72 heures, condition posée par la loi LOPMI de 2023.

Personne en interne n'écrit à l'attaquant, même pour « gagner du temps ». Le moindre message lui apprend quelque chose : le nom de la personne qui gère, l'heure à laquelle elle se connecte, le degré de panique.

Même sans intention de payer, le site de négociation donne des informations utiles : volume annoncé, échantillons, compte à rebours. Seuls le prestataire ou les enquêteurs s'y connectent, depuis un poste prévu pour cela.

## 32.4 Gestion de la publication des données

Si la décision est de ne pas payer (ou si l'attaquant publie malgré le paiement), la publication des données sur le leak site est quasi certaine. L'organisation doit anticiper : monitoring du leak site pour détecter la publication dès qu'elle survient, communication proactive vers les personnes concernées (RGPD — notification aux personnes dont les données sont publiées), communication publique préparée (communiqué de presse factuel, validé juridiquement), et analyse des données publiées (quelles données exactement ? le volume correspond-il à l'exfiltration estimée ? y a-t-il des données de tiers ?).

Deux précautions s'ajoutent. D'abord, télécharger soi-même des données volées peut poser un problème de droit et de sécurité : la récupération et l'analyse se font dans un cadre validé par le juridique, en général par le prestataire. Ensuite, il faut lire ces fichiers avec les yeux d'un autre attaquant. Ils contiennent peut-être des mots de passe, des clés, des schémas réseau ou des contrats de maintenance ; tout secret publié doit être **changé**, sinon la publication prépare l'incident suivant.

La notification à la CNIL est complétée si l'analyse montre que le volume ou la nature des données diffère de ce qui avait été déclaré.

## 32.5 Fil rouge — BLACKTIDE : la rançon

> **🔍 BLACKTIDE — Épisode 32**
>
> PhantomCrypt demande 4,2 M€ en Bitcoin, avec un compte à rebours de 10 jours sur le portail de négociation. Le portail est professionnel : chat en direct, FAQ, démo de déchiffrement sur 3 fichiers gratuits.
>
> L'analyse de la direction : les sauvegardes offline (bandes) sont intactes — la production peut reprendre avec 6 jours de perte. Les données R&D exfiltrées (310 Go) seront publiées que la rançon soit payée ou non (pas de garantie de suppression). Les données RH (70 Go) seront publiées aussi. Le coût de la non-reprise est limité (les sauvegardes fonctionnent). Le coût réputationnel de la publication est réel mais gérable.
>
> **Décision : ne pas payer.** Documentée, signée par le CEO. Motifs : sauvegardes exploitables, pas de garantie sur les données, refus éthique de financer le crime. La rançon n'est pas couverte par l'assurance (exclusion contractuelle).
>
> J+11, à la fin du compte à rebours : PhantomCrypt publie les données sur son leak site. Le DPO notifie les 8 000 employés dont les données RH sont concernées. L'image de marque est impactée — 3 articles dans la presse spécialisée, 1 article dans un quotidien national. Le cours de bourse d'Arvantis baisse de 2,3 % avant de se stabiliser.

[^c32-cov]: Coveware, [The Silent Ransom Group leak shows why paying for silence fails](https://coveware.com/2026/10/the-silent-ransom-group-leak-shows-why-paying-for-silence-fails/), 28 octobre 2026. Échantillon : les dossiers traités par cette société.

---
