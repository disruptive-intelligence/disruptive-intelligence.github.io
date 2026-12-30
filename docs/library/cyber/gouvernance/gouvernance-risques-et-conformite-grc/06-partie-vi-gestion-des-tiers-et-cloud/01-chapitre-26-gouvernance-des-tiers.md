---
title: Chapitre 26 — Gouvernance des tiers
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Gouvernance, risques et conformité (GRC).md
note: Gouvernance, risques et conformité (GRC)
up:
- - Gouvernance, risques et conformité (GRC)
  - ../index.md
- - Partie VI — Gestion des tiers et cloud
  - index.md
---

évaluation, scoring et surveillance

*Ce chapitre couvre la gouvernance des tiers : évaluation, notation, surveillance continue. Les clauses contractuelles et la dimension juridique sont au Ch.21.*

## 26.1 Pourquoi les tiers inquiètent

Les prestataires ont accès aux systèmes et aux données, et leurs compromissions comptent parmi les plus dévastatrices. SolarWinds a montré qu'une mise à jour légitime pouvait transporter une porte dérobée chez des milliers de clients. Cloud Hopper a montré qu'un infogérant compromis donnait accès à toute sa clientèle. Dans les deux cas, les victimes avaient des défenses correctes : l'attaquant est passé par quelqu'un en qui elles avaient confiance.

NIS 2 en tire les conséquences et impose explicitement la prise en compte de la chaîne d'approvisionnement. ReCyF y consacre son troisième objectif, la maîtrise de l'écosystème. Le RGPD l'exigeait déjà pour les données personnelles, et DORA va plus loin encore pour la finance.

## 26.2 Classer pour doser l'effort

Une entreprise de taille moyenne compte des centaines de fournisseurs. Les évaluer tous avec la même exigence revient à n'en évaluer aucun sérieusement. On les classe donc selon deux critères : à quoi ont-ils accès, et que se passe-t-il s'ils s'arrêtent ?

| Niveau | Profil | Exemples | Exigences |
|---|---|---|---|
| **Critique** | Accès à des données sensibles ou à des systèmes critiques, ou service irremplaçable à court terme | Hébergeur, infogérant, éditeur de l'ERP | PAS complet, certification ou audit, délais contractuels renforcés, revue annuelle, plan de sortie |
| **Important** | Accès au système d'information ou à des données internes | Prestataire de développement, support | Questionnaire structuré, clauses contractuelles, revue tous les deux ans |
| **Standard** | Ni accès, ni données sensibles | Fournitures, nettoyage | Clauses de base, RGPD si des données personnelles sont traitées |

La classification réserve des surprises. Le prestataire de nettoyage figure en bas de la liste, sauf s'il détient les clés de la salle serveur. L'éditeur du petit outil de prise de rendez-vous paraît secondaire, jusqu'à ce que l'on remarque qu'il lit tous les agendas de la direction.

## 26.3 Évaluer avant de signer

L'évaluation a lieu **avant** la signature. Ensuite, le rapport de force est inversé. Le questionnaire couvre la gouvernance, les accès, le chiffrement, la gestion des incidents, la continuité, les certifications et la sous-traitance éventuelle. L'annexe B en donne une version courte.

Un questionnaire ne vaut que ce que valent ses preuves. Trente questions accompagnées de cinq justificatifs apprennent plus que trois cents cases cochées. Quelques demandes sont très révélatrices : la date et le résultat du dernier test de restauration, la synthèse du dernier test d'intrusion, la liste des sous-traitants ultérieurs, l'historique des incidents des deux dernières années. Un fournisseur qui répond « nous n'avons jamais eu d'incident » n'a sans doute jamais regardé.

Les **certifications** se lisent, elles ne se comptent pas. ISO 27001 vaut pour son périmètre. Un rapport SOC 2 de type I décrit les contrôles à une date donnée, un type II vérifie leur fonctionnement pendant plusieurs mois, et ce sont les exceptions notées par l'auditeur qui méritent la lecture. HDS et SecNumCloud portent sur des activités ou des services précis.

## 26.4 Surveiller dans la durée

Un fournisseur évalué une fois et oublié ne l'est plus du tout au bout de deux ans. La surveillance combine une revue annuelle des fournisseurs critiques, le suivi des certificats (expiration, retrait, changement de périmètre), la veille sur leurs incidents publics et l'examen de leurs changements : rachat, nouveau sous-traitant, déménagement d'un datacenter.

Les notations externes, comme SecurityScorecard ou BitSight, observent ce qui est visible depuis Internet. Elles aident à un premier tri et signalent une dégradation. Elles ignorent tout de l'organisation interne et confondent parfois des adresses, ce qui les rend insuffisantes pour une décision.

Le **registre des tiers** rassemble le fournisseur, le service, son niveau, les accès accordés, les données concernées, les certificats, la date de la dernière revue et de la prochaine, le responsable interne. Croisé avec la liste des comptes, il répond en quelques minutes à la question qui se pose lorsqu'un prestataire annonce une compromission : par où peut-il entrer chez nous, et comment le couper ?

## 26.5 Prévoir la sortie et la défaillance

Tout fournisseur critique a un plan de sortie : où récupère-t-on les données, dans quel format, en combien de temps, vers qui ? On le teste au moins une fois, avec un export réel. On prépare aussi la défaillance brutale, par faillite ou par rançongiciel. La procédure tient sur une page : désactiver les comptes et les tunnels, chercher les connexions récentes, changer les secrets partagés, prévenir les métiers et passer en mode dégradé.

La **concentration** est un risque distinct. Cinq services loués à cinq éditeurs différents peuvent dépendre du même hébergeur. L'organisation croit avoir réparti ses risques alors qu'une seule panne les emporterait tous.

---
