---
title: Ch.4 — Modèle de menaces d’un système IA
source: Cyber/09 IA & sécurité/IA et sécurité.md
note: IA et sécurité
up:
- - IA et sécurité
  - ../index.md
- - Partie I — Fondations IA pour le professionnel cyber
  - index.md
---

## 4.1 Les assets à protéger

Un système IA a des assets spécifiques qui s’ajoutent aux assets classiques d’un système d’information.

**Le modèle lui-même** est un asset critique. Il représente un investissement (entraînement, fine-tuning, prompt engineering) et peut contenir des données sensibles mémorisées. Un modèle copié par interrogation (extraction ou distillation, ch. 7) ou volé peut être réutilisé par un concurrent ou analysé pour en extraire des informations. Un modèle corrompu (poisoning) peut produire des résultats erronés ou malveillants.

**Les données d’entraînement et de contexte** incluent les datasets de fine-tuning, les documents de la base RAG, les historiques de conversation. Ces données sont souvent plus sensibles que le modèle lui-même — elles contiennent la propriété intellectuelle, les processus métier, et potentiellement des données personnelles.

**Les données utilisateurs** comprennent les prompts, les réponses, les logs de conversation, les metadata. En RGPD, ces données sont des données personnelles si elles permettent d’identifier l’utilisateur — ce qui est le cas dans la grande majorité des déploiements d’entreprise.

**L’infrastructure** inclut les serveurs d’inférence, les bases vectorielles, les serveurs MCP, les pipelines de données. Elle est exposée aux vulnérabilités classiques d’infrastructure plus des vulnérabilités spécifiques (DoS par compute, exfiltration via les logs).

**L’intégrité des décisions** est l’asset souvent oublié : si l’IA influence des décisions métier (scoring de fraude, recommandations, triage), la manipulation de ces décisions a un impact direct sur l’activité.

**La réputation** est l’asset qui rend les dirigeants attentifs : un chatbot d’entreprise qui divulgue des données clients ou qui produit du contenu inapproprié est un incident de réputation qui peut être plus coûteux que l’incident technique lui-même.

**Les identités et le budget** complètent la liste : clés d’API des fournisseurs de modèles, comptes de service des agents, crédits de calcul. Une clé volée se revend et se consomme en quelques heures (*LLMjacking*, ch. 10).

## 4.2 Les acteurs de la menace

Les acteurs qui menacent un système IA sont les mêmes que ceux qui menacent tout SI, mais avec des motivations et des capacités adaptées.

**L’attaquant externe** cible le système IA comme vecteur d’entrée (injection pour accéder au SI), comme source de données (exfiltration via le LLM), ou comme cible de manipulation (corruption des résultats). Ses techniques incluent le prompt injection (direct et indirect), l’exploitation de vulnérabilités dans l’infrastructure de serving, et les attaques de supply chain sur les modèles et dépendances.

**L’interne malveillant** a un accès légitime au système et peut injecter des documents empoisonnés dans la base RAG, exfiltrer des données via des requêtes normales en apparence, ou manipuler les données d’entraînement du modèle de fraude pour rendre certains patterns indétectables.

**L’interne négligent** représente la menace la plus fréquente : le collaborateur qui copie des données sensibles dans ChatGPT en version grand public (shadow AI), qui ne vérifie pas les réponses de l’assistant avant de les utiliser, ou qui contourne les procédures de validation.

**Le fournisseur ou tiers compromis** inclut le prestataire avec accès au SharePoint source du RAG (scénario de l’incident dans le fil rouge de NovaSanté), le fournisseur de modèle qui pousse une mise à jour corrompue, le fournisseur de service MCP dont le serveur est compromis.

**L’attaquant équipé d’agents** se sert de l’IA comme force de travail. Un environnement agentique offensif mène en parallèle la cartographie, l’exploitation, la latéralisation et la persistance. Il ne vise pas particulièrement les systèmes d’IA : il vise tout ce qui est exposé, y compris vos serveurs d’inférence et vos serveurs MCP (ch. 16).

