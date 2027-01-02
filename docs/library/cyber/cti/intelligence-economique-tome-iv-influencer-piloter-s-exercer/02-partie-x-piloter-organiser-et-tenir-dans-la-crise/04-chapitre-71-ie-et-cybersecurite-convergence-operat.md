---
title: 'Chapitre 71 — IE et cybersécurité : convergence opérationnelle'
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Intelligence économique — Tome IV, Influencer, piloter, s'exercer.md
note: Intelligence économique — Tome IV, Influencer, piloter, s'exercer
up:
- - Intelligence économique — Tome IV, Influencer, piloter, s'exercer
  - ../index.md
- - 'Partie X — Piloter : organiser et tenir dans la crise'
  - index.md
---

*Ce chapitre fait le pont explicite entre l'IE et la cybersécurité — la convergence que la plupart des organisations cloisonnent mais qui est critique.*

## 71.1 Quand une cyberattaque est un acte de guerre économique

Une APT (Advanced Persistent Threat) n'est pas seulement un incident de sécurité informatique — c'est souvent l'expression d'une logique de guerre économique. Un groupe lié à un État qui viserait les données de R&D de NovaTech n'agirait pas par hasard : il servirait une stratégie de rattrapage industriel. Le RSSI traite les conséquences techniques (quels systèmes sont compromis, comment éradiquer). Le directeur IE traite les conséquences stratégiques (qu'est-ce qui a fuité, quel est l'impact sur la compétitivité, faut-il signaler au SISSE/DGSI, faut-il repositionner la stratégie PI). Sans cette double lecture, la réponse est incomplète.

**Le choix de la cible informe sur le commanditaire.** Une intrusion qui ignore les données bancaires et copie les plans d'essai n'est pas un rançongiciel raté. C'est ce que l'IE apporte à l'enquête technique : elle sait à qui ces plans seraient utiles.

## 71.2 Quand une fuite cyber devient un sujet IE

Une exfiltration de données de R&D détectée par le SOC (cours SOC de la bibliothèque) déclenche une investigation forensique (cours Forensic). Elle déclenche aussi une investigation IE, qui pose d'autres questions :

1. **Valeur** : ces données sont-elles dans la carte du patrimoine (Ch.43) ?
2. **Auteur probable et but** : ce que dit le renseignement sur la menace (cours CTI).
3. **Destination** : surveiller les dépôts de brevets et les produits concurrents pendant deux à trois ans (Ch.35). L'effet d'un vol se voit tard.
4. **Propriété industrielle** : déposer vite ce qui peut encore l'être (Ch.46).
5. **État** : SISSE, DGSI ou DRSD.
6. **Communication** : être prêt si la fuite devient publique (Ch.63).

La troisième est la plus oubliée. Les équipes techniques referment le dossier quand le système est assaini. Pour l'IE, il s'ouvre, parce que l'adversaire a maintenant besoin de temps pour transformer ce qu'il a pris en produit ou en brevet.

Si des **données personnelles** sont touchées, l'incident est inscrit au registre interne des violations. S'il présente un risque pour les personnes, il faut aussi le notifier à la CNIL, dans les 72 heures après l'avoir découvert. Ce délai court en parallèle de tout le reste.

## 71.3 Quand influence et cyber se combinent

La combinaison d'une cyberattaque et d'une campagne d'influence (*hack-and-leak* : voler, puis publier) est devenue un mode opératoire courant.

Des **États** y ont recours, avec le piratage du parti démocrate américain en 2016 et les « Macron Leaks » en 2017. Des **criminels** aussi : les groupes de rançongiciel publient les fichiers volés pour faire pression, et la fuite de prix et de contrats profite alors à tous les concurrents, sans qu'ils aient rien demandé. En **guerre économique**, des documents internes sont volés puis « révélés » par un relais complaisant pour affaiblir la cible.

**Le piège est le vrai mélangé au faux** : quelques documents falsifiés, glissés parmi des milliers d'authentiques. L'entreprise qui répond « tout est faux » est démentie ; celle qui répond « tout est vrai » valide le faux. Il faut pouvoir **comparer avec l'original**, donc avoir gardé des copies intègres.

La cellule IE et la cellule cyber doivent se parler en temps réel dans ces situations. Le RSSI gère les systèmes, la cellule IE gère l'information et la réputation. Les deux partagent **une seule chronologie** et coordonnent une seule communication de crise.

## 71.4 L'articulation concrète IE-cyber dans l'organisation

Le directeur IE et le RSSI doivent se parler régulièrement, chaque mois, et pas seulement en crise. Leurs échanges forment une boucle :

```mermaid
flowchart LR
    IE["IE<br/>qu'est-ce qui<br/>a de la valeur ?"] -- "carte du<br/>patrimoine" --> SOC["SOC<br/>surveillance<br/>renforcée"]
    CTI["CTI<br/>qui nous vise,<br/>comment ?"] -- "acteurs,<br/>intentions" --> IE
    SOC -- "alertes" --> IR["Réponse<br/>à incident"]
    IR -- "données volées,<br/>TTP" --> IE
```


**La CTI alimente l'IE** : elle dit qui nous cible, et pourquoi maintenant, en donnant à la menace cyber sa dimension géopolitique et économique.

**L'IE alimente le SOC** : la carte du patrimoine indique quels actifs surveiller d'abord. Un SOC qui ignore où sont les données vitales surveille tout avec la même attention, donc mal.

**La réponse à incident alimente l'IE** : les techniques employées, les données exfiltrées et l'attribution sont du renseignement de première main. Ce qui a été pris dit ce que l'adversaire cherchait, et met à jour le profil de menace de l'organisation.

**L'IE prévient enfin la cybersécurité des événements à risque** : salon, négociation, dépôt de brevet, conflit social. Les attaques suivent le calendrier des affaires.
