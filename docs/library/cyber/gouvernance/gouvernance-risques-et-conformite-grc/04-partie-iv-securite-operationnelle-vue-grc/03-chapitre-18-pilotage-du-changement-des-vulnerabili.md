---
title: Chapitre 18 — Pilotage du changement, des vulnérabilités et du patching
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Gouvernance, risques et conformité (GRC).md
note: Gouvernance, risques et conformité (GRC)
up:
- - Gouvernance, risques et conformité (GRC)
  - ../index.md
- - Partie IV — Sécurité opérationnelle vue GRC
  - index.md
---

*Ce chapitre reste à l'angle du pilotage : politique, délais, arbitrage, exceptions. Les détails techniques figurent dans les cours « Vulnerability management & intelligence » et « Maintien en condition de sécurité » de la bibliothèque.*

## 18.1 La gestion des changements

Une bonne partie des incidents ne vient pas d'un attaquant, mais d'une modification mal préparée. La **gestion des changements** fait passer toute intervention sur le système d'information par un même chemin : demande, analyse d'impact, approbation, réalisation, vérification.

Du point de vue de la sécurité, trois questions suffisent à filtrer l'essentiel. Ce changement ouvre-t-il une nouvelle porte, par exemple un service exposé ou un droit élargi ? Oblige-t-il à revoir l'analyse de risques ? Affecte-t-il l'homologation ? On classe ensuite les changements en trois familles. Les changements **standards**, répétitifs et maîtrisés, sont approuvés une fois pour toutes. Les changements **normaux** passent en comité. Les changements **urgents**, comme un correctif critique à deux heures du matin, suivent une procédure accélérée avec un accord oral d'une personne désignée, puis une documentation le lendemain. Si les urgences deviennent majoritaires, le processus normal est trop lent et c'est lui qu'il faut réparer.

## 18.2 La politique de correctifs

La politique fixe des délais, un responsable et une façon de mesurer. Des délais courants sont de 48 heures pour une vulnérabilité critique exposée, de 15 jours pour une vulnérabilité élevée, de 30 jours pour une vulnérabilité moyenne et d'un trimestre pour le reste.

Un délai se compte à partir d'un point précis, et cette précision évite des discussions sans fin : la publication du correctif, sa détection par l'outil ou l'ouverture du ticket ? La politique le dit. Elle désigne aussi ceux qui autorisent l'interruption de service nécessaire, car c'est là que les retards se forment. Une fenêtre de maintenance mensuelle, négociée une fois avec les métiers, vaut mieux que douze négociations.

La gravité technique n'est pas le seul critère. Les vulnérabilités effectivement exploitées passent devant les autres, quel que soit leur score. La CISA américaine a consacré cette approche en juin 2026 avec la directive BOD 26-04, qui fixe des délais de 3, 14 ou 60 jours selon des critères de risque, notamment l'exploitation observée et l'exposition[^c18-bod]. Elle ne s'impose qu'aux agences fédérales des États-Unis, mais fournit un modèle utile pour écrire sa propre règle.

Quand un système ne peut pas être corrigé, on revient au processus d'exception du chapitre 14 : isolement, surveillance renforcée, échéance, signature. Le suivi porte sur la part des correctifs appliqués dans les délais et sur l'âge des retards.

## 18.3 L'obsolescence, un risque de direction

Un logiciel qui n'est plus soutenu par son éditeur accumule des vulnérabilités qui ne seront jamais corrigées. L'obsolescence se voit venir des années à l'avance, et pourtant elle surprend. La gouvernance tient une liste des versions en service avec leur date de fin de support, et la présente à la direction dix-huit mois à deux ans avant l'échéance, avec trois options chiffrées : migrer, payer un support étendu ou isoler en acceptant le risque. C'est un sujet budgétaire bien plus que technique.

## 18.4 L'assurance vue du pilotage

Les prérequis des assureurs sont devenus un socle de fait : authentification multifacteur, EDR, sauvegardes immuables, plan de réponse à incident, segmentation. Le questionnaire de souscription est un petit audit gratuit, qui révèle des écarts. L'assurance couvre une partie du risque résiduel après réduction ; elle ne remplace pas les mesures (Ch.25).

[^c18-bod]: CISA, [BOD 26-04, Prioritizing Security Updates Based on Risk](https://www.cisa.gov/news-events/directives/bod-26-04-prioritizing-security-updates-based-risk), juin 2026.

---
