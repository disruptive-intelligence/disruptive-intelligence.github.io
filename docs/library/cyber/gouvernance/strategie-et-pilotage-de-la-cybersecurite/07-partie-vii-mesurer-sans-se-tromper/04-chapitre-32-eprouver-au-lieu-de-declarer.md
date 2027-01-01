---
title: Chapitre 32 — Éprouver au lieu de déclarer
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Stratégie et pilotage de la cybersécurité.md
note: Stratégie et pilotage de la cybersécurité
up:
- - Stratégie et pilotage de la cybersécurité
  - ../index.md
- - Partie VII — Mesurer sans se tromper
  - index.md
---

## 32.1 Le contrôle par l'épreuve

Une épreuve crée, dans des conditions maîtrisées, la situation que l'on redoute, et observe ce qui se passe. Elle répond à une question précise et produit un fait que personne ne peut contester.

| Épreuve | Question | Effort |
|---|---|---|
| Restauration d'un système vital | Redémarrons-nous dans le délai annoncé ? | 1 à 3 jours |
| Attaque simulée discrète | Le prestataire appelle-t-il, et quand ? | Quelques heures |
| Appel au support par un faux salarié | Rend-on un accès sans vérifier ? | Une heure |
| Exercice sur table avec la direction | Savons-nous qui décide ? | 2 heures |
| Test d'intrusion ciblé | Atteint-on l'annuaire depuis un poste ordinaire ? | 1 à 3 semaines |
| Journée sans informatique dans un service | Savons-nous travailler autrement ? | 1 jour, préparation longue |

La dernière ligne paraît extrême. Après l'attaque d'avril 2025, le directeur juridique de Marks & Spencer a tiré devant les députés britanniques cette leçon pour les autres entreprises : s'assurer de pouvoir fonctionner avec du papier et un stylo[^c32-ms].

Toute épreuve se prépare avec l'accord écrit de la direction, un périmètre, une personne qui peut tout arrêter, et le prestataire prévenu quand ses règles l'exigent.

## 32.2 Quand l'épreuve contredit l'évidence

Former les salariés en leur envoyant de faux courriels piégés semble relever du bon sens. Des chercheurs de l'université de Californie à San Diego l'ont vérifié sur plus de 19 500 salariés d'un grand établissement de santé, pendant huit mois, avec des groupes tirés au sort[^c32-ucsd].

Les résultats sont déconcertants. Avoir suivi récemment la formation annuelle obligatoire ne changeait rien de mesurable. Les personnes formées juste après avoir cliqué échouaient ensuite à peine moins que les autres : 1,7 point d'écart. Plus de la moitié des sessions de formation duraient moins de dix secondes. Et au bout de huit mois, 56 % des participants avaient cliqué au moins une fois. Seule une formation interactive, suivie jusqu'au bout, réduisait le risque de 19 %, mais peu de gens la terminaient.

Il serait imprudent d'en conclure que la formation est inutile partout. L'étude porte sur une organisation et sur des formes courantes de formation. Elle permet en revanche de corriger une stratégie. Puisque quelqu'un finira par cliquer, on dépense d'abord pour que ce clic ne suffise pas : authentification résistante au hameçonnage, postes protégés, droits limités. Et l'on mesure les **signalements** plutôt que les clics, car une seule personne qui signale tôt protège toutes les autres.

## 32.3 Rendre compte d'un échec

Une épreuve ratée est un investissement réussi. La première simulation chez Ardelane est passée inaperçue pendant trois jours : le prestataire recevait les journaux, mais une règle avait été désactivée lors d'une mise à jour. Le compte rendu à la direction tenait en trois phrases : ce que nous avons essayé, ce qui n'a pas marché, ce qui est déjà corrigé et la date du nouvel essai. Aucun membre du comité n'a parlé d'échec. Ils ont demandé quand aurait lieu le suivant.

[^c32-ms]: Insurance Journal (Reuters), [UK companies should have to disclose major cyberattacks, M&S says](https://www.insurancejournal.com/news/international/2025/07/09/830910.htm), 9 juillet 2025.
[^c32-ucsd]: G. Ho et autres, [Understanding the Efficacy of Phishing Training in Practice](https://sysnet.ucsd.edu/~voelker/pubs/phishtrain-oakland25.pdf), *IEEE Symposium on Security and Privacy*, 2025.

---
