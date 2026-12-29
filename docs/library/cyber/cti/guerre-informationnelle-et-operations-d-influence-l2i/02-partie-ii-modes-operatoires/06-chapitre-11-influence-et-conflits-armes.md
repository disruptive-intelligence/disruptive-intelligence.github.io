---
title: Chapitre 11 — Influence et conflits armés
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Guerre informationnelle et opérations d'influence (L2I).md
note: Guerre informationnelle et opérations d'influence (L2I)
up:
- - Guerre informationnelle et opérations d'influence (L2I)
  - ../index.md
- - Partie II — Modes opératoires
  - index.md
---

fonctions opérationnelles du champ informationnel

Ce chapitre est recentré sur les fonctions opérationnelles de l'information en contexte de conflit armé, plutôt que sur la description des conflits eux-mêmes (les études de cas sont traitées en Partie V).

## 11.1 Les fonctions opérationnelles de l'information en guerre

En contexte de conflit armé, l'information remplit six fonctions opérationnelles distinctes, souvent poursuivies simultanément.

La **démoralisation** vise à briser la volonté de résistance de l'adversaire et de sa population. Le deepfake de Volodymyr Zelensky appelant à la reddition (mars 2022) est une tentative directe de démoralisation — grossière mais illustrative. La désinformation massive sur les pertes ukrainiennes, amplifiée par les médias d'État russes, vise le même objectif sur le long terme.

Le **brouillage** informationnel consiste à saturer l'espace informationnel de versions contradictoires pour empêcher la formation d'un consensus factuel. Des chercheurs de la RAND ont nommé ce modèle « firehose of falsehood » (lance à incendie de mensonges) en 2016 : beaucoup de canaux, un débit rapide et continu, aucun souci de cohérence[^rand]. Les versions successives sur la destruction du vol MH17 en 2014 en sont l'exemple type. Cela vise à créer la confusion plutôt qu'à imposer une version unique.

La **légitimation** vise à justifier ses propres actions auprès des audiences domestiques, alliées et neutres. L'effort informationnel russe pour présenter l'invasion de l'Ukraine comme une « opération militaire spéciale » de dénazification relève de cette fonction.

La **désorientation** vise à perturber la compréhension de la situation par l'adversaire — analogue à la déception militaire traditionnelle mais appliquée au domaine informationnel.

La **mobilisation** vise à galvaniser le soutien de sa propre population et de ses alliés. La communication de guerre de Zelensky — vidéos quotidiennes en tenue militaire depuis Kiev dès les premiers jours de l'invasion — est un cas d'école de mobilisation informationnelle réussie.

La **perception internationale** vise à influencer l'opinion des pays tiers et des organisations internationales. L'effort d'influence russe en Afrique (African Initiative, Africa Corps) vise explicitement à construire un soutien international pour les positions russes dans les enceintes multilatérales.

Une septième fonction s'est imposée : le **recrutement**. Des offres d'emploi trompeuses, diffusées par des pages et des publicités, attirent des étrangers vers l'armée russe. En décembre 2026, OpenAI, Anthropic et Meta ont décrit une telle opération, attribuée à la société moscovite Skala Technologies, qui dément[^skala] (Ch.27).

## 11.2 L'OSINT citoyenne et le brouillard de guerre informationnel

Le conflit russo-ukrainien a vu l'émergence d'une OSINT citoyenne de masse — des analystes indépendants, des journalistes et des citoyens utilisant l'imagerie satellite, les réseaux sociaux, les données de géolocalisation et les sources ouvertes pour suivre les mouvements de troupes, documenter les atteintes aux droits humains, et vérifier les allégations des parties en conflit. Bellingcat, le Centre for Information Resilience, et de nombreux comptes OSINT individuels ont joué un rôle de fact-checking géopolitique en temps réel.

Les **limites** de cette OSINT citoyenne sont cependant significatives : biais des sources (accès asymétrique aux données selon le camp), risque d'instrumentalisation (un belligérant peut « nourrir » les analystes OSINT avec des informations calibrées), risque de sur-attribution (chaque événement est analysé mais pas nécessairement dans son contexte opérationnel complet), et pression émotionnelle (les analystes OSINT exposés en continu à des images de conflit sont sujets au burnout et à la radicalisation des positions).

## 11.3 Droit international et information en conflit

Le droit international humanitaire (DIH) encadre partiellement l'usage de l'information en conflit armé. Le Protocole additionnel I (1977) pose quelques lignes. Il interdit la **perfidie** (art. 37), c'est-à-dire tromper en se prévalant d'une protection, ainsi que l'usage indu des emblèmes protégés, dont la Croix-Rouge et ceux de l'ONU (art. 38). Il interdit aussi les menaces dont le but principal est de **répandre la terreur** parmi la population civile (art. 51 § 2). Il autorise en revanche les **ruses de guerre**, dont les fausses informations destinées à tromper l'armée adverse.

La propagande de guerre, elle, est interdite par le Pacte relatif aux droits civils et politiques (art. 20), mais plusieurs États, dont la France, ont fait une réserve ou une déclaration sur ce point.

Le cadre juridique international est insuffisant pour couvrir les formes contemporaines de guerre informationnelle — deepfakes de dirigeants, fausses alertes de capitulation, manipulation des perceptions civiles à grande échelle. C'est un chantier ouvert pour le droit international.

> **🔵 BROUILLARD — Épisode 4**
> Un deepfake audio du candidat X circule sur Telegram, repris par des comptes du réseau identifié. L'enregistrement le fait entendre dans une conversation privée avec un interlocuteur non identifié, tenant des propos contradictoires avec ses positions publiques sur la politique étrangère européenne. Élise doit qualifier : fabrication complète ou montage de vrais extraits ? L'analyse forensique audio est confiée à un expert externe. Les détecteurs automatiques de synthèse vocale donnent des résultats contradictoires — un détecteur identifie des artefacts spectraux compatibles avec une synthèse, un autre classe l'audio comme « probablement authentique ». L'expert humain identifie des transitions anormales entre certains segments du fichier audio, compatibles avec un montage. Conclusion provisoire : « probable synthèse, confiance modérée ». Le résultat des détecteurs automatiques est documenté comme signal exploratoire, pas comme verdict.

[^rand]: Christopher Paul et Miriam Matthews, [The Russian “Firehose of Falsehood” Propaganda Model](https://www.rand.org/pubs/perspectives/PE198.html), RAND, 2016.
[^skala]: [Anthropic, OpenAI and Meta report a deceptive drive to recruit foreigners for Russia's war](https://onthewire.ai/article/anthropic-openai-and-meta-report-a-moscow-firm-s-deceptive-drive-to-recruit-fore), On The Wire, 16 décembre 2026 ; démenti dans [Al Jazeera](https://www.aljazeera.com/news/2026/12/16/tech-firms-say-they-busted-recruitment-campaign-for-russias-war-in-ukraine), 16 décembre 2026.

---
