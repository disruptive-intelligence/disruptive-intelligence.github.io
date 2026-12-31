---
title: Ch.11 — Politique d’usage IA et gouvernance
source: Cyber/09 IA & sécurité/IA et sécurité.md
note: IA et sécurité
up:
- - IA et sécurité
  - ../index.md
- - Partie III — Sécuriser le déploiement
  - index.md
---

## 11.1 La politique d’usage IA

La politique d’usage IA est le document fondateur de la gouvernance IA de l’entreprise. Elle n’est pas un document isolé — elle s’intègre dans la PSSI existante comme une extension couvrant les risques spécifiques de l’IA.

Son contenu minimum commence par le **périmètre** : IA internes, services externes, agents, assistants de code, shadow AI. Il classe ensuite les **données** par type de modèle, en précisant ce qui peut aller vers un modèle cloud, un modèle interne, ou aucun modèle.

Les **interdictions explicites** doivent être peu nombreuses et sans ambiguïté : pas de données de santé dans un service sans contrat ni hébergement conformes, pas d’identifiants dans un prompt, pas de code généré exécuté sans revue.

Les **agents** méritent leur propre paragraphe : qui peut en créer, quels outils leur brancher, quelles actions exigent une validation. Un agent personnel relié à la messagerie est un nouvel accès au SI, et doit être traité comme tel.

La politique fixe aussi les **responsabilités** (qui valide un cas d’usage, qui répond de la sécurité, de la conformité, du suivi) et le passage obligatoire par une **gate** avant tout déploiement (ch. 14). Elle indique enfin où **signaler** une erreur ou une fuite, sans crainte de sanction pour un signalement rapide. Les sanctions prévues pour le reste s’alignent sur le règlement intérieur.

La politique doit être pragmatique, pas prohibitive. Une politique qui interdit tout pousse au shadow AI. Une politique qui autorise sous conditions, avec des alternatives internes, est respectée.

**Une règle ne vaut que si l’on peut la suivre un mardi à 17 heures.** C’est le test à faire passer à chaque phrase. « Ne pas transmettre de données sensibles à une IA » échoue, car personne ne sait où commence le sensible. « Un courrier de client peut être résumé dans l’assistant interne, jamais dans un service grand public » réussit, parce que la personne sait quoi faire et où aller. Les meilleures politiques tiennent en deux pages, avec une dizaine d’exemples tirés du métier, et renvoient les cas techniques vers une annexe.

**Prévoir l’exception avant qu’elle ne soit prise.** Une équipe aura un besoin urgent que la politique n’avait pas imaginé. S’il existe un interlocuteur et une réponse sous deux jours, elle demandera. Sinon, elle fera sans demander. Chaque dérogation est écrite, limitée dans le temps et relue : quand la même revient trois fois, c’est la règle qu’il faut changer.

**Fixer une date de relecture proche.** Une politique écrite pour des chatbots en 2024 ne dit rien d’un agent qui agit dans le navigateur. Une relecture tous les six mois est raisonnable, avec une relecture immédiate quand un outil très répandu acquiert une capacité nouvelle.

## 11.2 La gouvernance IA

La gouvernance IA définit qui décide et qui répond.

Le **comité IA**, ou à défaut un sponsor, valide les cas d’usage, arbitre les budgets et assume le risque résiduel. Le **RSSI** évalue les risques, fixe les exigences de sécurité, valide les architectures et pilote le suivi ; c’est le rôle de Karim. Le **DPO** évalue la conformité RGPD, pilote les AIPD et veille aux droits des personnes.

L’**ingénieur ou l’architecte IA** conçoit et déploie les systèmes, et met en œuvre les contrôles techniques. Le **métier** définit le besoin, valide la pertinence des résultats et assume la responsabilité de l’usage. Les **utilisateurs finaux**, enfin, travaillent dans le cadre de la politique et remontent les anomalies. C’est souvent d’eux que vient la première alerte.

L’articulation avec la gouvernance SI existante est essentielle : le comité IA peut être un sous-comité du comité de sécurité existant, les revues de risques IA s’intègrent dans le processus de gestion des risques SSI, les incidents IA sont traités dans le processus de gestion des incidents existant.

**Un inventaire vivant** soutient cette gouvernance : systèmes d’IA, modèles et versions, agents, outils branchés, identités utilisées, propriétaire et date de revue. Un agent sans propriétaire est arrêté. La norme **ISO/IEC 42001** fournit un cadre de management certifiable pour l’IA ; elle complète ISO 27001 sans la remplacer.

**Le sujet le plus délicat est l’acceptation du risque.** On a vu au 5.5 qu’un système d’IA garde toujours un risque résiduel. Quelqu’un doit donc le signer, et ce quelqu’un doit pouvoir le comprendre. Le dossier présenté au comité tient sur une page : ce que le système peut faire de pire avec ses droits actuels, ce qui l’en empêche, ce qui a été testé et avec quel résultat, combien coûterait l’arrêt. Un taux de réussite d’attaque de 2 % ne parle à personne. « Sur cinquante tentatives, une a permis de lire le dossier d’un autre client » déclenche la bonne discussion.

**L’IA s’achète souvent sans que personne l’ait décidé.** Une part croissante des fonctions d’IA arrive par une mise à jour, dans un logiciel déjà en place. Le contrat a été signé des années plus tôt, le comité n’a rien vu passer, et un assistant lit désormais les dossiers. Il faut donc surveiller les notes de version des éditeurs importants, demander que ces fonctions soient désactivées par défaut, et traiter leur activation comme un nouveau projet.

## 11.3 KPI de gouvernance IA

Les indicateurs de pilotage incluent le nombre de cas d’usage IA déployés (vs demandés vs refusés), le taux de shadow AI résiduel, le nombre d’incidents IA (par type et par gravité), les coûts IA (par cas d’usage et au global), la satisfaction utilisateurs, la conformité (nombre d’AIPD réalisées vs requises, nombre de non-conformités identifiées), la couverture de monitoring (pourcentage de systèmes IA avec un monitoring actif), la part d’agents avec un propriétaire désigné, et le temps nécessaire pour couper un agent, mesuré en exercice.

Une liste aussi longue ne se pilote pas. Pour un comité de direction, quatre chiffres suffisent, à condition de les commenter. **La part de l’activité qui passe par des outils approuvés** dit si la politique est suivie. **Le nombre d’agents sans propriétaire ou hors inventaire** dit si le parc est tenu. **Le délai pour couper un système**, mesuré en exercice et non estimé, dit si l’on saurait réagir. **Le nombre d’incidents remontés par les utilisateurs** dit si l’on est informé.

Ce dernier chiffre se lit à l’envers de l’intuition. Zéro incident remonté en six mois signifie rarement que tout va bien. Le plus souvent, les personnes n’ont pas reconnu le problème, ou n’ont pas osé le signaler.

-----
