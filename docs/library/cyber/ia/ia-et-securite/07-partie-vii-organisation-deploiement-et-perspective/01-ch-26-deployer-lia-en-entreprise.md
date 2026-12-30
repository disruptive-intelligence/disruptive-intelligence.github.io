---
title: Ch.26 — Déployer l’IA en entreprise
source: Cyber/09 IA & sécurité/IA et sécurité.md
note: IA et sécurité
up:
- - IA et sécurité
  - ../index.md
- - Partie VII — Organisation, déploiement et perspectives
  - index.md
---

phases, gates, conduite du changement et overreliance

## 26.1 Le déploiement itératif

Le déploiement d’un système IA en entreprise suit un cycle itératif : cadrage (définition du besoin, évaluation de faisabilité, classification du risque), POC (preuve de concept technique — « est-ce que ça fonctionne ? »), pilote (test en conditions réelles avec un groupe restreint d’utilisateurs — « est-ce que ça fonctionne pour les utilisateurs ? »), production (déploiement complet avec monitoring — « est-ce que ça tient ? »), scaling (extension à d’autres équipes, cas d’usage adjacents), et run (exploitation continue, maintenance, mise à jour).

Chaque transition entre phases est une gate de sécurité (voir Ch.14). Le passage direct du POC à la production — fréquent dans les projets IA poussés par le COMEX — est une des principales causes d’incidents.

## 26.2 Overreliance et facteur humain

L’intégration de l’IA dans les processus métier modifie le comportement des utilisateurs de façon profonde et souvent sous-estimée.

**L’automation bias** fait que les utilisateurs tendent à suivre les recommandations de l’IA même quand elles sont manifestement incorrectes, simplement parce que « la machine l’a dit ». Pour le module de fraude de NovaSanté, cela signifie que les gestionnaires risquent de valider un scoring IA sans vérification, manquant des faux négatifs ou confirmant des faux positifs.

**La surconfiance dans les réponses** du RAG est le pendant de l’automation bias pour l’IA générative : le gestionnaire qui reçoit une réponse fluide et bien sourcée de l’assistant a tendance à la prendre pour argent comptant sans vérifier les sources citées. Si la réponse est une hallucination (ou pire, le résultat d’un RAG poisoning), l’absence de vérification humaine transforme une erreur IA en erreur métier.

**L’effondrement de la vigilance** se produit quand les utilisateurs, habitués à ce que l’IA fonctionne correctement 95 % du temps, cessent de vérifier systématiquement. Les 5 % restants — qui incluent les cas les plus critiques et les plus subtils — ne sont plus rattrapés.

**La fatigue de validation** est le risque associé au human-in-the-loop : si l’agent help desk demande une validation humaine pour chaque action AD, et que 99 % des actions sont légitimes, le validateur va finir par approuver automatiquement sans lire — annulant l’effet du contrôle. La parade : automatiser ce qui est réversible et peu risqué, et réserver la validation aux rares actions qui comptent.

**Le transfert de responsabilité implicite** se produit quand les utilisateurs considèrent que la responsabilité d’une décision a été transférée au système IA : « ce n’est pas moi qui ai décidé, c’est l’IA ». En réalité, l’utilisateur (et l’entreprise) restent responsables des décisions prises sur la base des sorties de l’IA.

Les contre-mesures commencent par la **formation**, explicite et répétée, à la faillibilité de l’IA, avec des exemples d’erreurs réelles de l’outil. L’**interface** compte autant : elle présente les sorties comme des suggestions, avec leurs sources visibles, et non comme des certitudes.

L’organisation du contrôle aide aussi à rester attentif. On fait tourner les validateurs, on glisse des erreurs volontaires dans les contrôles pour mesurer l’attention, et l’on évalue la capacité de détection humaine sans l’IA.

## 26.3 Conduite du changement

L’IA modifie les processus, les rôles et les responsabilités. La résistance au changement est normale et doit être gérée activement. Les facteurs de succès incluent l’implication des utilisateurs dès le cadrage (pas de déploiement « top-down » sans consultation), la transparence sur les capacités et les limites de l’IA (ne pas survendre), la formation pratique (pas seulement théorique), le support dédié pendant la phase de transition, et les quick wins visibles (démontrer la valeur ajoutée rapidement pour créer l’adhésion).

-----
