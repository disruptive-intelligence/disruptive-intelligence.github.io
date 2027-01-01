---
title: Chapitre 21 — Dimensionner
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Stratégie et pilotage de la cybersécurité.md
note: Stratégie et pilotage de la cybersécurité
up:
- - Stratégie et pilotage de la cybersécurité
  - ../index.md
- - Partie V — L'équipe
  - index.md
---

## 21.1 Le calcul que tout décideur doit savoir faire

« Nous allons surveiller jour et nuit » est une phrase de huit mots qui coûte très cher. Voici pourquoi.

![Du nombre d'heures dans l'année au nombre de personnes nécessaires](../../../../assets/strategie-et-pilotage-de-la-cybersecurite-21-calcul-24-7.svg)

*Le calcul d'un poste tenu en permanence. Les hypothèses sont celles d'Ardelane : remplacez-les par les vôtres.*

Une année compte 8 760 heures. Une personne est présente environ 205 jours : on retire les week-ends, les congés, les jours fériés, les jours de repos, la formation et quelques jours de maladie. À 7,5 heures par jour, cela fait 1 540 heures, dont 10 % partent en réunions et en passages de relais. Il reste **1 380 heures utiles**. Tenir une seule chaise en permanence demande donc 8 760 / 1 380, soit 6,3 personnes : en pratique **sept**. Deux personnes par équipe en demandent treize.

À 75 K€ par personne toutes charges comprises, une seule chaise coûte 525 K€ par an avant le premier logiciel. Et cette chaise solitaire, la nuit, ne peut ni demander un avis ni faire une pause.

## 21.2 Les solutions intermédiaires

| Formule | Personnes internes | Ce que l'on obtient |
|---|---:|---|
| Heures ouvrées | 2 | Rien la nuit ni le week-end, soit les trois quarts du temps |
| Heures ouvrées + **astreinte** | 4 à 5 | Une personne joignable chez elle, réveillée par des alertes triées |
| Prestataire jour et nuit + correspondant interne | 1 à 2 | Surveillance continue, connaissance du contexte à entretenir |
| Permanence interne, une personne | 7 | Fragile et monotone |
| Permanence interne, deux personnes | 13 | Solide, hors de portée de la plupart des entreprises |

L'astreinte est encadrée par le droit du travail : compensation, temps de repos, information des représentants du personnel. Une équipe de trois ne peut pas la tenir durablement, puisqu'elle impose une semaine sur trois.

![Salle de contrôle du réacteur de Lucens en 1968](../../../../assets/strategie-et-pilotage-de-la-cybersecurite-21-salle-de-controle.webp)

*La salle de contrôle du réacteur expérimental de Lucens, en Suisse, en 1968. Tenir une chaise jour et nuit est un vieux problème d'organisation. Crédit : Josef Schmid, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Control_room_-_Lucens_reactor_-_1968_-_L17-0251-0105.jpg), CC BY-SA 4.0.*

## 21.3 Pour le reste de l'équipe

Il n'existe pas de ratio fiable du type « une personne de sécurité pour tant de salariés ». On part du travail. Combien de projets par an demandent un avis, et combien d'heures chacun ? Combien de fournisseurs à évaluer, de dérogations à instruire, d'audits à préparer ? On additionne, on divise par les heures utiles, et l'on ajoute un tiers pour l'imprévu. Ardelane arrive à 4,8 personnes, et en demande cinq.

L'imprévu n'est pas un luxe. Une équipe occupée à 100 % allonge tous ses délais dès qu'une urgence arrive, et la sécurité vit d'urgences.

## 21.4 Ce que change l'intelligence artificielle

Des outils savent maintenant trier une alerte, rassembler le contexte, rédiger un résumé d'enquête, parfois exécuter une première action. Certains éditeurs promettent la disparition des analystes de premier niveau. Un décideur doit regarder ce qui est démontré.

Dans l'étude ISC2 de 2025, 28 % des répondants avaient intégré ces outils à leur travail, et 63 % des équipes utilisatrices signalaient un gain de productivité important[^c21-isc]. Le cabinet Gartner prévoit que 70 % des grands centres de surveillance en essaieront d'ici 2028, mais que 15 % seulement en tireront une amélioration mesurable sans une démarche d'évaluation structurée[^c21-gartner]. Il s'agit d'une prévision, pas d'un constat. Elle rappelle qu'un outil acheté n'est pas un résultat.

Pour le calcul des effectifs, trois prudences. L'outil réduit le temps passé par alerte, sans supprimer la présence nécessaire pour décider à trois heures du matin. Il crée du travail : réglage, contrôle d'un échantillon de ses décisions, suivi de ses erreurs. Et si les débutants n'apprennent plus sur les alertes simples, il faut prévoir comment former les experts de dans cinq ans.

On l'essaie donc comme toute mesure : trois mois, un échantillon relu par un humain, le nombre d'alertes graves manquées comparé à la situation antérieure, et un prix par an. Ardelane autorise l'outil à isoler un poste de bureau, et exige un accord humain pour un serveur.

[^c21-isc]: ISC2, [2025 ISC2 Cybersecurity Workforce Study](https://www.isc2.org/Insights/2025/12/2025-ISC2-Cybersecurity-Workforce-Study), décembre 2025.
[^c21-gartner]: Help Net Security, [Gartner: 70% of SOCs will pilot AI agents. Only 15% will see results](https://www.helpnetsecurity.com/2026/09/09/prophet-security-evaluating-ai-soc-agents/), 9 septembre 2026.

---
