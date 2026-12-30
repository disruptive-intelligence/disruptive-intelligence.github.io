---
title: 'Chapitre 31 — Cas complet : construction d''un programme de sécurité de 0 (synthèse COMPLIANCE)'
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Gouvernance, risques et conformité (GRC).md
note: Gouvernance, risques et conformité (GRC)
up:
- - Gouvernance, risques et conformité (GRC)
  - ../index.md
- - Partie VII — Maturité, programme et cas de synthèse
  - index.md
---

*Synthèse du fil rouge : dix-huit mois de construction du programme de sécurité de Néoforma.*

## 31.1 Les quatre temps du programme

**M0 à M3, les fondations.** Marine est nommée RSSI et rattachée au directeur général. L'état des lieux donne 40 % de couverture des CIS Controls IG1. La PSSI est rédigée en quinze pages et signée, le comité de sécurité se réunit, un DPO est désigné. Les premières mesures démarrent sans attendre l'analyse complète : authentification multifacteur, EDR, sauvegardes immuables. L'étude EBIOS RM commence en parallèle.

**M3 à M6, l'analyse et la conformité.** L'étude dégage trois scénarios critiques, et le COMEX signe le plan de traitement. Le registre RGPD recense douze traitements, une AIPD est réalisée pour la plateforme. Un plan d'assurance sécurité est demandé aux trois sous-traitants critiques, et la migration vers un hébergeur HDS est lancée. La première campagne de phishing donne 34 % de clics.

**M6 à M12, la mise en œuvre.** Le plan de traitement avance jusqu'à 85 %. Le PCA et le PRA sont construits et testés, avec un premier échec partiel, corrigé. Les audits internes commencent. La déclaration d'applicabilité retient 78 mesures, dont 64 sont en place. Un test d'intrusion conduit à corriger trois vulnérabilités. L'homologation de la plateforme est signée sous réserve et l'assurance est souscrite.

**M12 à M18, la certification et la maturité.** L'étape 1 de l'audit ISO 27001 relève deux non-conformités mineures, corrigées. L'étape 2 conduit à la certification. Le premier exercice de crise révèle qu'aucun message type n'existait ; ils sont rédigés. Les réserves de l'homologation sont levées dans le délai prévu.

## 31.2 Le bilan chiffré

| Indicateur | M0 | M18 |
|---|---:|---:|
| Couverture des CIS Controls IG1 | 40 % | 82 % |
| Taux de clic aux simulations | 34 % | 8 % |
| Taux de signalement | 4 % | 41 % |
| Couverture de l'EDR | 60 % | 100 % |
| Risques critiques ouverts | 3 | 0 |
| Dernier test de restauration réussi | Jamais | Moins de 3 mois |
| Certification ISO 27001 | Non | Oui |
| Hébergement certifié HDS | Non | Oui |

## 31.3 Ce qui a mal tourné, et ce que Marine referait autrement

Un récit de réussite n'apprend rien s'il cache ses ratés. Trois méritent d'être racontés.

Le premier déploiement de l'authentification multifacteur a été annoncé un vendredi pour le lundi. Le support a reçu 400 appels, et la direction commerciale a exigé une suspension. Marine a repris par groupes de cinquante personnes, avec un correspondant dans chaque service, et le déploiement a duré six semaines au lieu de trois. Il a tenu.

Le comité de sécurité est devenu, au quatrième mois, une réunion d'information où personne ne décidait. Elle a supprimé les présentations et imposé un ordre du jour composé uniquement de décisions à prendre. La durée a été divisée par deux.

Enfin, elle a sous-estimé la charge des équipes. La même personne portait la segmentation, le PRA et la migration de l'hébergeur. C'est la segmentation qui a glissé, d'où l'une des deux réserves de l'homologation. Un plan se bâtit aussi à partir des heures disponibles.

---
