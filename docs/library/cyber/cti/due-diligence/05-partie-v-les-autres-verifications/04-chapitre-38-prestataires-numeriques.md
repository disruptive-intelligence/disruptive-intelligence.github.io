---
title: Chapitre 38 — Prestataires numériques
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Due diligence.md
note: Due diligence
up:
- - Due diligence
  - ../index.md
- - Partie V — Les autres vérifications
  - index.md
---

Chaque logiciel en ligne, chaque infogérant et chaque hébergeur est un tiers qui détient une partie de notre système. Les attaquants l'ont compris : une entreprise de services compromise ouvre les portes de tous ses clients.

## 38.1 Classer par ce qu'ils peuvent provoquer

On retient deux critères. **L'accès** : que peut faire ce prestataire chez nous, et à quelles données ? **La dépendance** : combien de temps tenons-nous sans lui ? Un outil de sondage sans donnée sensible n'appelle presque rien. L'infogérant qui administre l'annuaire appelle tout.

## 38.2 Questionner utilement

Les questionnaires de trois cents lignes mesurent la patience du répondant. On en tire plus en demandant quelques preuves : le dernier rapport de test d'intrusion, au moins sa synthèse ; le certificat ISO 27001 **avec son périmètre**, qui ne couvre parfois que le siège ; un rapport SOC 2 de type 2 et la liste des exceptions ; la date du dernier essai de restauration ; le délai contractuel de notification d'un incident ; la liste des sous-traitants ultérieurs. Pour l'hébergement sensible, la qualification SecNumCloud de l'ANSSI apporte une assurance que peu de questionnaires égalent.

Les notes de sécurité calculées depuis l'extérieur par des sociétés spécialisées signalent des négligences visibles. Elles ne voient pas l'intérieur et se trompent parfois de périmètre. On s'en sert pour poser une question, pas pour conclure.

## 38.3 Ce qu'exigent les textes

Le **RGPD** impose de ne recourir qu'à des sous-traitants présentant des garanties suffisantes et de signer un contrat conforme à son article 28. **NIS 2** fait de la sécurité de la chaîne d'approvisionnement une mesure obligatoire pour les entités concernées. **DORA** va plus loin pour le secteur financier : registre de tous les contrats informatiques, évaluation préalable, clauses obligatoires, stratégie de sortie, et surveillance européenne directe des prestataires les plus critiques. Les autorités en ont désigné dix-neuf en décembre 2026, parmi lesquels les grands fournisseurs de cloud, mais aussi des sociétés de conseil, de télécommunications et d'hébergement.[^dora]

Le cours [Gouvernance, risques et conformité (GRC)](../../../gouvernance/gouvernance-risques-et-conformite-grc/index.md) détaille ces régimes, et [Cloud — briques, flux et rattachement](../../../../it/infrastructure/cloud-briques-flux-et-rattachement/index.md) les questions propres à l'hébergement.

## 38.4 Préparer la sortie

La question la plus révélatrice se pose le premier jour : **comment partirons-nous ?** Dans quel format les données seront-elles rendues, en combien de temps, à quel coût ? Un prestataire qui n'a pas de réponse vient de décrire le risque principal.

[^dora]: Autorité bancaire européenne, [désignation des prestataires critiques](https://eba.europa.eu/publications-and-media/press-releases/eba-eiopa-and-esma-designate-19-ict-third-party-providers-critical-based-their-2026-dora-designation), 16 décembre 2026.
