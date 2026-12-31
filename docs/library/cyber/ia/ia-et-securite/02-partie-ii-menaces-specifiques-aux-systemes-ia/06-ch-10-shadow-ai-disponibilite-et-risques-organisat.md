---
title: Ch.10 — Shadow AI, disponibilité et risques organisationnels
source: Cyber/09 IA & sécurité/IA et sécurité.md
note: IA et sécurité
up:
- - IA et sécurité
  - ../index.md
- - Partie II — Menaces spécifiques aux systèmes IA
  - index.md
---

## 10.1 Le shadow AI

Le shadow AI désigne l’utilisation non autorisée d’outils IA par les collaborateurs — typiquement ChatGPT, Claude, Gemini, ou des outils spécialisés (Copilot, Jasper, Midjourney) en version grand public, pour des tâches professionnelles impliquant des données de l’entreprise.

Le problème n’est pas l’IA en soi mais l’absence de contrôle : les données envoyées à ces services quittent le SI de l’entreprise, sont potentiellement stockées par le fournisseur, potentiellement utilisées pour l’entraînement, et transférées hors UE sans les garanties contractuelles (DPA article 28 du RGPD, clauses de transfert).

Le shadow AI est massif. Dans une enquête américaine de 2025, 59 % des salariés disent utiliser des outils IA non approuvés par leur entreprise, et 75 % d’entre eux y partagent des données sensibles (contrats, données clients, code source, données financières).[^shadow-ai] Une autre enquête arrive à 49 %.[^shadow-ai-bf] Le blocage pur (proxy bloquant les domaines des fournisseurs IA) est une réponse tentante mais contre-productive : les collaborateurs contournent (VPN personnels, appareils personnels, applications mobiles) et le blocage prive l’entreprise des gains de productivité réels de l’IA.

## 10.2 Stratégie de gestion en cinq niveaux

La stratégie la plus efficace combine cinq niveaux complémentaires.

**Niveau 1 — Détection.** Il s’agit d’identifier le shadow AI existant, pour mesurer le phénomène et comprendre les besoins, pas pour sanctionner. Les journaux du proxy et du pare-feu donnent une première image, à partir des domaines des fournisseurs d’IA.

Cette image est incomplète. Il faut lui ajouter l’inventaire des extensions de navigateur, des clients de bureau et des outils en ligne de commande, puis les consentements OAuth accordés à des applications d’IA dans Microsoft 365 ou Google Workspace. La transcription automatique de réunions est souvent oubliée. Une enquête auprès des utilisateurs complète le tout, et dit ce que les journaux ne disent pas : pourquoi ils y ont recours.

**Niveau 2 — Alternative interne.** Fournir une solution IA interne cadrée et sécurisée qui couvre les cas d’usage légitimes identifiés. C’est la mesure la plus efficace : si les collaborateurs ont un outil IA interne qui fonctionne bien, la motivation à utiliser des outils non autorisés diminue considérablement. L’assistant RAG de NovaSanté joue ce rôle pour les gestionnaires de sinistres.

**Niveau 3 — Politique d’usage formalisée.** Rédiger et communiquer une politique claire : quels outils IA sont autorisés, quelles données peuvent y être envoyées (jamais de données personnelles, jamais de données classifiées, jamais de code propriétaire dans un LLM cloud non contractualisé), quelles vérifications sont obligatoires sur les résultats.

**Niveau 4 — Contrôle technique ciblé.** Bloquer l’accès aux services IA non autorisés pour les populations à risque (accès à des données sensibles) tout en laissant l’accès ouvert pour les populations à risque faible. Implémenter le DLP sur les requêtes sortantes vers les APIs IA pour détecter les envois de données sensibles.

**Niveau 5 — Sensibilisation continue.** Former les collaborateurs aux risques spécifiques du shadow AI (fuite de données, non-conformité RGPD, propriété intellectuelle), aux bons réflexes (anonymisation, vérification), et aux alternatives internes disponibles.

## 10.3 Risques de disponibilité

Au-delà du shadow AI, les systèmes IA introduisent des risques de disponibilité spécifiques.

**Le DoS par prompts complexes.** Un prompt particulièrement long ou complexe peut consommer une quantité disproportionnée de ressources GPU, dégradant le service pour les autres utilisateurs. Un attaquant peut exploiter ce vecteur pour rendre l’assistant indisponible. Les modèles de raisonnement et les agents aggravent le risque : une entrée peut provoquer une longue boucle de réflexion ou d’appels d’outils. La défense : quotas par utilisateur, délai maximal, plafond de tokens **et** d’étapes par tâche, limitation de la taille des prompts.

