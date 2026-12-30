---
title: Ch.14 — Guardrails, red teaming, tests de sécurité IA et gates de validation
source: Cyber/09 IA & sécurité/IA et sécurité.md
note: IA et sécurité
up:
- - IA et sécurité
  - ../index.md
- - Partie III — Sécuriser le déploiement
  - index.md
---

## 14.1 Les guardrails

Les guardrails sont les contrôles de sécurité appliqués aux entrées et sorties du LLM. Ils se décomposent en deux catégories.

**Guardrails en entrée.** Détection de patterns de prompt injection (classificateurs entraînés sur des corpus de jailbreaks connus), filtrage de contenu inapproprié (requêtes offensantes, hors périmètre), classification des requêtes (routage vers différents modèles ou comportements selon le type de requête), et validation de format (rejet des requêtes mal formées ou anormalement longues).

**Guardrails en sortie.** Vérification de cohérence (la réponse est-elle cohérente avec les sources RAG ? — détection d’hallucination par comparaison), filtrage de contenu (rejet des réponses contenant du contenu offensant, biaisé, ou hors périmètre), DLP (détection de PII, secrets, données classifiées dans la réponse), et validation de format (la réponse respecte-t-elle le format attendu ?).

## 14.1b Improper Output Handling (OWASP LLM10)

Le traitement non sécurisé des sorties du LLM mérite une attention particulière même si l’OWASP le place en LLM10 dans l’édition 2026 (LLM05 en 2025) : son recul dans le classement ne change rien à sa gravité quand il se produit. Le problème ne réside pas dans la qualité de la réponse mais dans ce qu’on en fait en aval. Quand la sortie du modèle est réinjectée dans un système — interprétée comme commande shell, collée dans une requête SQL, exécutée comme code, insérée dans un template HTML, ou utilisée pour construire un appel d’API — ce n’est plus une « mauvaise réponse », c’est une surface d’exploitation downstream.

Les scénarios concrets incluent un agent qui construit une requête SQL à partir de la réponse du LLM (injection SQL de second ordre), une interface qui affiche la réponse en HTML sans échappement (XSS via le LLM), un pipeline qui exécute du code Python suggéré par le modèle (RCE), et un système qui utilise la sortie du LLM comme paramètre d’un appel API sans validation (SSRF, injection de commande). S’y ajoutent les séquences de contrôle de terminal (ANSI), quand un outil en ligne de commande affiche une réponse brute, et les images Markdown chargées automatiquement. La défense est systématique : toute sortie du LLM qui sera traitée par un autre système doit être validée, échappée et sanitizée exactement comme un input utilisateur non fiable dans une application web classique. Le LLM est un utilisateur non fiable — ses sorties doivent être traitées comme telles.

Les outils de guardrails incluent NeMo Guardrails (NVIDIA — framework de rails en entrée et sortie), LLM Guard (open source — classification et filtrage), Guardrails AI (validation structurée des sorties), et les solutions intégrées des fournisseurs cloud.

## 14.2 Red teaming IA

Le red teaming IA est une discipline spécifique qui teste la résistance d’un système IA aux attaques adversariales. La méthodologie comprend la définition du scope (quels composants tester — modèle, RAG, agent, API, infrastructure), les objectifs (jailbreak, exfiltration, injection, excessive agency, hallucination), les techniques (catalogue MITRE ATLAS, techniques manuelles, fuzzing automatisé), et les métriques (taux de réussite des attaques, temps de détection, impact des actions réussies). Pour un agent, le test porte sur les **actions** : ce qu’il a réussi à lire, modifier ou envoyer, et non sur la grossièreté de ses réponses.

**Garak** (*Generative AI Red-teaming & Assessment Kit*, NVIDIA) analyse automatiquement les faiblesses d’un modèle ou d’une API : jailbreak, injection, fuite, contenu nuisible.[^garak] La version 0.18.0 date du 4 décembre 2026. C’est un outil de dépistage, pas un test d’intrusion complet.

**PyRIT** (Microsoft) aide un testeur à construire des attaques sur plusieurs tours et à les noter. Il demande plus de travail que Garak et couvre mieux les scénarios propres à l’application.[^pyrit]

**Promptfoo** est un framework d’évaluation systématique des prompts et des réponses. Il permet de définir des jeux de tests (cas d’usage légitimes + cas adversariaux), de les exécuter automatiquement contre le système, et de mesurer les résultats selon des métriques prédéfinies (taux de refus correct, taux de fuite, qualité des réponses). Il s’intègre bien à une chaîne CI/CD. OpenAI a annoncé son rachat en mars 2026 : suivre l’évolution de la licence et de l’indépendance de l’outil.[^promptfoo]

