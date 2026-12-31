---
title: Chapitre 1 — Ce qu'un rançongiciel détruit vraiment
source: Cyber/08 Gouvernance & résilience/Résilience/Résilience au rançongiciel.md
note: Résilience au rançongiciel
up:
- - Résilience au rançongiciel
  - ../index.md
- - Partie I — Comprendre ce qui arrive
  - index.md
---

On décrit souvent un rançongiciel comme un programme qui chiffre des fichiers. C'est exact et trompeur, car on imagine alors une panne : quelque chose a cassé, on va le réparer. La réalité est celle d'un cambriolage suivi d'un incendie volontaire, mené par des gens qui ont pris le temps de visiter la maison et qui savent où se trouvent les extincteurs.

## 1.1 Quatre pertes simultanées

La première perte est celle des **données**. Les fichiers sont chiffrés et ne reviendront que par une sauvegarde, par une clé fournie contre rançon, ou, rarement, par un outil publié plus tard.

La deuxième est celle des **systèmes**. Même quand les données existent ailleurs, il n'y a plus de serveur pour les recevoir. Les machines virtuelles sont inutilisables, parfois les hyperviseurs aussi. La British Library l'a résumé après l'attaque d'octobre 2023 : elle pensait pouvoir retrouver toutes ses données, mais ne disposait plus d'une infrastructure viable sur laquelle les restaurer.[^bl]

La troisième est celle de la **confiance**. Un intrus a été administrateur de tout, pendant des jours. Un serveur qui démarre normalement est peut-être une porte dérobée. Cette perte-là ne se voit pas, et c'est elle qui interdit de simplement « remettre comme avant ».

La quatrième est celle du **secret**. Les données ont été copiées avant d'être chiffrées. Selon l'étude de Mandiant sur ses interventions de 2025, un vol est confirmé ou soupçonné dans 77 % des cas, contre 57 % un an plus tôt.[^gtig] Aucune sauvegarde ne répare une fuite.

Ces quatre pertes n'appellent pas les mêmes réponses. La sauvegarde traite la première, la capacité de reconstruction la deuxième, la méthode de remise en service la troisième. La quatrième relève de la prévention et du droit. Un plan qui ne parle que de sauvegarde couvre donc un quart du sujet.

## 1.2 Une panne ne vous veut pas de mal

Les plans de reprise classiques ont été pensés pour l'incendie, l'inondation, la coupure électrique ou la panne d'une baie de stockage. Ils reposent tous sur la même idée : le sinistre frappe un endroit, et l'on bascule sur un autre. On réplique donc les données vers un second site, en continu, pour perdre le moins possible.

Face à un attaquant, cette idée se retourne. La réplication copie fidèlement le chiffrement vers le second site, en quelques secondes. Les deux salles partagent le même annuaire, les mêmes comptes d'administration et la même console de virtualisation : qui tient l'une tient l'autre. Et là où l'incendie laisse derrière lui un site de secours sain, l'attaquant laisse un doute sur tout.

| | Sinistre classique | Attaque destructrice |
|---|---|---|
| **Étendue** | Un lieu | Tout ce qui partage la même administration |
| **Second site** | Sain | Compromis en même temps |
| **Sauvegarde la plus récente** | La meilleure | Peut-être déjà piégée |
| **Moment** | Aléatoire | Choisi : nuit, week-end, veille de fête |
| **Reprise** | Dès que possible | Après avoir fermé la porte et vérifié |
| **Adversaire** | Aucun | Observe, réagit, revient |

L'ANSSI fait le même constat dans son guide de préparation à la remédiation : beaucoup d'organisations ont des plans de continuité et de reprise, qui restent rarement adaptés à un incident de cybersécurité de grande ampleur.[^prep]

## 1.3 Ce que mesurent les études, et ce qu'elles ne mesurent pas

Des chiffres circulent partout, et il faut savoir ce qu'ils valent. Trois sources sérieuses donnent des images différentes parce qu'elles n'observent pas la même population.

Sophos interroge chaque année des responsables informatiques d'organisations touchées. Dans l'édition 2026, 56 % des attaques aboutissent à un chiffrement, 66 % des victimes chiffrées restaurent à partir de sauvegardes et 48 % paient une rançon, les deux n'étant pas exclusifs. Un peu plus de la moitié, 55 %, se dit rétablie en une semaine. La moyenne est de trois semaines, et le coût moyen de remise en état, hors rançon, de 1,7 million de dollars.[^sophos]

Coveware, qui négocie avec les groupes criminels pour le compte des victimes, observe un taux de paiement proche de ses plus bas niveaux historiques : 19 % au deuxième trimestre 2026, un peu plus au troisième. La société précise que ces données reflètent ses propres dossiers et non un échantillon représentatif du marché.[^coveware]

Mandiant, enfin, décrit les incidents sur lesquels ses équipes interviennent. Ce sont des cas graves, dans de grandes organisations.

On retient de cet ensemble des ordres de grandeur. Une bonne moitié des victimes repart vite, une minorité s'enlise pendant des mois, et la différence ne tient pas à la chance. Elle tient à ce qui restait debout le premier matin.

[^bl]: British Library, [*Learning Lessons from the Cyber-Attack*](https://cdn.sanity.io/files/v5dwkion/production/99206a2d1e9f07b35712b78f7d75fbb09560c08d.pdf), mars 2024.
[^gtig]: Google Threat Intelligence Group, [*Ransomware Tactics, Techniques, and Procedures in a Shifting Threat Landscape*](https://cloud.google.com/blog/topics/threat-intelligence/ransomware-ttps-shifting-threat-landscape), mars 2026.
[^prep]: ANSSI, [*Se préparer à la remédiation*](https://messervices.cyber.gouv.fr/documents-guides/preparation_remediation_fr-web.pdf).
[^sophos]: Sophos, [*The State of Ransomware 2026*](https://assets.sophos.com/X24WTUEQ/at/jbww7pmb8n3gp99wr6hfq4/sophos-state-ransomware-report-2026.pdf). Enquête déclarative auprès de 2 158 responsables.
[^coveware]: Coveware by Veeam, [*Inside the Economics of Cyber Extortion, Q3 2026*](https://www.veeam.com/analyst-reports/coveware-q3-2026-economics-cyber-extortion_wp.pdf).

---
