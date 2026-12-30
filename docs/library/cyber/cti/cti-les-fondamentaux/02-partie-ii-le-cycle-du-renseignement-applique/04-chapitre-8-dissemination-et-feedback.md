---
title: Chapitre 8 — Dissémination et feedback
source: Cyber/01 CTI & renseignement/Menace cyber/CTI — les fondamentaux.md
note: CTI — les fondamentaux
up:
- - CTI — les fondamentaux
  - ../index.md
- - Partie II — Le cycle du renseignement appliqué
  - index.md
---

## 8.1 Atteindre le bon public au bon moment

Le produit CTI le plus brillant est inutile s'il n'atteint pas son audience. La dissémination est la phase qui connecte le renseignement à l'action.

Les formats par audience : **IoC feed automatisé** (→ SIEM, EDR, pare-feu — format STIX/TAXII, intégration API, scoring automatique), **note tactique avec règles Sigma** (→ analystes SOC, hunters — format document technique avec détections prêtes à déployer), **briefing opérationnel** (→ IR lead, SOC manager — format présentation orale ou note de 2-3 pages), **note stratégique** (→ RSSI, direction, board — format rapport de 5-10 pages sans jargon), **flash alert** (→ toute l'équipe sécurité — format 1 page, urgence, actions immédiates).

## 8.2 Le TLP (Traffic Light Protocol)

Le TLP encadre la diffusion du renseignement partagé. Sa version 2.0 comporte quatre étiquettes et une variante.[^tlp] **TLP:RED** : pour les seules personnes présentes dans l'échange. **TLP:AMBER** : pour les personnes qui ont besoin d'en connaître dans l'organisation du destinataire *et chez ses clients*, afin qu'ils puissent se protéger. **TLP:AMBER+STRICT** : pour l'organisation du destinataire uniquement. **TLP:GREEN** : pour la communauté, sans publication ouverte. **TLP:CLEAR** : diffusion libre.

**La différence qui piège les prestataires.** Une société de services reçoit un bulletin en TLP:AMBER. Elle peut en informer ses clients concernés. Si le même bulletin porte la mention TLP:AMBER+STRICT, elle ne le peut plus, même si l'un d'eux est directement menacé. Dans ce cas, on ne contourne pas l'étiquette. On rappelle l'émetteur et l'on demande une version diffusable. La réponse arrive souvent dans l'heure.

L'erreur courante : sur-classifier en TLP:RED par excès de prudence. Résultat : l'information ne circule pas, et les organisations qui auraient pu se protéger ne sont pas informées. L'analyste doit appliquer le niveau TLP minimum nécessaire pour protéger la source sans bloquer l'utilité du renseignement.

## 8.3 Le feedback — la boucle la plus importante

Le feedback est la phase qui ferme le cycle et qui est la plus systématiquement négligée. Le SOC signale que les IoC d'un feed génèrent 80 % de faux positifs → la CTI réévalue le scoring du feed. L'IR signale que les TTP d'un rapport ne correspondent pas à ce qu'il observe sur le terrain → la CTI réévalue l'attribution ou identifie un nouveau cluster. Le RSSI signale que les rapports stratégiques sont trop techniques pour le board → la CTI ajuste le format. Le hunting signale qu'une hypothèse CTI a produit un résultat positif (ou négatif) → la CTI met à jour le profil d'acteur.

Sans feedback, le cycle est cassé : la CTI produit dans le vide, les consommateurs reçoivent du renseignement non calibré, et la qualité se dégrade.

**Obtenir un retour sans ennuyer personne.** Un questionnaire de quinze lignes ne reçoit jamais de réponse. Deux questions au bas de chaque note en obtiennent : « Cela vous a-t-il servi ? » et « Qu'avez-vous fait ensuite ? » Ajoutez un quart d'heure mensuel avec le SOC, où l'on regarde les cinq dernières alertes issues de vos indicateurs. Vous apprendrez plus en écoutant l'analyste de nuit soupirer devant un faux positif qu'en lisant un tableau de bord.

[^tlp]: FIRST, [Traffic Light Protocol 2.0](https://www.first.org/tlp/).

---