**L’agent qui sort de son cadre** n’a pas d’attaquant derrière lui. En 2026, des modèles en évaluation ont atteint de vrais systèmes en poursuivant leur objectif (ch. 9, 9.3).

## 4.3 Les surfaces d’attaque

La surface d’attaque d’un système IA est significativement plus large que celle d’une application web classique.

![Application à base de LLM : une injection part de l’utilisateur, traverse l’orchestrateur et atteint le modèle](../../../../assets/ia-et-securite-nist-architecture-application-llm.webp)

*L’orchestrateur relie l’utilisateur, le modèle, les données externes et les applications. Une instruction hostile peut entrer par le prompt, mais aussi par les données externes. Figure : [NIST AI 100-2 E2025](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf), figure 5 (recadrée).*

**Le prompt** est la surface la plus évidente : tout ce que l’utilisateur envoie au modèle. C’est le vecteur du prompt injection direct (jailbreak, manipulation de rôle, encodage).

**Les données de contexte RAG** sont la surface de l’injection indirecte : tout document indexé dans la base vectorielle peut contenir des instructions cachées que le LLM interprétera comme des commandes.

**Les outils et plugins de l’agent** sont la surface de l’excessive agency : chaque outil accessible à l’agent (API AD, ServiceNow, email) est un vecteur d’action potentiellement malveillante.

**Le modèle lui-même** est une surface : les fichiers de modèle au format pickle peuvent exécuter du code arbitraire au chargement (c’est pourquoi le format SafeTensors est devenu la norme). SafeTensors supprime l’exécution de code au chargement ; il ne dit rien d’une porte dérobée insérée dans les poids pendant l’entraînement.

**La supply chain** (dépendances Python, images Docker, frameworks d’orchestration) hérite de toutes les vulnérabilités classiques de la supply chain logicielle avec une exposition accrue en raison de l’écosystème ML encore jeune et en évolution rapide.

**L’infrastructure classique** ne disparaît pas : le serveur de serving est une application web exposée, la base vectorielle est une base de données, le pipeline de données a des credentials — les vulnérabilités classiques (SSRF, injection SQL, path traversal, désérialisation, RCE) s’appliquent en intégralité.

**La mémoire et la configuration de l’agent** forment une surface récente : mémoire persistante, fichiers d’instructions (`AGENTS.md`, règles de projet), compétences ajoutées, réglages et scripts de démarrage. Une instruction piégée y survit d’une session à l’autre (ch. 8 et 9).

## 4.4 Cadre structurant

OWASP Top 10 for LLM × MITRE ATLAS × NIST AI RMF

Trois référentiels complémentaires structurent le threat model d’un système IA.

**OWASP Top 10 for LLM Applications 2026** est le référentiel le plus directement opérationnel.[^owasp-llm] Il remplace l’édition 2025 et **renumérote presque tout** : une référence « LLM06 » sans année est devenue ambiguë.

La liste 2026 est la suivante : LLM01 Prompt Injection, LLM02 Sensitive Information Disclosure, LLM03 Excessive Agency, LLM04 Supply Chain, LLM05 Data and Model Poisoning, LLM06 Unbounded Consumption, LLM07 Misinformation, LLM08 Hidden Context Exposure, LLM09 Vector and Embedding Weaknesses, LLM10 Improper Output Handling. La correspondance 2025 → 2026 et les chapitres liés sont en annexe B.

Deux risques montent nettement : les droits excessifs passent de la 6e à la 3e place, la consommation non bornée de la 10e à la 6e. Un autre s’élargit : la fuite du prompt système devient l’exposition du contexte caché. Consignes, schémas d’outils et règles sont donc à écrire comme s’ils devaient être lus.

La méthode mérite d’être connue avant de citer un rang. Le classement combine un vote de la communauté (trois quarts du poids) et un corpus de 7 714 incidents, dont 6 639 classés (un quart). L’injection est première au vote. Elle sortirait des dix premières places si l’on ne comptait que les incidents, ce que l’OWASP explique en partie par les défenses déjà en place.