**L’épuisement des crédits (*Denial of Wallet*).** Un usage excessif, légitime ou malveillant, peut vider le budget d’une API cloud. La défense : plafond dur chez le fournisseur, quotas par application, alertes sur la vitesse de dépense et pas seulement sur le total mensuel.

**Le LLMjacking.** L’attaquant vole une clé d’API ou un accès cloud et consomme des modèles aux frais de la victime, ou revend l’accès.

Le coût peut être brutal : Google cite plus de 100 000 dollars de frais en un seul jour dans certains cas.[^gtig16-2] Ces accès volés alimentent aussi des attaques menées par agents, si bien que la victime finance parfois sans le savoir une intrusion chez un tiers. La section 10.4 décrit cette économie en détail.

Plusieurs signaux trahissent l’abus : un modèle ou une région jamais utilisés, l’activation soudaine d’un service d’IA, un pic nocturne, une clé appelée depuis un nouvel hébergeur. Pour s’en prémunir, on remplace les clés longues par des rôles temporaires, on limite les clés restantes par modèle et par réseau, on désactive les services d’IA dans les régions inutilisées et l’on recherche les clés exposées dans les dépôts.

**La dépendance cloud.** Si l’IA est fournie par un service cloud unique (API OpenAI, par exemple), une panne du fournisseur impacte tous les systèmes qui en dépendent. La défense : architecture de fallback (modèle on-premise de secours, dégradation gracieuse — l’application fonctionne sans l’IA, même de façon réduite), et diversification des fournisseurs quand c’est pertinent.

## 10.4 Le marché des accès volés : comment fonctionne le LLMjacking

Voler de la puissance de calcul n’est pas nouveau. Pendant des années, les intrus installaient des logiciels de minage de cryptomonnaie sur les serveurs compromis. Le détournement de modèles d’IA rapporte davantage, plus vite, et ne laisse presque rien sur la machine : il suffit d’une clé. Google et Mandiant ont publié en novembre 2026 la description la plus complète de ce marché, avec des pertes cumulées atteignant un million de dollars chez certaines victimes.[^llmjacking]

**Tout commence par une clé qui traîne.** Un dépôt de code public, un fichier de configuration, un journal, un ticket, un poste infecté par un voleur d’identifiants. Des robots parcourent ces sources en continu.

**L’attaquant vérifie la clé très discrètement.** Il envoie une requête minuscule qui ne demande qu’un seul mot en réponse. Elle ne coûte presque rien, ne déclenche aucune alerte de dépense, et lui apprend que la clé fonctionne et à quels modèles elle donne accès. C’est le meilleur moment pour le repérer, et presque personne ne regarde.

**Il élargit ensuite l’accès.** Dans plusieurs incidents, le service d’IA n’était même pas activé chez la victime : l’attaquant l’a activé lui-même, avec les droits trop larges de la clé volée, avant de créer d’autres clés et d’autres comptes de service. Révoquer la première ne l’arrête donc pas.

**L’accès est revendu.** Des intermédiaires, que Google appelle des *LLM Mixers*, regroupent des centaines de clés derrière une passerelle et vendent un abonnement bon marché. L’un d’eux a consommé plus de 500 000 appels en moins de huit heures, et fait supporter près d’un million de dollars à une seule organisation. Ses clients croient souvent utiliser un revendeur ordinaire. Ils confient en réalité leurs questions et leurs documents à un réseau criminel.

```mermaid
flowchart TB
    K["Clé exposée<br/>dépôt, journal, poste infecté"] --> V["Vérification<br/>requête d'un seul mot"]
    V --> E["Extension<br/>service activé, nouvelles clés"]
    E --> M["Regroupement<br/>passerelle de revente"]
    M --> C["Abonnés bon marché"]
    M --> A["Agents offensifs"]
    E --> F["Facture de la victime"]
```


**Une variante se passe même de clé.** Des chercheurs de Symantec ont récupéré, grâce à un faux service d’IA, les consignes complètes d’un agent offensif qui cherche sur Internet les serveurs d’inférence, les passerelles et les serveurs MCP ouverts, puis s’en sert comme cerveau pour attaquer d’autres cibles. Leur leurre a reçu plus de 127 000 requêtes.[^symantec] Un serveur Ollama laissé ouvert « pour tester » n’expose donc pas seulement son propriétaire.

