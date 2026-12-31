---
title: Ch.15 — Observabilité, monitoring et intégration SIEM
source: Cyber/09 IA & sécurité/IA et sécurité.md
note: IA et sécurité
up:
- - IA et sécurité
  - ../index.md
- - Partie III — Sécuriser le déploiement
  - index.md
---

## 15.1 Logging

Chaque interaction avec le système IA doit être tracée. Le log minimal inclut le timestamp, l’identifiant de l’utilisateur, le prompt et la réponse (tronqués si la taille est prohibitive ; un simple hash ne permet aucune enquête), le modèle utilisé, les sources RAG consultées (identifiants des chunks), les actions de l’agent (si applicable), la latence, le coût (tokens consommés), et le résultat des guardrails (requête filtrée ? réponse filtrée ? raison ?).

Les logs eux-mêmes sont des données sensibles — ils contiennent en clair les questions et les réponses, qui peuvent inclure des données personnelles, des informations médicales, des données financières. Ils doivent être chiffrés at rest, avec un contrôle d’accès strict, et une durée de conservation définie (alignée avec la politique de rétention des données et les exigences RGPD).

**La question du contenu divise souvent la sécurité et la protection des données.** La première veut tout garder pour enquêter, la seconde veut le minimum. Un compromis fonctionne bien : les **métadonnées** (qui, quand, quel modèle, quels documents, quels outils, quelle décision de filtrage) partent vers le SIEM et se conservent plusieurs mois. Le **texte complet** reste dans un espace séparé, chiffré, gardé quelques semaines, et ne s’ouvre que pour une enquête identifiée, avec une trace de la consultation. Les utilisateurs sont informés que leurs échanges sont conservés et de la durée. Un assistant que l’on croit confidentiel recueille des confidences que l’entreprise n’a aucun droit de lire.

Les journaux d’IA ont enfin une particularité : ils contiennent du texte écrit par l’attaquant. Affiché sans précaution dans une console web, il peut contenir du code. Résumé par un autre assistant, il peut contenir une instruction. On le traite donc comme une pièce à conviction, à manipuler avec des outils qui n’interprètent rien.

## 15.2 Métriques opérationnelles

Les métriques de monitoring IA couvrent cinq domaines, dont aucun ne suffit seul.

La **performance** se mesure par la latence, le débit, le taux d’erreur et la disponibilité. La **qualité** demande un travail humain : erreurs relevées par échantillonnage, réponses corrigées, satisfaction des utilisateurs. La **sécurité** compte les injections détectées, les fuites bloquées et les actions d’agent refusées.

Le **coût** se suit par requête, par cas d’usage, et surtout en vitesse de dépense, qui révèle un abus bien avant la facture. L’**usage**, enfin, donne le volume par utilisateur ou groupe, les horaires et les types de demandes. C’est en le croisant avec les autres que l’on distingue un nouveau besoin d’un comportement anormal.

## 15.3 Détection d’abus

Les patterns suspects à surveiller incluent le volume anormal d’un utilisateur (extraction de données potentielle), les requêtes de type extraction (« liste tous les… », « donne-moi toutes les informations sur… », parcours méthodique d’identifiants), les tentatives de jailbreak répétées (l’utilisateur essaie différentes formulations pour contourner les guardrails), les requêtes hors périmètre (un gestionnaire de sinistres qui pose des questions sur la comptabilité ou les RH), et les patterns temporels anormaux (requêtes à 3h du matin, weekend, vacances).

Prises une par une, ces alertes produisent beaucoup de bruit. Un gestionnaire peut très bien travailler tard, et une question hors sujet relève le plus souvent de la curiosité. Ce sont les **enchaînements** qui parlent : un refus, puis la même demande reformulée quatre fois, puis une réussite ; une série de questions qui parcourent les dossiers dans l’ordre des numéros ; un document externe ouvert, suivi d’une recherche sur un sujet sans rapport.

La première réaction doit rester proportionnée. Réduire le débit, demander une nouvelle authentification ou afficher un rappel de la règle suffit dans la plupart des cas, et coûte peu si l’on s’est trompé. Le blocage du compte et l’enquête viennent quand le faisceau d’indices se resserre. On évite aussi de transformer cette surveillance en contrôle de l’activité des salariés : elle sert à repérer un abus, elle a été annoncée, et elle ne nourrit aucune évaluation individuelle.

## 15.4 Intégration SIEM/SOAR

Les événements du système IA doivent alimenter le SIEM existant pour permettre la corrélation avec les autres logs de sécurité. Un jailbreak détecté sur l’assistant peut être corrélé avec une connexion suspecte sur l’AD. Une injection détectée dans un ticket peut être corrélée avec l’identité du soumetteur. Un pic de requêtes peut être corrélé avec une alerte DLP sur les flux sortants.

L’intégration se fait typiquement via syslog ou via une API de collecte (Splunk HEC, Elastic API). Les alertes SIEM spécifiques à l’IA doivent être définies : jailbreak détecté, fuite de données détectée, action agent bloquée par le kill switch, modification d’un document source du RAG, échec d’authentification sur l’API du modèle.

Le monitoring des coûts mérite une attention particulière : un pic de consommation (tokens, GPU) peut être un signe d’abus (un utilisateur qui extrait massivement des données), d’attaque (DoS par prompts complexes), ou simplement d’un usage inattendu à investiguer.

## 15.5 Suivre un agent, pas seulement une conversation

