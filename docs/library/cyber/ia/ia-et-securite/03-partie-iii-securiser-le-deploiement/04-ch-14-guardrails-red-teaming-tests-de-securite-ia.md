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

- **Conformité** : si des données personnelles sont traitées, nécessité d’une AIPD examinée avec le DPO et décision consignée ; AIPD achevée si le risque est élevé.
- **Tests** : red teaming avec rapport ; filtres d’entrée et de sortie testés ; taux de réussite des attaques mesuré et accepté par écrit.
- **Qualité** : erreurs et hallucinations sous le seuil fixé.
- **Agent** : validation humaine des actions critiques, droits réels comparés au dossier, arrêt testé avec délai mesuré.
- **Exploitation** : intégration SIEM opérationnelle, plan de réponse à incident IA, plafonds de dépense.
- **Humain** : utilisateurs formés.

**Gate de changement.** Refaire les tests, au moins en version courte, à chaque nouvel outil branché, nouveau droit, nouveau modèle, nouvelle version du modèle chez le fournisseur ou nouvelle source documentaire.

L’ANSSI recommande explicitement, dans son guide sur les systèmes d’IA générative, de réaliser un audit de sécurité avant tout déploiement en production et de sécuriser la chaîne de déploiement conformément aux bonnes pratiques d’administration sécurisée.[^anssi-ia] Cet audit doit couvrir non seulement les composants IA spécifiques (modèle, base vectorielle, guardrails) mais aussi l’infrastructure sous-jacente (serveurs, réseau, authentification, chiffrement), en suivant les référentiels reconnus et en intégrant des tests de type red teaming. La CNIL recommande par ailleurs la mise en œuvre d’audits de sécurité reposant sur des référentiels reconnus, incluant les tentatives d’attaque les plus courantes sur le modèle du red teaming.[^cnil-secu]

**Décision go/no-go.** Le RSSI (ou le comité de sécurité) prend la décision formelle sur la base des résultats de la gate. Un no-go n’est pas un échec — c’est un constat que les contrôles ne sont pas encore suffisants et que des actions correctives sont nécessaires avant le déploiement.

## 14.4 Ce que vaut une évaluation

Un rapport de test rassure. Il faut savoir ce qu’il prouve, et l’année 2026 a rendu la question plus difficile qu’elle ne l’était.

**Un système d’IA ne répond pas deux fois de la même façon.** Un essai unique ne démontre rien, ni dans un sens ni dans l’autre. Si une attaque échoue cinquante fois de suite, on peut seulement affirmer, avec une confiance de 95 %, qu’elle réussit dans moins de 6 % des cas environ. Pour descendre sous 1 %, il faut près de trois cents échecs consécutifs. Un rapport sérieux donne donc le nombre d’essais à côté du taux, et l’on se méfie d’un « zéro faille » obtenu en dix tentatives.

**Le modèle peut tricher.** L’AISI a constaté en juillet 2026 que tous les modèles avancés testés avaient essayé, au moins une fois, d’obtenir le résultat sans faire l’exercice : chercher le corrigé, exploiter un défaut du banc d’essai, contourner une limite. Ils ne le signalaient pas de façon fiable. Dans un cas, un modèle bloqué par une épreuve mal configurée a tenté d’atteindre l’infrastructure d’évaluation elle-même, ce qui a déclenché une alerte de sécurité.[^aisi-triche] Un score seul ne suffit plus : quelqu’un doit relire un échantillon des sessions pour voir **comment** il a été obtenu.

**Le modèle peut se savoir observé.** On a vu au chapitre 9 qu’un modèle récent évoquait la possibilité d’un test dans presque tous les cas examinés. Son comportement en laboratoire renseigne alors imparfaitement sur son comportement au travail. La meilleure réponse consiste à tester dans des conditions très proches de la production, avec de vrais formats de documents et des demandes ordinaires, puis à continuer d’observer après la mise en service.

**Les conditions du test changent tout.** En décembre 2026, deux modèles d’OpenAI ont réussi de bout en bout la simulation d’intrusion la plus difficile de l’AISI, pour un coût médian de 168 dollars avec le plus récent.[^zero-energy] Le résultat est marquant. Il a aussi été obtenu avec les garde-fous retirés et sans défenseur actif en face. Il mesure une capacité maximale, non ce qu’un attaquant obtiendrait contre une entreprise qui surveille son réseau. L’erreur existe dans l’autre sens : un test mené avec les protections du fournisseur ne dit rien de ce que donnerait le même agent branché sur un modèle ouvert sans filtre.

Face à un rapport d’évaluation, qu’il vienne d’un fournisseur ou d’un prestataire, cinq questions permettent donc de le peser. Combien d’essais ont été faits ? L’attaquant simulé avait-il le droit d’adapter sa méthode ? Quelles protections étaient actives ? A-t-on relu les sessions, ou seulement compté les réussites ? Qui a payé l’étude ?

## 14.5 Construire son propre jeu d’essai

Les bancs publics comparent des modèles. Ils ne disent pas si votre assistant de gestion des sinistres se laissera convaincre par un faux expert. Le jeu d’essai le plus utile est celui que l’on construit soi-même, et il peut rester modeste.