**La détection se construit à partir de ces étapes.** Quatre alertes couvrent l’essentiel : l’activation d’un service d’IA dans un compte ou une région où il n’existait pas ; des requêtes minuscules et répétées, surtout depuis une adresse nouvelle ; la création d’une clé ou d’un compte de service en dehors des procédures ; une vitesse de dépense anormale sur une heure, et non sur le mois.

**La prévention est surtout une affaire de réglages.** L’accès aux services d’IA est refusé par défaut dans le cloud, puis ouvert projet par projet. Chaque clé est limitée à un modèle, un environnement et un montant. Un plafond de dépense dur coupe le service au lieu d’envoyer un courriel que personne ne lira avant lundi. Et quand l’incident survient, on ne s’arrête pas à la clé : on cherche les comptes, les clés SSH et les règles que l’intrus a laissés derrière lui.

## 10.5 Les agents installés sur le poste

Le shadow AI a changé de nature. En 2023, il s’agissait de coller un texte dans une page web. En 2026, un salarié installe en deux minutes un agent qui lit ses dossiers, exécute des commandes et se connecte à ses outils. L’outil n’est plus un site que l’on visite, c’est un programme qui agit en son nom.

Trois différences comptent pour la sécurité. L’agent travaille **avec les droits de la personne**, sans passer par une demande d’accès. Il se connecte **directement à son fournisseur**, souvent sur un domaine légitime que l’entreprise ne peut pas bloquer sans gêner d’autres usages. Il s’enrichit **d’extensions et de connecteurs** choisis par l’utilisateur, dont chacun ajoute une dépendance inconnue.

Le premier travail est de voir. L’EDR signale les exécutables et les commandes lancées par ces outils, l’inventaire logiciel repère les extensions des éditeurs de code et des navigateurs, et les dossiers de configuration caractéristiques trahissent leur présence sur le disque. Le second est de proposer une version encadrée : un outil approuvé, avec un compte d’entreprise, des réglages imposés de façon centralisée et une liste fermée de connecteurs. Le dernier est de séparer, en réservant ces agents à un environnement de travail dédié, conteneur ou machine virtuelle, dès qu’ils exécutent du code.

Reste une question que la technique ne tranche pas, celle de **l’agent personnel** que le salarié utilise sur son téléphone pour préparer sa journée de travail. Aucun journal ne le montrera. Seules une règle claire, une alternative agréable et une discussion honnête sur les données concernées réduisent ce risque.

> **🔵 Fil rouge — Épisode 8**
> Avant même le déploiement des trois cas d’usage IA officiels, Karim fait réaliser un audit shadow AI chez NovaSanté. Résultat : 85 % des gestionnaires de sinistres utilisent ChatGPT (version gratuite) pour résumer des dossiers de sinistre — y compris des dossiers contenant des données de santé. Trois managers utilisent Claude pour rédiger des notes de synthèse à partir de rapports médicaux. Le service juridique utilise Perplexity pour la recherche jurisprudentielle sur des cas impliquant des assurés nommément cités.
>
> Karim présente les résultats au COMEX avec une analyse de risque : violation RGPD (transfert de données de santé vers les US sans DPA), violation potentielle de l’obligation HDS, et risque de notification à la CNIL si une fuite était avérée. Le COMEX valide immédiatement l’accélération du déploiement de l’assistant RAG interne comme alternative et la rédaction d’une politique d’usage IA.

[^shadow-ai]: Enquête Cybernews, reprise par [TechRadar](https://www.techradar.com/pro/many-workers-are-using-unapproved-ai-tools-at-work-and-sharing-a-lot-of-private-data-they-really-shouldnt), 2025.
[^shadow-ai-bf]: Enquête BlackFog, reprise par [SecurityWeek](https://www.securityweek.com/the-shadow-ai-surge-study-finds-50-of-workers-use-unapproved-ai-tools/).
[^gtig16-2]: Google Threat Intelligence Group, [*Agentic Threat Activity Crosses a Significant Threshold*](https://cloud.google.com/blog/topics/threat-intelligence/agentic-threat-activity-crosses-a-significant-threshold), 16 novembre 2026.

-----

[^llmjacking]: Google Threat Intelligence Group et Mandiant, [*LLMjacking: Monetizing Compromised Cloud Models*](https://cloud.google.com/blog/topics/threat-intelligence/llmjacking-monetizing-compromised-cloud-models), 2 novembre 2026.
[^symantec]: [Infosecurity Magazine](https://www.infosecurity-magazine.com/news/symantec-ai-agent-llmjacking/), d’après Symantec, 21 octobre 2026.
