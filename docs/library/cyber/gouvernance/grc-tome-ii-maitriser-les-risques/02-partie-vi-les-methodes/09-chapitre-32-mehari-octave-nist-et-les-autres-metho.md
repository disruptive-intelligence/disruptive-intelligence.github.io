---
title: Chapitre 32 — MEHARI, OCTAVE, NIST et les autres méthodes
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome II, Maîtriser les risques.md
note: GRC — Tome II, Maîtriser les risques
up:
- - GRC — Tome II, Maîtriser les risques
  - ../index.md
- - Partie VI — Les méthodes
  - index.md
---

Un nouveau client allemand parle de *Grundschutz*. Le siège américain demande un *NIST risk assessment*. Un ancien collègue ne jure que par MEHARI. Faut-il tout apprendre ? Non. Il suffit de savoir ce que chaque méthode fait bien, et de traduire.

## 32.1 Une même ossature

Toutes les méthodes répondent à cinq questions : que protège-t-on, que peut-il arriver, avec quel effet, avec quelle vraisemblance, que fait-on ? Elles diffèrent par leur **point de départ**. Certaines partent des actifs, d'autres des attaquants, d'autres des scénarios déjà prêts, d'autres du logiciel.

## 32.2 Les méthodes que l'on rencontre

| Méthode | Origine | Point de départ | Là où elle brille | Ce qui gêne |
|---|---|---|---|---|
| **MEHARI** | Clusif, France | Une base de scénarios et de mesures | Diagnostic rapide et comparable entre sites | Base à tenir à jour, peu de place pour l'imprévu |
| **OCTAVE Allegro** | Université Carnegie Mellon, États-Unis | Les informations et l'endroit où elles vivent | Petites équipes, entretiens métiers | Peu utilisée en Europe |
| **NIST SP 800-30** | NIST, États-Unis | Menaces, vulnérabilités, effets, en trois étages | Articulation entre système et direction | Anglais, vocabulaire fédéral |
| **IT-Grundschutz** | BSI, Allemagne | Des modules de mesures prêtes | Construire vite un niveau de base solide | Volumineux |
| **MAGERIT** | Administration espagnole | Les actifs et leurs dépendances | Marchés publics espagnols | Lourde |
| **MONARC** | Luxembourg | Modèles partagés, outil libre | Mutualiser entre petites structures | Demande d'adapter les modèles |
| **FAIR** | Communauté internationale | Fréquence et perte, en euros | Arbitrer un budget | Besoin de données et de rigueur |

Une méthode n'est pas meilleure parce qu'elle vient de loin. En France, **EBIOS RM** reste le choix naturel pour une administration, un OIV ou une homologation.

## 32.3 Les techniques, à combiner

À côté des méthodes complètes existent des **techniques**, utiles pour une seule étape.

**Le nœud papillon.** Au centre, l'événement. À gauche, les causes et ce qui les empêche. À droite, les conséquences et ce qui les limite. En un dessin, on voit si l'on a tout misé d'un seul côté. Beaucoup d'entreprises ont quinze barrières à gauche et aucune à droite.

**STRIDE.** Une liste de six menaces pour examiner un logiciel : usurpation, modification, répudiation, divulgation, interruption, élévation de droits. Les développeurs l'adoptent facilement.

**L'analyse des modes de défaillance**, ou AMDEC, vient de l'industrie. Pour chaque élément, on regarde comment il peut tomber en panne. Elle est parfaite pour une ligne de production, moins pour un adversaire intelligent.

**L'analyse préalable de l'échec.** On se place un an plus tard : « Le projet a été un désastre. Racontez pourquoi. » En dix minutes, les langues se délient. Chacun peut enfin dire ce qu'il pensait.

## 32.4 Choisir en trois questions

Qui va lire le résultat ? Combien de temps avons-nous ? Une méthode nous est-elle imposée ? Si la réponse à la troisième est oui, la discussion est close. Sinon, on prend la plus simple qui permette la décision attendue.

Changer de méthode tous les ans empêche de comparer. En garder une mauvaise par habitude aussi. On s'autorise une révision tous les trois ou quatre ans.

## 32.5 Traduire sans refaire

Un groupe international impose sa méthode, et la filiale a déjà son étude EBIOS RM. On ne recommence pas. On dresse une table de traduction : l'événement redouté devient l'*adverse impact*, la source de risque devient la *threat source*, la gravité passe d'une échelle à l'autre selon des critères écrits. On signale ce qui ne se traduit pas. Deux jours de travail au lieu de deux mois.
