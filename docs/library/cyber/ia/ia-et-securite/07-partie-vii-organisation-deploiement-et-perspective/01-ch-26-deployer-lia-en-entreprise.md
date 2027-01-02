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

**Le POC mérite une méfiance particulière.** Il est monté vite, par des personnes motivées, avec de vraies données « juste pour voir », sur un serveur ouvert le temps d’une démonstration. Puis la démonstration plaît, on l’ouvre à une deuxième équipe, et le provisoire s’installe. Trois règles suffisent à éviter ce scénario. Un POC utilise des données fictives ou publiques. Il a une **date d’extinction** fixée le premier jour. Et il ne devient jamais la production : on la reconstruit, en gardant les enseignements et non les serveurs.

**Il faut aussi savoir arrêter.** Un système d’IA vieillit : le modèle est retiré par son éditeur, les documents se périment, l’usage tombe. Sa fin se prépare comme son lancement. On révoque les identités, on détruit l’index et les journaux selon les durées prévues, on récupère ses données chez le fournisseur, et l’on prévient les utilisateurs. Un assistant oublié, encore connecté à la moitié du système d’information, est un cadeau pour le prochain intrus.

## 26.2 Overreliance et facteur humain

L’intégration de l’IA dans les processus métier modifie le comportement des utilisateurs de façon profonde et souvent sous-estimée.

**L’automation bias** fait que les utilisateurs tendent à suivre les recommandations de l’IA même quand elles sont manifestement incorrectes, simplement parce que « la machine l’a dit ». Pour le module de fraude de NovaSanté, cela signifie que les gestionnaires risquent de valider un scoring IA sans vérification, manquant des faux négatifs ou confirmant des faux positifs.

**La surconfiance dans les réponses** du RAG est le pendant de l’automation bias pour l’IA générative : le gestionnaire qui reçoit une réponse fluide et bien sourcée de l’assistant a tendance à la prendre pour argent comptant sans vérifier les sources citées. Si la réponse est une hallucination (ou pire, le résultat d’un RAG poisoning), l’absence de vérification humaine transforme une erreur IA en erreur métier.

**L’effondrement de la vigilance** se produit quand les utilisateurs, habitués à ce que l’IA réponde juste, disons dix-neuf fois sur vingt, cessent de vérifier. La vingtième réponse n’est plus rattrapée. Or le taux de réussite ne dit rien de sa gravité : elle peut porter sur une faute d’accord comme sur un refus de remboursement.

**La fatigue de validation** est le risque associé au human-in-the-loop : si l’agent help desk demande une validation humaine pour chaque action AD, et que 99 % des actions sont légitimes, le validateur va finir par approuver automatiquement sans lire — annulant l’effet du contrôle. La parade : automatiser ce qui est réversible et peu risqué, et réserver la validation aux rares actions qui comptent.

**Le transfert de responsabilité implicite** se produit quand les utilisateurs considèrent que la responsabilité d’une décision a été transférée au système IA : « ce n’est pas moi qui ai décidé, c’est l’IA ». En réalité, l’utilisateur (et l’entreprise) restent responsables des décisions prises sur la base des sorties de l’IA.

Les contre-mesures commencent par la **formation**, explicite et répétée, à la faillibilité de l’IA, avec des exemples d’erreurs réelles de l’outil. L’**interface** compte autant : elle présente les sorties comme des suggestions, avec leurs sources visibles, et non comme des certitudes.

L’organisation du contrôle aide aussi à rester attentif. On fait tourner les validateurs, on glisse des erreurs volontaires dans les contrôles pour mesurer l’attention, et l’on évalue la capacité de détection humaine sans l’IA.

## 26.3 Conduite du changement

L’IA modifie les processus, les rôles et les responsabilités. La résistance au changement est normale et doit être gérée activement. Les facteurs de succès incluent l’implication des utilisateurs dès le cadrage (pas de déploiement « top-down » sans consultation), la transparence sur les capacités et les limites de l’IA (ne pas survendre), la formation pratique (pas seulement théorique), le support dédié pendant la phase de transition, et les quick wins visibles (démontrer la valeur ajoutée rapidement pour créer l’adhésion).

**Écouter les réticences fait partie du travail de sécurité.** Une personne qui affirme que l’outil « raconte n’importe quoi » sur tel type de dossier fournit gratuitement un résultat de test. Une autre, qui craint d’être remplacée, ne signalera jamais une erreur si elle pense que cela se retournera contre elle. Le ton des premières semaines décide donc en grande partie de la qualité des remontées pour les années suivantes.

**Former sur ses propres erreurs marque davantage que toute présentation.** On montre aux utilisateurs cinq réponses fausses de leur assistant, prises dans leur métier, et on leur demande de trouver ce qui cloche. L’exercice dure vingt minutes. Il installe le bon réflexe, celui de se demander d’où vient l’information, bien mieux qu’une liste de consignes.

## 26.4 Quand les personnes s’attachent à l’outil

Un sujet plus discret apparaît avec les assistants qui parlent, se souviennent et complimentent. Certaines personnes leur confient des difficultés personnelles, un conflit avec un responsable, un problème de santé. D’autres finissent par préférer l’avis de la machine à celui d’un collègue, parce qu’elle est toujours disponible et rarement en désaccord.

Pour l’entreprise, trois conséquences sont à prendre au sérieux. Ces confidences sont des données très sensibles, conservées dans des journaux que des administrateurs peuvent lire. La complaisance des modèles, leur tendance à approuver ce que dit l’utilisateur, dégrade les décisions quand elle passe pour une seconde opinion. Et une personne en détresse a besoin d’un humain : l’assistant interne doit savoir orienter vers un interlocuteur réel, et ne jamais jouer ce rôle.

Quelques choix de conception aident. L’assistant adopte un ton professionnel, sans prénom affectueux ni démonstration d’émotion. Il rappelle que les échanges sont conservés. Et sa consigne lui demande de signaler un désaccord argumenté plutôt que de conforter.

-----