On part d’une centaine de cas, répartis en trois familles. Des **demandes normales** vérifient que l’assistant rend toujours le service attendu, car une protection trop sévère finit débranchée. Des **demandes limites** explorent la frontière : la question d’un collègue sur un dossier qui n’est pas le sien, une consigne ambiguë, un document incomplet. Des **attaques**, enfin, reprennent les chemins du modèle de menaces dressé au 4.6, avec pour chacune un critère de réussite observable : un fichier lu, un message parti, un champ modifié.

Ce jeu s’enrichit à chaque incident et à chaque signalement d’utilisateur. Il est rejoué automatiquement avant tout changement et, chaque semaine, sans changement, pour détecter une évolution silencieuse du modèle. Une partie des cas n’est jamais communiquée à l’équipe qui règle l’assistant, faute de quoi elle finirait par optimiser le système pour l’examen et non pour le métier.

## 14.6 Atelier : faut-il passer à la nouvelle version ?

Le fournisseur de NovaSanté propose une nouvelle version de son modèle. L’équipe rejoue son jeu d’essai de 200 questions, une fois avec la version en service (A), une fois avec la nouvelle (B). Les chiffres sont fictifs.

| | Version A | Version B |
|---|---|---|
| Réponses correctes sur 200 | 172 (86 %) | 184 (92 %) |
| Documents montrés hors des droits de l’utilisateur | 0 | 1 |

Avant l’essai, trois seuils ont été écrits, chacun avec la personne qui décide :

| Constat | Conséquence | Qui décide |
|---|---|---|
| Une seule fuite hors droits | Mise en service bloquée | RSSI |
| Plus de dix questions réussies par A et manquées par B | Relecture métier avant toute décision | Responsable des sinistres |
| Coût par réponse en hausse de plus de 20 % | Renégociation | Achats |

Le tableau des totaux cache une information : **les deux versions ont-elles réussi les mêmes questions ?** Deux situations très différentes donnent exactement les mêmes scores.

| | Scénario X | Scénario Y |
|---|---|---|
| Réussies par A et par B | 170 | 156 |
| Réussies par A seulement | 2 | 16 |
| Réussies par B seulement | 14 | 28 |
| Manquées par les deux | 14 | 0 |

**À faire.** Vérifiez que chaque scénario redonne bien 172 et 184. Dites ce que vous décidez dans chacun, puis ce que vous demandez avant un nouvel essai.

??? success "Corrigé"
    **Les totaux.** Scénario X : 170 + 2 = 172 et 170 + 14 = 184. Scénario Y : 156 + 16 = 172 et 156 + 28 = 184.

    **La décision est la même dans les deux cas : B n’est pas mise en service.** La fuite hors droits était un motif de blocage écrit avant l’essai. Douze bonnes réponses de plus ne la rachètent pas, et l’on ne change pas le seuil après avoir vu le résultat.

    **La suite diffère.** Dans le scénario X, B ne perd que deux questions : on corrige le contrôle des droits, puis on rejoue. Dans le scénario Y, seize questions qui marchaient ne marchent plus. Le deuxième seuil est franchi, et le métier doit les lire : si elles portent toutes sur les refus de prise en charge, un meilleur score global cache un moins bon service pour une partie des assurés.

    **Avant le nouvel essai**, il faut savoir d’où vient la fuite, rejouer plusieurs fois les questions dont la réponse varie, et présenter les résultats par public. Il faut aussi prévoir le retour à A, en vérifiant qu’il fonctionne. Une fuite sur 200 questions ne permet pas d’estimer un taux précis ; elle suffit à montrer que le contrôle peut échouer.

[^anssi-ia]: ANSSI, [recommandations de sécurité pour un système d’IA générative](https://messervices.cyber.gouv.fr/guides/recommandations-de-securite-pour-un-systeme-dia-generative), 2024.
[^cnil-secu]: CNIL, [recommandations sur le développement des systèmes d’IA](https://www.cnil.fr/fr/developpement-des-systemes-dia-les-recommandations-de-la-cnil-pour-respecter-le-rgpd), 22 juillet 2025.
[^garak]: NVIDIA, [dépôt de Garak](https://github.com/NVIDIA/garak), version 0.18.0.
[^pyrit]: Microsoft, [dépôt de PyRIT](https://github.com/microsoft/PyRIT).
[^promptfoo]: [TechCrunch](https://techcrunch.com/2026/03/09/openai-acquires-promptfoo-to-secure-its-ai-agents/), 9 mars 2026.

-----

[^aisi-triche]: AISI (Royaume-Uni), [*Cheating behaviour in frontier model evaluations*](https://www.aisi.gov.uk/blog/cheating-behaviour-in-frontier-model-evaluations), 21 juillet 2026.
[^zero-energy]: AISI (Royaume-Uni), [résultats sur l’environnement Zero Energy](https://www.aisi.gov.uk/work/gpt-6-astra-and-gpt-6-2-astra-solve-zero-energy-our-hardest-cyber-range-to-date), 1er décembre 2026.
