---
title: 'Chapitre 33 — Cas complet : wargame de crise ransomware avec cellule de crise exécutive'
source: Cyber/01 CTI & renseignement/Méthodes d'analyse/Red teaming analytique.md
note: Red teaming analytique
up:
- - Red teaming analytique
  - ../index.md
- - Partie VII — Études de cas et synthèse (ch.32-34)
  - index.md
---

## Synopsis

**Modalité activée :** wargame (Partie IV Ch.17-18).

Format « prêt à jouer » : scénario complet, tous les injects, branches conditionnelles, fiches de rôle Red/Blue/White, guide de facilitation.

**Le scénario :** un opérateur RaaS (profil LockBit/BlackBasta) compromet Hélio via un infostealer acheté à un IAB sur Exploit.in. Accès initial à J-42. L'attaquant fait DCSync, exfiltre 800 Go, déclenche le chiffrement un vendredi 23h. Sauvegardes en ligne chiffrées. AD compromis. Note de rançon 8M€, compte à rebours 72h, leak site actif.

**12 injects sur 10 tours :** alerte initiale → dilemme de la rançon → notification ANSSI → notification CNIL (données de santé) → assureur → négociateur → panne du canal de communication → publication partielle → fuite presse.

**Guide de facilitation :** instructions par tour, critères d'observation, questions de relance, grille de RETEX.

## Le conducteur, tour par tour

Le tableau suivant permet de jouer la partie en une demi-journée. Il contient ce que l'équipe bleue apprend, la vérité connue de l'arbitre et la tension à faire apparaître. Les montants et les noms sont fictifs.

| Tour | Heure simulée | Ce que Bleu apprend | Ce qu'il ignore | Tension |
|---|---|---|---|---|
| 1 | Ven. 23 h 20 | Quatre serveurs ne répondent plus | Le chiffrement a commencé à 22 h 50 | Panne ou attaque ? |
| 2 | Sam. 0 h 15 | Une note de rançon est trouvée | Deux sites sont encore sains | Couper tout, ou seulement une partie ? |
| 3 | Sam. 2 h 00 | Les sauvegardes en ligne sont détruites | Une copie débranchée a neuf jours | Annoncer la perte ou vérifier d'abord ? |
| 4 | Sam. 8 h 30 | Les attaquants affirment détenir 800 Go | L'échantillon est authentique | Quand prévenir l'autorité et les personnes ? |
| 5 | Sam. 13 h 00 | L'assureur exige son propre prestataire | Le vôtre a déjà commencé | Garantie financière ou rapidité ? |
| 6 | Sam. 18 h 00 | Le canal de crise habituel est lu par l'attaquant | Un compte de direction est compromis | À qui faire confiance ? |
| 7 | Dim. 10 h 00 | Un journaliste possède un document | Il vient d'un salarié | Répondre, attendre ou démentir ? |
| 8 | Dim. 17 h 00 | La production réclame un redémarrage lundi | L'accès initial n'est pas trouvé | Reprendre vite ou reprendre propre ? |
| 9 | Lun. 7 h 00 | Des données de santé sont publiées | D'autres suivront | Prévenir les salariés avant la presse ? |
| 10 | Dans 3 semaines | L'essentiel fonctionne ; trois équipes sont épuisées | Un ancien accès existe encore | Quand déclare-t-on la fin ? |

## Jouer l'adversaire avec mesure

La fiche de l'équipe rouge tient en quelques lignes. Le groupe veut être payé en moins de dix jours. Il négocie, exagère et publie pour faire pression. Il n'a pas lu tous les fichiers volés et n'en connaît pas forcément la valeur. Si la victime cesse de répondre et semble se reconstruire, il peut baisser son prix ou renoncer. Il ne provoque pas d'accident industriel, ce qui ne servirait pas son but et augmenterait ses risques.

## Deux embranchements à préparer

**La direction décide de payer.** Ne terminez pas la partie. Un outil arrive au bout de deux jours, fonctionne lentement et laisse 6 % des fichiers inutilisables. Les données restent chez les criminels. La vérification juridique des sanctions prend du temps. L'équipe comprend que le paiement n'aurait remplacé ni l'enquête ni la reconstruction.

**La direction refuse et coupe rapidement.** Récompensez cette décision par un site préservé. Ajoutez en contrepartie une pression plus forte sur la réputation, puisque l'attaquant ne dispose plus que des données. Une bonne décision doit réduire le problème sans donner l'impression que tout est terminé.

## Débriefer ce wargame

Quatre questions suffisent. À quel moment avons-nous cessé de croire à une panne, et qu'est-ce qui nous a convaincus ? Quelle décision a pris plus de temps que l'événement qu'elle devait suivre ? Quelle information l'un de nous possédait-il sans l'avoir partagée ? Si nous rejouons la partie demain, quel changement décidé *avant* vendredi aurait eu le plus d'effet ? La dernière question ramène la conversation vers aujourd'hui, où il est encore possible d'agir.

![Trois courbes de coût dans le temps : pics répétés et croissants, pics décroissants, un seul pic puis un niveau stable](../../../../assets/red-teaming-analytique-couts-trois-scenarios.webp)

*Allure du coût dans le temps, à titre illustratif. Redémarrer au plus vite coûte peu, puis revient plusieurs fois. Courbes : [ANSSI, Les clés de décision](https://messervices.cyber.gouv.fr/documents-guides/20231218_Volet_strat%C3%A9gique_cyberattaquesetrem%C3%A9diation_v1g.pdf), [Licence ouverte 1.0](https://www.etalab.gouv.fr/licence-ouverte-open-licence/), réunies en une image.*

---