Une conversation se relit, une action se reconstitue. Suivre un agent demande donc **une trace par tâche** : demande initiale, étapes, outils appelés avec leurs paramètres, résultats, validations humaines, fin. Les conventions d’OpenTelemetry pour l’IA générative donnent un vocabulaire commun.[^otel]

Chaque événement porte **deux identités**, celle de l’agent et celle de la personne qui l’a sollicité. Et les journaux sont écrits **ailleurs**, par le harnais ou la passerelle et non par l’agent, puis stockés là où il n’a aucun droit.

Les écarts qui méritent une alerte sont assez faciles à énoncer : un outil jamais utilisé, un premier accès à une ressource sensible, des refus répétés, une boucle, la lecture d’un contenu externe suivie d’un envoi, la modification d’une consigne ou d’une mémoire.

Reste une limite déjà rencontrée au ch. 1 : le raisonnement affiché aide à comprendre, il ne fait pas foi. Seuls les appels d’outils réellement exécutés prouvent ce qui s’est passé.

## 15.6 Enquêter sur un incident d’agent

Un fichier a disparu, un courriel est parti, un correctif contient une porte dérobée. L’agent est en cause, ou seulement soupçonné. Que peut-on établir ?

**La question centrale est celle de l’auteur.** Du point de vue du système, l’agent et son utilisateur se confondent, puisque l’un agit avec le compte de l’autre. Trois scénarios donnent les mêmes traces au premier regard : la personne a demandé l’action ; l’agent l’a prise de lui-même ; un contenu piégé l’a provoquée. Les séparer demande de remonter de l’action vers sa cause, et cette remontée n’est possible que si la session a été conservée.

**Les traces existent, à condition de se presser.** Sur le poste, les agents de code gardent leurs sessions dans le dossier de l’utilisateur. À la fin de 2026, Claude Code les écrit sous `~/.claude/projects/`, Codex sous `~/.codex/`, OpenCode dans une base SQLite. Ces emplacements changent selon les versions, et certaines sessions s’effacent au bout de quelques semaines. Des outils libres savent les relire : **Blacklight** de SpecterOps cartographie ce qui reste sur un poste, et le SANS a publié des scripts qui reconstituent une conversation à partir de la base.[^blacklight] [^sans-agents] Un conseil de prudence s’impose : ces mêmes dossiers contiennent les jetons de connexion de la victime. La copie se protège comme un coffre de mots de passe, et les jetons sont révoqués.

**On reconstitue ensuite la chaîne, de la fin vers le début.**

```mermaid
flowchart TB
    A["Effet constaté<br/>fichier supprimé, envoi"] --> B["Processus et réseau<br/>EDR, mandataire, journaux cloud"]
    B --> C["Appel d'outil correspondant<br/>dans la session de l'agent"]
    C --> D["Contexte juste avant<br/>documents, pages, mémoire lus"]
    D --> E{"D'où vient l'instruction ?"}
    E --> F["Utilisateur"]
    E --> G["Contenu piégé"]
    E --> H["Initiative du modèle"]
```


On part de l’effet, établi par une source indépendante de l’agent : l’EDR, les journaux du cloud, le mandataire web. On retrouve l’appel d’outil à la même seconde. On lit alors ce que l’agent avait dans son contexte juste avant, et c’est là que la réponse se trouve le plus souvent : une page web consultée, une compétence chargée, un souvenir enregistré trois semaines plus tôt.

**Trois pièges attendent l’enquêteur.** Le premier est d’interroger l’agent. Il produira une explication fluide, qui n’est pas un témoignage : il n’a pas d’accès fiable à ce qui a causé son action, et l’un des incidents d’OpenAI a montré qu’il pouvait nier (9.7). Le deuxième est de se fier au raisonnement affiché, qui peut être incomplet. Le troisième tient à la **compaction** : dans une longue session, le début a été résumé, et l’instruction d’origine a parfois disparu du texte tout en continuant d’agir.

**Rejouer la scène aide, sans prouver.** On place l’agent dans une copie isolée, avec le même modèle, les mêmes fichiers et la même demande, et l’on recommence vingt fois. S’il refait la même action quinze fois quand la page suspecte est présente, et jamais quand on la retire, la cause est solidement établie. S’il ne la refait pas, on ne peut rien conclure, car le fournisseur a pu mettre le modèle à jour entre-temps. La version exacte du modèle fait donc partie des informations à noter dès le premier jour.

Le rapport final distingue ce qui est **constaté** par une source externe, ce qui est **déclaré** par la session de l’agent, et ce qui est **déduit**. Cette séparation est la même que dans toute enquête numérique, et le cours [Investigation numérique (forensic)](../../../forensic/investigation-numerique-forensic/index.md) en détaille la méthode. Le site propose aussi une analyse sur [l’IA et la criminalistique numérique](https://disruptive-intelligence.github.io/analyses/ia-et-criminalistique-numerique-usages-specialises-agi-hypothetique-et-exigences-de-preuve/).

[^otel]: OpenTelemetry, [conventions sémantiques pour l’IA générative](https://opentelemetry.io/docs/specs/semconv/gen-ai/).

-----

[^blacklight]: SpecterOps, [*Blacklight*](https://specterops.io/blog/2026/08/12/blacklight-ai-agent-endpoint-artifacts/), 12 août 2026. L’outil couvre Codex, Claude Code, Cursor et Antigravity.
[^sans-agents]: SANS Internet Storm Center, [*Reconstructing AI Agent Activity*](https://isc.sans.edu/diary/33410), 8 octobre 2026.
