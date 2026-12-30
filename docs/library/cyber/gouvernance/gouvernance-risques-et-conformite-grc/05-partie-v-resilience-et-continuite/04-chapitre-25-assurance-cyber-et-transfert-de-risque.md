---
title: Chapitre 25 — Assurance cyber et transfert de risque
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Gouvernance, risques et conformité (GRC).md
note: Gouvernance, risques et conformité (GRC)
up:
- - Gouvernance, risques et conformité (GRC)
  - ../index.md
- - Partie V — Résilience et continuité
  - index.md
---

## 25.1 Ce que l'assurance couvre

L'assurance cyber est une option de traitement du risque résiduel. Un contrat combine en général deux volets. Les **dommages subis** par l'assuré comprennent l'interruption d'activité, les frais de réponse à incident, la reconstitution des données, la notification des personnes et la gestion de crise. La **responsabilité civile** couvre les réclamations de tiers et les frais de défense. Certains contrats prévoient aussi un volet sur la cyber-extorsion.

Le service qui accompagne le contrat vaut parfois plus que l'indemnité. Une petite structure y trouve un numéro d'urgence, un juriste et une équipe technique qu'elle n'aurait pas su réunir un samedi. On vérifie toutefois qui choisit le prestataire : si l'assureur impose le sien, il doit être connu du plan de réponse à incident.

## 25.2 Souscrire : le questionnaire comme mini-audit

L'assureur demande des informations, parfois un audit, puis fixe la prime, la franchise et les plafonds. Les prérequis sont devenus un standard de fait : authentification multifacteur, EDR déployé, sauvegardes immuables et testées, plan de réponse formalisé, segmentation, gestion des correctifs.

Le questionnaire se remplit avec la même rigueur qu'un audit. Répondre « oui » à « la MFA est-elle déployée sur tous les accès distants ? » alors qu'il reste une exception peut permettre à l'assureur de contester la garantie après un sinistre. En droit français, une fausse déclaration intentionnelle peut entraîner la nullité du contrat, et une inexactitude de bonne foi réduire l'indemnité. On écrit donc « oui, sauf tel système, avec telle compensation », et l'on conserve la réponse avec ses preuves.

## 25.3 Les exclusions et les conditions

- **La guerre et les attaques étatiques.** Depuis le 31 mars 2023, le marché Lloyd's demande à ses assureurs d'exclure clairement les attaques soutenues par un État qui affectent gravement son fonctionnement. La difficulté est l'attribution : qui décide, et avec quelle preuve ?
- **Les amendes administratives.** Leur prise en charge est en général exclue, et leur assurabilité est très contestée en droit français.
- **Le non-respect des mesures déclarées**, qui renvoie au questionnaire.
- **Les faits antérieurs** à la souscription, alors qu'un attaquant peut être présent depuis des mois.
- **Le plafond et la franchise en temps**, par exemple une interruption indemnisée seulement après douze heures.

S'y ajoute une condition fixée par la loi. Depuis 2023, l'indemnisation des pertes causées par une atteinte à un système d'information suppose que la victime, personne morale ou professionnel, dépose **plainte dans les 72 heures** après avoir eu connaissance de l'atteinte[^c25-plainte]. Une pré-plainte ne suffit pas. Ce délai court en même temps que celui de la CNIL, et il figure donc dans la première page du plan de crise.

## 25.4 L'articulation avec la gestion des risques

L'assurance couvre le risque financier qui reste **après** la réduction. Elle ne rend ni les données, ni les clients, ni la confiance. Pour décider du montant, on part des scénarios chiffrés du registre : si l'arrêt de la plateforme pendant dix jours coûte 3 M€, un plafond de 500 K€ rassure sans protéger. Pour une administration, les règles d'achat public et la capacité de l'État à être son propre assureur changent l'analyse, mais la question reste la même : qui paiera, et avec quel argent ?

> **📊 COMPLIANCE — Épisode 6**
>
> À M11, Néoforma remplit son premier questionnaire d'assurance. Le commercial de l'assureur attend des « oui » partout. Marine en écrit 41 sur 44 et détaille les trois autres : deux comptes de service sans MFA, un site distant sans EDR et une restauration partiellement échouée au dernier test.
>
> L'assureur accepte le dossier, avec un délai de 90 jours pour corriger les trois points et une prime majorée jusque-là. Le directeur financier s'étonne que l'on ait « payé pour avoir été honnête ». Marine lui montre la clause de déclaration, puis le montant du plafond. La discussion s'arrête là, et les trois points sont corrigés en 60 jours.

[^c25-plainte]: [Article L. 12-10-1 du code des assurances](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000047052970), créé par la loi n° 2023-22 du 24 janvier 2023. Une évolution du délai a été évoquée début 2026 : vérifier la version en vigueur.

---