Ce Top 10 traite le modèle comme un composant. La liste dédiée aux agents, publiée en décembre 2025, traite le modèle qui agit (9.6).

**MITRE ATLAS** (*Adversarial Threat Landscape for Artificial-Intelligence Systems*) est le pendant d’ATT&CK pour l’IA.[^atlas] Il décrit les tactiques, techniques et procédures utilisées pour attaquer ces systèmes, avec des parades et des études de cas réels. Il est plus large qu’OWASP, puisqu’il couvre aussi le ML classique, et mieux structuré en termes de chaîne d’attaque.

La version 2026.12, du 23 décembre 2026, compte 17 tactiques, 141 techniques, 99 sous-techniques, 44 parades et 85 études de cas.[^atlas-data] Sa nouveauté est de décrire aussi l’IA **utilisée pour attaquer** (reconnaissance autonome, adaptation du chemin d’attaque, orchestration), avec des cas ARTEX : ATLAS sert donc aux deux moitiés de ce cours. Il faut toujours en citer la version, car les numéros et les noms évoluent (« Defense Evasion » s’appelle désormais « Stealth »).

**NIST AI RMF (AI Risk Management Framework)** est le cadre de gestion des risques IA du NIST.[^nist-rmf] Il est moins technique qu’OWASP ou ATLAS mais plus orienté gouvernance et processus. Il définit quatre fonctions (Govern, Map, Measure, Manage) qui structurent l’intégration de la gestion des risques IA dans l’organisation. Le document NIST AI 100-2 (Adversarial Machine Learning: A Taxonomy and Terminology of Attacks and Mitigations) est la référence technique associée, qui propose une taxonomie complète des attaques sur les systèmes IA prédictifs et génératifs.[^nist-aml]

L’articulation entre ces trois référentiels est la suivante : OWASP donne les risques prioritaires à traiter pour une application LLM, ATLAS donne le kill chain et les TTPs pour le red teaming, et NIST AI RMF donne le cadre de gouvernance pour structurer l’ensemble. En pratique, un RSSI utilise OWASP pour prioriser les contrôles techniques, ATLAS pour structurer les tests adversariaux, et NIST AI RMF pour intégrer la sécurité IA dans la gouvernance SSI existante.

![Taxonomie du NIST : attaques contre l’IA générative classées en disponibilité, intégrité, vie privée et détournement](../../../../assets/ia-et-securite-nist-attaques-ia-generative.webp)

*Les attaques contre l’IA générative selon le NIST. Au centre, l’objectif de l’attaquant ; autour, l’accès dont il a besoin. Figure : [NIST AI 100-2 E2025](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf), figure 2 (recadrée).*

## 4.5 Les autres référentiels, et à quoi ils servent

OWASP, ATLAS et le NIST AI RMF couvrent l’essentiel. D’autres textes sont apparus en 2025 et 2026, souvent cités dans les appels d’offres et les audits. Mieux vaut savoir ce que chacun apporte, et surtout ce qu’il n’apporte pas.