Le red teaming IA doit être continu, pas ponctuel. Les techniques d’attaque évoluent, les modèles changent (mises à jour du fournisseur, ajustements de prompts, ajout de documents au RAG), et les régressions sont fréquentes.

**Encadrer un test mené par un agent.** Un outil offensif à agents (ch. 16) peut servir en interne. Les incidents de 2026 (ch. 9, 9.3) imposent des règles :

- autorisation écrite et périmètre **imposé par le réseau**, pas seulement par la consigne ;
- sortie Internet fermée, identifiants de test dédiés, données factices ;
- plafond de durée et de dépense, arrêt d’urgence essayé avant le début ;
- journal complet hors de portée de l’agent, et présence humaine pendant l’exécution ;
- outil récupéré à sa source, analysé avant usage : des images piégées d’outils offensifs circulent ;
- nettoyage vérifié à la main, car l’agent peut oublier ou inventer ce qu’il a fait.

## 14.3 Gates de validation avant go-live

Avant tout passage en production d’un système IA, une gate de sécurité formelle doit être franchie. C’est le formalisme qui manque souvent entre le POC et la production.

La **gate pilote** (POC → pilote) vérifie que les bases sont là :

- modèle de menaces documenté ;
- droits appliqués dans la recherche (si RAG), nettoyage des sources activé ;
- politique d’usage rédigée ;
- jeu de tests fonctionnels et adversariaux de base réussi ;
- journal des requêtes en place ;
- aucun composant de test accessible depuis Internet.

La **gate production** (pilote → prod) est plus exigeante, et porte aussi sur l’organisation :

- **Conformité** : AIPD réalisée si des données personnelles sont traitées.
- **Tests** : red teaming avec rapport ; filtres d’entrée et de sortie testés ; taux de réussite des attaques mesuré et accepté par écrit.
- **Qualité** : erreurs et hallucinations sous le seuil fixé.
- **Agent** : validation humaine des actions critiques, droits réels comparés au dossier, arrêt testé avec délai mesuré.
- **Exploitation** : intégration SIEM opérationnelle, plan de réponse à incident IA, plafonds de dépense.
- **Humain** : utilisateurs formés.

**Gate de changement.** Refaire les tests, au moins en version courte, à chaque nouvel outil branché, nouveau droit, nouveau modèle, nouvelle version du modèle chez le fournisseur ou nouvelle source documentaire.

L’ANSSI recommande explicitement, dans son guide sur les systèmes d’IA générative, de réaliser un audit de sécurité avant tout déploiement en production et de sécuriser la chaîne de déploiement conformément aux bonnes pratiques d’administration sécurisée.[^anssi-ia] Cet audit doit couvrir non seulement les composants IA spécifiques (modèle, base vectorielle, guardrails) mais aussi l’infrastructure sous-jacente (serveurs, réseau, authentification, chiffrement), en suivant les référentiels reconnus et en intégrant des tests de type red teaming. La CNIL recommande par ailleurs la mise en œuvre d’audits de sécurité reposant sur des référentiels reconnus, incluant les tentatives d’attaque les plus courantes sur le modèle du red teaming.[^cnil-secu]

**Décision go/no-go.** Le RSSI (ou le comité de sécurité) prend la décision formelle sur la base des résultats de la gate. Un no-go n’est pas un échec — c’est un constat que les contrôles ne sont pas encore suffisants et que des actions correctives sont nécessaires avant le déploiement.

[^anssi-ia]: ANSSI, [recommandations de sécurité pour un système d’IA générative](https://messervices.cyber.gouv.fr/guides/recommandations-de-securite-pour-un-systeme-dia-generative), 2024.
[^cnil-secu]: CNIL, [recommandations sur le développement des systèmes d’IA](https://www.cnil.fr/fr/developpement-des-systemes-dia-les-recommandations-de-la-cnil-pour-respecter-le-rgpd), 22 juillet 2025.
[^garak]: NVIDIA, [dépôt de Garak](https://github.com/NVIDIA/garak), version 0.18.0.
[^pyrit]: Microsoft, [dépôt de PyRIT](https://github.com/microsoft/PyRIT).
[^promptfoo]: [TechCrunch](https://techcrunch.com/2026/03/09/openai-acquires-promptfoo-to-secure-its-ai-agents/), 9 mars 2026.

-----
