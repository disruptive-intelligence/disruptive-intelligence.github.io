---
title: Chapitre 79 — Cyber Resilience Act
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome IV, Maîtriser les réglementations.md
note: GRC — Tome IV, Maîtriser les réglementations
up:
- - GRC — Tome IV, Maîtriser les réglementations
  - ../index.md
- - Partie XII — La cybersécurité imposée par la loi
  - index.md
---

fabriquer ou acheter un produit numérique

## 79.1 L'idée : un marquage CE pour la cybersécurité

Un jouet ou un chargeur vendu en Europe porte le marquage CE : le fabricant déclare qu'il respecte des exigences de sécurité. Rien de tel n'existait pour la sécurité informatique d'une caméra connectée ou d'un logiciel. Le **Cyber Resilience Act** (CRA, règlement (UE) 2024/2847) comble ce vide. Il vise les **produits comportant des éléments numériques**, matériels ou logiciels, dont l'usage prévu comprend une connexion à un appareil ou à un réseau[^c41-cra].

Certains produits sont hors champ parce que d'autres textes les couvrent, comme les dispositifs médicaux, les véhicules ou l'aviation civile. Un logiciel libre fourni hors de toute activité commerciale l'est également. Un service en ligne pur relève de NIS 2, sauf lorsqu'il s'agit d'un traitement à distance sans lequel le produit ne remplirait pas une de ses fonctions. Le serveur d'un fabricant de montres connectées entre ainsi dans le champ avec la montre.

Néoforma est un bon cas limite. Sa plateforme en ligne relève de NIS 2. L'application mobile des infirmiers et le petit logiciel installé dans les hôpitaux pour lire les cartes sont en revanche des produits. L'entreprise doit donc tenir les deux dossiers, sauf si l'un de ces logiciels est qualifié de dispositif médical.

## 79.2 Les obligations d'un fabricant

Elles couvrent toute la vie du produit.

- **Évaluer les risques** et concevoir le produit en conséquence : configuration sûre par défaut, absence de vulnérabilité exploitable connue à la mise sur le marché, protection des données, surface d'attaque réduite.
- **Connaître ses composants**, avec une **nomenclature logicielle** (*SBOM*), c'est-à-dire la liste des briques qui composent le produit. Elle fait partie de la documentation technique. Le règlement n'oblige pas à la publier.
- **Traiter les vulnérabilités** pendant une **période d'assistance** d'au moins cinq ans, ou pendant la durée d'usage prévue si elle est plus courte. La date de fin figure au moment de l'achat.
- **Recevoir les signalements** grâce à une politique de divulgation coordonnée et à un point de contact.
- **Démontrer la conformité**, par une autoévaluation pour la plupart des produits. Les produits dits importants ou critiques, comme certains pare-feu ou gestionnaires de mots de passe, suivent une procédure plus exigeante.

Les manquements aux exigences essentielles exposent à une amende pouvant atteindre 15 M€ ou 2,5 % du chiffre d'affaires mondial.

## 79.3 Signaler : ce qui s'applique déjà

L'application générale est fixée au 11 décembre 2027. Une partie est toutefois en vigueur depuis le **11 septembre 2026** : le signalement des **vulnérabilités activement exploitées** et des **incidents graves** qui touchent la sécurité du produit[^c41-sig].

| Étape | Vulnérabilité exploitée | Incident grave |
|---|---|---|
| Alerte précoce | 24 heures | 24 heures |
| Notification complète | 72 heures | 72 heures |
| Rapport final | 14 jours après la mise à disposition d'un correctif | Un mois après la notification complète |

Le fabricant déclare sur une plateforme unique gérée par l'ENISA, qui transmet à l'équipe nationale compétente. Il informe aussi les utilisateurs. Le délai court à partir du moment où il en a connaissance, ce qui suppose que le message d'un chercheur ou d'un client arrive à la bonne personne. Une adresse `security@` que personne ne lit le week-end suffit à faire manquer l'échéance.

## 79.4 Ce que l'acheteur y gagne

Un RSSI achète beaucoup plus de produits qu'il n'en fabrique. Le règlement lui donne des demandes que le vendeur ne peut plus traiter d'excentriques :

- la date de fin de la période d'assistance, écrite au contrat ;
- l'adresse de signalement et la politique de divulgation ;
- la nomenclature logicielle, au moins sur demande et sous confidentialité ;
- le mode de distribution des mises à jour de sécurité, séparées si possible des évolutions fonctionnelles ;
- la déclaration de conformité, à partir de décembre 2027.

On reporte la date de fin d'assistance dans l'inventaire (Ch.11). Le renouvellement se prépare alors deux ans à l'avance, au lieu de se découvrir le jour où une vulnérabilité restera sans correctif.

[^c41-cra]: [Règlement (UE) 2024/2847](https://eur-lex.europa.eu/legal-content/FR/TXT/HTML/?uri=OJ:L_202402847), en particulier les articles 2, 3, 13, 14 et 64 et l'annexe I.
[^c41-sig]: Commission européenne, [obligations de signalement du CRA](https://digital-strategy.ec.europa.eu/en/policies/cra-reporting).