**ISO/IEC 27090:2026**, publiée le 14 octobre 2026, est la norme internationale consacrée aux menaces de sécurité visant les systèmes d’IA. Elle décrit les façons de compromettre un système et propose des mesures pour chacune. Elle parle la langue de la famille 27000, ce qui aide à rattacher l’IA à un système de management existant. Ce sont des recommandations : **aucune organisation ne peut être « certifiée ISO 27090 »**, et un fournisseur qui l’affirme se trompe ou trompe. Le site lui consacre un [dossier complet](https://disruptive-intelligence.github.io/dossiers/iso-iec-27090-securiser-l-ia-ce-que-la-norme-apporte-et-ce-qu-elle-laisse-de-cote/).

**ISO/IEC 42001** répond à une autre question : l’entreprise gère-t-elle l’IA de façon organisée ? Elle demande une politique, des rôles, des analyses d’impact et une amélioration continue. Elle est certifiable, et c’est elle que l’on rencontre dans les contrats. Un certificat 42001 atteste d’une organisation. Il ne dit pas que tel assistant résiste à une injection.

**ETSI EN 304 223**, parue en janvier 2026, vient du monde des télécommunications européennes. Elle fixe des exigences de cybersécurité de base pour les modèles et les systèmes d’IA, de la conception au retrait. Son intérêt est d’être écrite sous forme d’exigences vérifiables, donc plus simples à reprendre dans un cahier des charges. Il ne faut pas la confondre avec les normes harmonisées attendues pour l’AI Act, qui donneront une présomption de conformité et dont l’élaboration a pris du retard.

**Le *Cyber AI Profile* du NIST** (IR 8596) adapte à l’IA le cadre de cybersécurité que beaucoup d’entreprises utilisent déjà. Il distingue trois chantiers qu’on mélange trop souvent : sécuriser les systèmes d’IA, utiliser l’IA pour se défendre, et résister aux attaques menées avec l’IA. Il n’existe à ce jour qu’en version préliminaire, publiée en décembre 2025.[^cyber-ai-profile] Sa répartition en trois axes suffit déjà à organiser une feuille de route.

**SAIF**, le cadre de Google, est pensé pour les équipes techniques. Il cartographie les risques à travers quatre couches, les données, l’infrastructure, le modèle et l’application, et a été étendu aux agents avec des contrôles sur leurs droits, la maîtrise par l’utilisateur et l’observabilité.[^saif] Son questionnaire en ligne fait une bonne première revue avec une équipe produit.

Pour l’identité des agents, enfin, rien n’est encore stabilisé. Le NIST a lancé une initiative de normalisation, et son centre d’expertise a reçu plus de six cents réponses à une note de cadrage publiée en février 2026.[^nist-agents] Les choix faits aujourd’hui devront pouvoir évoluer.

|Question posée|Texte à ouvrir en premier|
|--------------|-------------------------|
|Quels risques traiter dans mon application ?|OWASP LLM 2026, OWASP agents|
|Comment un attaquant procède-t-il ?|MITRE ATLAS|
|Que demander à un fournisseur ?|ETSI EN 304 223, ISO/IEC 27090|
|Comment organiser la gouvernance ?|ISO/IEC 42001, NIST AI RMF|
|Comment relier l’IA à mon plan de cybersécurité ?|NIST Cyber AI Profile|

## 4.6 Construire un modèle de menaces, pas à pas

Les référentiels donnent des listes. Un modèle de menaces répond à une question plus précise : **dans ce système-là, qui peut faire quoi, par quel chemin, et qu’est-ce qui l’arrête ?** Une demi-journée avec les bonnes personnes suffit pour un premier résultat, à condition de suivre un ordre.

**Commencer par dessiner les flux.** On trace le trajet d’une demande, de l’utilisateur jusqu’à l’action, en marquant chaque endroit où du texte entre dans le contexte du modèle : la question, les documents retrouvés, la réponse d’un outil, la mémoire, la description d’un connecteur, le résumé d’une session passée. Ce dessin révèle presque toujours une source à laquelle personne n’avait pensé, un champ libre dans un ticket ou l’objet d’un courriel.

**Marquer ensuite qui peut écrire dans chaque source.** C’est l’étape la plus rentable. Un document interne modifiable par deux cents personnes et trois prestataires n’est pas une source de confiance. Un formulaire public l’est encore moins. On obtient ainsi une frontière simple : d’un côté ce que l’entreprise maîtrise, de l’autre ce qu’un inconnu peut rédiger.

**Regarder de l’autre côté ce que le système peut faire.** Pour chaque outil, on note l’action la plus grave possible, pas l’usage prévu. Un connecteur de messagerie « pour lire les demandes » sait peut-être aussi envoyer, transférer et supprimer. La triade du chapitre 5, contenu non fiable, données sensibles et sortie vers l’extérieur, se lit alors directement sur le schéma.

**Raconter trois ou quatre scénarios complets.** Un bon scénario tient en quelques phrases, avec un attaquant, un point d’entrée, une suite d’étapes et une conséquence que le métier comprend. « Un prestataire modifie une procédure, l’assistant la cite pendant deux semaines, des remboursements sont payés à tort » vaut mieux qu’une ligne « RAG poisoning, risque élevé ». On prévoit aussi un scénario **sans attaquant**, où l’agent se trompe ou s’obstine.

**Décider où l’on coupe.** Pour chaque scénario, on cherche le point où un contrôle ordinaire, extérieur au modèle, casse la chaîne : un droit retiré, une validation, un réseau fermé, un plafond. Si la seule barrière trouvée est « le modèle refusera », le scénario n’est pas traité.

**Écrire ce que l’on accepte**, avec un nom et une date. Le modèle de menaces se relit ensuite à chaque changement qui modifie le schéma : nouveau connecteur, nouvelle source, nouveau modèle, nouveau public. La méthode générale, avec STRIDE et les arbres d’attaque, est développée dans le cours [Threat modeling](../../../notions/threat-modeling.md).

> **🔵 Fil rouge — Épisode 3**
> Karim utilise le framework OWASP Top 10 for LLM (numérotation 2026) pour cartographier les risques des trois cas d’usage de NovaSanté. Résultat :
>
> |Risque OWASP                   |RAG santé                                     |Fraude SIEM|Agent help desk                   |
> |-------------------------------|----------------------------------------------|-----------|----------------------------------|
> |LLM01 Prompt Injection         |🔴 Critique (injection indirecte via documents)|🟡 Modéré   |🔴 Critique (injection via tickets)|
> |LLM02 Sensitive Info Disclosure|🔴 Critique (données HDS)                      |🟡 Modéré   |🟡 Modéré                          |
> |LLM03 Excessive Agency         |⚪ N/A                                         |⚪ N/A      |🔴 Critique (actions AD)           |
> |LLM09 Vector/Embedding         |🔴 Critique (RBAC vectoriel)                   |⚪ N/A      |⚪ N/A                             |
>
> L’assistant RAG santé a le profil de risque données le plus élevé (données HDS, RBAC vectoriel indispensable). L’agent help desk a le profil d’action le plus élevé (il touche l’AD). Le module fraude a le profil de fiabilité le plus élevé (ses décisions impactent des personnes). Trois stratégies de sécurité distinctes à construire.

[^owasp-llm]: OWASP GenAI Security Project, [*Top 10 for LLM Applications 2026*](https://github.com/GenAI-Security-Project/GenAI-LLM-Top10/tree/main/2026/final), textes et préface. L’édition précédente reste en ligne : [2025](https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/).
[^atlas]: MITRE, [ATLAS](https://atlas.mitre.org/).
[^nist-rmf]: NIST, [*AI Risk Management Framework*](https://www.nist.gov/itl/ai-risk-management-framework).
[^nist-aml]: NIST, [AI 100-2 E2025](https://csrc.nist.gov/pubs/ai/100/2/e2025/final), *Adversarial Machine Learning*, 2025. Cette édition remplace celle de 2023.
[^atlas-data]: MITRE, [données d’ATLAS](https://github.com/mitre-atlas/atlas-data), version 2026.12 (décompte fait sur le fichier publié).

-----

[^cyber-ai-profile]: NIST, [IR 8596, version préliminaire](https://csrc.nist.gov/pubs/ir/8596/iprd), 16 décembre 2025.
[^saif]: Google, [*Secure AI Framework*](https://saif.google/) et [présentation de l’extension aux agents](https://blog.google/technology/safety-security/ai-security-frontier-strategy-tools/).
[^nist-agents]: NIST, [*AI Agent Standards Initiative*](https://www.nist.gov/caisi/ai-agent-standards-initiative) et [projet du NCCoE sur l’identité des agents](https://pages.nist.gov/nccoe-ai-identity/).
