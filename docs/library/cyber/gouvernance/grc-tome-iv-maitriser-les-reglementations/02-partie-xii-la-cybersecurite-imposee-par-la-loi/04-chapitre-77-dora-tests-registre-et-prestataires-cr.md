---
title: 'Chapitre 77 — DORA : tests, registre et prestataires critiques'
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome IV, Maîtriser les réglementations.md
note: GRC — Tome IV, Maîtriser les réglementations
up:
- - GRC — Tome IV, Maîtriser les réglementations
  - ../index.md
- - Partie XII — La cybersécurité imposée par la loi
  - index.md
---

Le registre arrive comme une corvée : des centaines de lignes, des codes, un format imposé. Puis un prestataire annonce qu'il ferme. La société ouvre le registre et sait en cinq minutes quelles fonctions sont touchées, avec quelles dates et quels remplaçants. La corvée vient de payer.

## 77.1 Le registre d'informations

Chaque entité recense **tous** ses contrats de services informatiques avec des tiers. Un règlement d'exécution fixe les tableaux à remplir[^c77-its]. On y trouve le fournisseur et son identifiant, le service, la fonction soutenue, sa criticité, les lieux de traitement, les sous-traitants de la chaîne, la possibilité de le remplacer et la date du dernier audit.

Le registre se remet chaque année à l'autorité. En 2026, l'ACPR attendait la remise au 31 mars, pour une situation arrêtée au 31 décembre. Le calendrier de chaque année se vérifie sur son site[^c77-acpr].

Trois conseils viennent de ceux qui l'ont fait. Partir de la comptabilité fournisseurs, pas de la mémoire de l'informatique. Désigner un propriétaire par contrat. Et mettre à jour au moment de la signature, car le rattrapage annuel est un supplice.

## 77.2 La politique de recours aux prestataires

Avant de signer, on évalue le risque, y compris celui de **concentration** : que se passe-t-il si vos cinq services critiques dépendent du même groupe ? On vérifie le prestataire, on négocie les clauses, on prépare la sortie. Le contrat comporte un noyau commun à tous, et des clauses renforcées pour les fonctions critiques ou importantes : accès et audit, participation aux tests, continuité, délais, stratégie de sortie. Le chapitre 114 montre cette négociation vue par le prestataire.

La sous-traitance en chaîne a son propre règlement délégué, applicable depuis juillet 2025. L'établissement doit savoir qui se trouve derrière son prestataire pour les fonctions critiques, et pouvoir s'opposer à un changement risqué.

## 77.3 Tester, du plus simple au plus exigeant

Toutes les entités, hors microentreprises, ont un **programme de tests**. Les systèmes qui soutiennent des fonctions critiques ou importantes sont testés au moins une fois par an : analyses de vulnérabilités, revues, tests de bout en bout, scénarios, tests d'intrusion.

Une minorité d'établissements, désignés par l'autorité, réalise en plus un **test d'intrusion fondé sur la menace**, ou **TLPT**, au moins tous les trois ans. Il ressemble à une vraie attaque. Une équipe de renseignement étudie qui pourrait viser la banque. Une équipe offensive agit sur la production, pendant des semaines. Seules quelques personnes sont au courant. À la fin, attaquants et défenseurs rejouent ensemble ce qui a été vu, et ce qui ne l'a pas été. Le cadre européen **TIBER-EU** sert de modèle, et un règlement délégué de 2025 en fixe les règles[^c77-tlpt].

Le rapport d'un tel test n'est pas une note. Une équipe offensive compétente atteint presque toujours son but. La vraie question est : à quelle étape l'a-t-on vue, et qu'a-t-on fait ensuite ?

## 77.4 Les prestataires critiques à l'échelle européenne

Certains fournisseurs sont si répandus que leur panne toucherait toute la finance. Les autorités européennes en désignent la liste chaque année. La deuxième, publiée en décembre 2026, en compte dix-neuf, comme la première[^c77-ctpp]. Elles peuvent les interroger, les inspecter et leur adresser des recommandations.

Cette surveillance ne décharge personne. Un service fourni par un prestataire critique reste sous la responsabilité de la banque qui l'utilise. Et « critique » ne signifie ni « certifié », ni « sûr ». Cela veut dire « important pour tous ».

## 77.5 Préparer la sortie pour de bon

Un plan de sortie crédible contient quatre réponses : où va-t-on, combien de temps, à quel prix, et qui sait le faire. On l'essaie sur un morceau. Exporter un mois de données, les ouvrir ailleurs, vérifier. Une société découvre ainsi que son prestataire livre un format que personne ne sait relire. Mieux vaut l'apprendre un mardi calme que le jour d'une rupture.

[^c77-its]: Règlement d'exécution (UE) 2024/2956 du 29 novembre 2024, sur les modèles du registre d'informations.
[^c77-acpr]: ACPR, [webinaire DORA du 23 janvier 2026](https://acpr.banque-france.fr/system/files/2026-01/20260123_webinaire_DORA.pdf) et [foire aux questions](https://acpr.banque-france.fr/system/files/2026-03/20260320_FAQ_webinaire_DORA_du_23-01-2026.pdf).
[^c77-tlpt]: [Règlement délégué (UE) 2025/1190](https://eur-lex.europa.eu/eli/reg_del/2025/1190/oj?locale=fr), sur les tests de pénétration fondés sur la menace.
[^c77-ctpp]: ESMA, EBA et EIOPA, [19 ICT third-party providers designated as critical](https://www.esma.europa.eu/node/237672), décembre 2026.
