---
title: Partie VIII — Gouverner
source: Cyber/05 Hardening/Applications/Chaîne logicielle et CI-CD.md
note: Chaîne logicielle et CI-CD
up:
- - Chaîne logicielle et CI-CD
  - index.md
---

## Chapitre 29 — Ce que demande la loi

### 29.1 Le Cyber Resilience Act

Le règlement (UE) 2024/2847 s'applique aux **produits comportant des éléments numériques** mis sur le marché européen : logiciels, objets connectés, applications. Les services purement en ligne relèvent plutôt de NIS 2, avec des cas limites à faire examiner par un juriste.

| Date | Ce qui s'applique |
|---|---|
| 11 septembre 2026 | Signalement des vulnérabilités activement exploitées et des incidents graves |
| 11 décembre 2027 | Ensemble des exigences : sécurité dès la conception, inventaire des composants, mises à jour pendant la durée de support, documentation, marquage CE |

Le signalement suit trois temps : alerte sous vingt-quatre heures, notification sous soixante-douze heures, rapport final au plus tard quatorze jours après la mise à disposition d'un correctif pour une vulnérabilité, ou un mois après la notification pour un incident.[^cra29]

Le règlement impose au fabricant une **diligence** à l'égard des composants qu'il intègre, y compris libres. Il traite à part les bénévoles : celui qui publie du code libre sans activité commerciale n'est pas un fabricant. Les fondations qui soutiennent durablement des projets, appelées *stewards*, ont des obligations allégées, à compter de décembre 2027.

### 29.2 Le reste

NIS 2, transposée en France par la loi Résilience de décembre 2026, cite la sécurité de la chaîne d'approvisionnement parmi les mesures obligatoires. DORA impose au secteur financier un registre de ses prestataires informatiques. [Gouvernance, risques et conformité (GRC)](../../gouvernance/gouvernance-risques-et-conformite-grc/index.md) présente ces textes.

[^cra29]: Commission européenne, [*Cyber Resilience Act, reporting obligations*](https://digital-strategy.ec.europa.eu/en/policies/cra-reporting) ; [règlement (UE) 2024/2847](https://eur-lex.europa.eu/eli/reg/2024/2847/oj).

---


## Chapitre 30 — Une feuille de route réaliste

### 30.1 La première semaine

Ces gestes ne demandent aucun achat et ferment les portes les plus utilisées.

- [ ] chercher `pull_request_target` et `workflow_run` dans tous les dépôts, publics **et** privés ;
- [ ] mettre les permissions par défaut des workflows en lecture seule ;
- [ ] exiger un second facteur résistant à l'hameçonnage pour le dépôt et le registre ;
- [ ] remplacer `npm install` par `npm ci`, ou l'équivalent, dans toutes les chaînes ;
- [ ] imposer un délai d'âge de trois à sept jours aux nouvelles versions ;
- [ ] lister les jetons permanents et supprimer ceux que personne ne revendique.

### 30.2 Le premier trimestre

Séparer construire et publier. Passer à l'identité fédérée. Figer les modules externes et activer le verrou des workflows. Protéger toutes les branches et étiquettes qui déclenchent une publication. Installer le miroir interne. Analyser l'historique à la recherche de secrets. Faire l'exercice du chapitre 28.

### 30.3 L'année

Produire inventaires et attestations. Vérifier à l'entrée de la production, en observation puis en blocage. Limiter les sorties réseau des machines de construction. Brancher les journaux sur la surveillance. Aider deux projets libres dont on dépend.

### 30.4 Mesurer

| Indicateur | Visée |
|---|---|
| Temps pour répondre à « sommes-nous touchés ? » | Moins de dix minutes |
| Workflows où du code externe côtoie un secret | Zéro |
| Jetons permanents capables de publier ou de déployer | Zéro |
| Part des modules externes figés | 100 % |
| Part des déploiements dont la provenance est vérifiée | En hausse, jusqu'au blocage |
| Délai pour déployer un correctif urgent | Moins d'une journée |

La dernière ligne équilibre les autres. Une chaîne très sûre et trop lente laisse les failles connues ouvertes.

### 30.5 Garder la confiance des développeurs

Aucune de ces mesures ne tient si l'équipe la contourne. On les introduit donc avec elle : des modèles de workflow prêts à copier, un miroir plus rapide que l'original, un message d'erreur qui dit quoi faire. On mesure le temps perdu et l'on s'en excuse quand il augmente. Une règle que tout le monde comprend est appliquée le vendredi à 18 heures. Les autres, non.

> **Fil rouge, épilogue**
>
> En décembre, un hôpital envoie à Cadence un questionnaire de quatre-vingts questions sur sa chaîne logicielle. L'année précédente, le même document avait occupé trois personnes pendant deux semaines. Nour répond en une après-midi.
>
> Question 71 : « Une personne seule peut-elle mettre du code en production ? »
>
> Elle écrit : *Non. Nous avons essayé.*

---
