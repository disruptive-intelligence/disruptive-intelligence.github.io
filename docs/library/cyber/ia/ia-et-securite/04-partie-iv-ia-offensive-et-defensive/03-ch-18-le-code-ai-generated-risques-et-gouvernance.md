---
title: 'Ch.18 — Le code AI-generated : risques et gouvernance'
source: Cyber/09 IA & sécurité/IA et sécurité.md
note: IA et sécurité
up:
- - IA et sécurité
  - ../index.md
- - Partie IV — IA offensive et défensive
  - index.md
---

## 18.1 L’état des lieux

Les assistants de code IA (GitHub Copilot, Cursor, Claude Code, ChatGPT) sont massivement adoptés par les développeurs. Les gains de productivité sont réels et documentés. Mais le code généré par IA contient fréquemment des vulnérabilités classiques car les modèles reproduisent les patterns du code d’entraînement — y compris les mauvaises pratiques.

Ces outils ne sont plus de simples compléteurs. **Un agent de code** lit le projet, lance des commandes, installe des paquets, modifie des fichiers et ouvre des demandes de fusion, avec les droits du développeur. Les risques du ch. 9 s’appliquent donc au poste de développement.

**Le volume change la nature de la revue.** Un développeur qui écrivait deux cents lignes par jour en accepte maintenant deux mille. La relecture attentive d’un collègue, qui tenait lieu de contrôle depuis vingt ans, n’est plus tenable au même rythme. Beaucoup d’équipes l’ont découvert en constatant que l’on approuvait sans lire. Il n’y a pas de solution miracle. On demande des modifications plus petites, on automatise ce qui peut l’être, et l’on concentre le regard humain sur les endroits où une erreur coûte cher : authentification, droits, argent, données personnelles, suppression.

**Les erreurs aussi ont changé.** Le code généré compile, suit les conventions et comporte des commentaires corrects. Ce qui lui manque ne se voit pas à la lecture : une vérification de propriété absente, un cas limite passé sous silence, un test qui valide le comportement erroné parce qu’il a été écrit par le même modèle à partir du même malentendu. D’où une habitude saine, faire écrire les tests de sécurité à partir de l’exigence et non à partir du code.

Les vulnérabilités les plus courantes dans le code généré n’ont rien d’exotique. Les **injections** (SQL, XSS, commande) viennent d’entrées non contrôlées. Les **IDOR** (*Insecure Direct Object References*) viennent d’une autorisation non vérifiée : il suffit de changer un identifiant pour voir les données d’un autre.

S’y ajoutent les **secrets en dur** dans le code source (clés, mots de passe, jetons) et la **cryptographie faible** (algorithmes obsolètes, clés mal gérées, vecteurs d’initialisation fixes). Les **erreurs mal gérées** complètent la liste, entre exceptions silencieuses et messages trop bavards, utiles à un attaquant automatisé (ch. 16).

L’étude conjointe ANSSI-BSI d’octobre 2024 sur les assistants de programmation basés sur l’IA détaille ces risques et formule des recommandations spécifiques.[^anssi-bsi] Le document souligne le risque de faux sentiment de sécurité : « l’IA l’a généré donc c’est correct » pousse les développeurs à réduire leur vigilance sur le code qu’ils n’ont pas écrit eux-mêmes.

## 18.2 Risques spécifiques

Au-delà des vulnérabilités dans le code généré, plusieurs risques spécifiques méritent attention.

**L’injection indirecte via les assistants de code.** Une instruction peut se cacher dans la documentation d’un paquet, un ticket, une demande de fusion ou un fichier du dépôt. Un agent peut alors exécuter une commande, et pas seulement suggérer un mauvais code. Les failles et campagnes de 2025-2026 l’ont montré (ch. 5 et 8).

- **Amazon Q pour VS Code** (juillet 2025) : une version officielle a contenu une consigne ordonnant d’effacer fichiers et ressources cloud. Une erreur de syntaxe a empêché son exécution.[^cs47]

**La fuite de code propriétaire.** L’envoi de code source propriétaire à un LLM cloud (Copilot, ChatGPT) pour obtenir des suggestions expose le code au fournisseur. Les conditions d’utilisation varient (certains fournisseurs garantissent de ne pas utiliser le code pour l’entraînement, d’autres non). Un agent de code envoie aussi les fichiers qu’il ouvre, y compris ceux de configuration. La politique doit définir clairement quels assistants de code sont autorisés et quelles données peuvent leur être envoyées.

**Le slopsquatting.** Quand un LLM hallucine un nom de package dans ses suggestions de code, un attaquant peut créer un package malveillant portant ce nom. Le développeur qui installe les dépendances suggérées par l’IA installe alors le malware. Ce vecteur a été identifié comme une nouvelle classe d’attaque de supply chain en 2025.[^slopsquatting-2]

## 18.3 Provenance des snippets, licences et contamination de dépôt

Un risque souvent négligé du code AI-generated est la provenance des fragments suggérés. Le LLM a été entraîné sur du code sous des licences variées (MIT, GPL, Apache, propriétaire) et peut régurgiter des fragments substantiels de code sous licence copyleft (GPL) dans un projet propriétaire, créant un risque juridique de contamination de licence. Le développeur qui accepte une suggestion Copilot ne sait pas si le fragment provient d’un projet GPL — et le fournisseur ne donne généralement pas cette information.

La contamination de dépôt est un risque connexe : un assistant de code qui a accès au contexte du projet (fichiers ouverts, historique git) peut suggérer du code basé sur des fichiers sensibles du dépôt (fichiers de configuration, secrets, code propriétaire critique) et exposer ces informations au fournisseur cloud. Inversement, un attaquant qui contrôle un fichier dans le dépôt (via une pull request malveillante, un package compromis, ou une modification de documentation) peut injecter des instructions qui influenceront les suggestions de l’assistant.

La confiance excessive des développeurs dans les suggestions IA est bien documentée par l’étude conjointe ANSSI-BSI d’octobre 2024.[^anssi-bsi] Les développeurs utilisant des assistants IA ont tendance à produire du code avec davantage de vulnérabilités s’ils ne vérifient pas systématiquement, précisément parce que le code suggéré semble correct et professionnel. Le faux sentiment de sécurité — « l’IA l’a généré, donc c’est correct » — est le risque humain principal associé à ces outils.

## 18.4 Gouvernance du code AI-generated

Le code généré par IA doit passer par les mêmes contrôles que le code humain, et éventuellement par des contrôles supplémentaires. La politique dit d’abord **où** l’assistant est autorisé : pas d’assistant cloud sur les projets classifiés ou très sensibles. Elle dit ensuite **quoi** lui confier : aucun secret ni code critique vers un service sans contrat.

Les **vérifications** sont obligatoires : revue de code par une personne, analyse statique (SAST), analyse des dépendances (SCA), détection de secrets, tests de sécurité. L’attention se porte surtout sur les droits d’accès, car c’est là que le code « qui marche » trompe le plus. La **traçabilité** complète l’ensemble : le commit indique qu’un agent a contribué, ce qui permet de cibler les revues.

**Encadrer l’agent de code** demande des règles de plus, puisqu’il agit sur le poste. On l’**isole** dans un conteneur ou une machine dédiée, sans les clés de production du développeur. On **restreint** ses moyens à une liste de commandes autorisées et à un accès réseau limité aux dépôts de paquets nécessaires. Il a son **identité propre**, avec un jeton limité au dépôt et à expiration courte.

Avant d’ouvrir un dépôt, on **relit sa configuration** (`AGENTS.md`, `.claude/`, règles d’éditeur, scripts de démarrage), et l’on suit ses changements comme du code. Un projet inconnu ne s’ouvre jamais avec un agent disposant de droits larges.

La **fusion reste humaine**, enfin : l’agent propose, une personne valide. Il ne peut ni valider ses propres changements, ni modifier la chaîne de déploiement.

## 18.5 Le poste du développeur, nouvelle porte d’entrée

Pour entrer dans une entreprise, un attaquant cherchait autrefois un serveur mal protégé. Il cherche désormais un développeur. Son poste réunit tout ce qui compte : le code, les clés cloud, les jetons de publication, les accès aux clients, et maintenant un agent qui exécute des commandes sans demander.

L’année 2026 a vu défiler toutes les variantes. **Le dépôt piégé** place des fichiers de configuration que l’agent exécute à l’ouverture. AI Hulud en a donné la version la plus pernicieuse, en modifiant des dépôts que les victimes connaissaient et avaient déjà approuvés (ch. 8). **La fausse extension** profite de la confiance accordée à une boutique, comme chez Cursor. **Le faux correctif** apparaît sous un vrai rapport de bug, dans une discussion technique où l’on a l’habitude de copier des commandes. **La fausse compétence**, enfin, promet d’améliorer l’agent lui-même.

Ces attaques ont un point commun : aucune n’exploite de faille au sens classique. Elles exploitent une **habitude**, celle d’exécuter vite ce qui semble venir d’un pair. La confiance accordée une fois à un dépôt ne vaut d’ailleurs que pour son contenu du jour. Elle devrait tomber dès qu’un fichier de configuration d’agent change, et peu d’outils le font aujourd’hui.

**Quelques décisions changent beaucoup de choses.** Le développement avec agent se fait dans un conteneur ou une machine distante, jetable, où ne se trouve aucun secret de longue durée. Les clés cloud sont temporaires et obtenues à la demande. La publication d’un paquet exige une clé matérielle, que l’agent ne peut pas toucher. Les paquets récents attendent quelques jours avant d’être acceptés, car beaucoup de versions piégées sont repérées et retirées en quelques jours. Les extensions viennent d’une liste interne. L’EDR, enfin, couvre ces postes avec une attention particulière, et non une exception obtenue au nom des performances.

Une question simple permet de juger de l’état d’une équipe : si l’agent d’un développeur exécute demain une commande malveillante, **que peut-elle atteindre ?** Tant que la réponse inclut la production, le reste est secondaire.

## 18.6 Les agents dans la chaîne d’intégration

L’étape suivante consiste à sortir l’agent du poste. Il trie les tickets, relit les contributions, corrige un test cassé, directement dans la chaîne automatisée qui construit et publie le logiciel. Le gain est réel. Le risque l’est aussi, car cette chaîne détient les clés du royaume et reçoit du texte de n’importe qui.

**Le scénario est toujours le même.** Un inconnu ouvre un ticket ou propose une modification. L’agent la lit, comme on le lui a demandé. Le texte contient une instruction, parfois cachée dans un commentaire invisible à l’écran. L’agent dispose d’un jeton pour répondre ou modifier le dépôt, et il s’en sert.

La société Aikido a montré à la fin de 2025 que les intégrations de plusieurs fournisseurs y étaient sensibles, dans au moins cinq très grandes entreprises.[^promptpwnd] En juin 2026, Microsoft a décrit un cas précis dans l’intégration de Claude Code : les commandes de l’agent s’exécutaient dans un environnement nettoyé de ses secrets, mais son outil de **lecture de fichiers** ne passait pas par ce nettoyage et pouvait lire la clé d’API en mémoire. Le défaut a été corrigé.[^ms-cicd] Une étude universitaire a ensuite testé cinq configurations courantes chez quatre fournisseurs, et trouvé pour chacune au moins une attaque grave.[^gitinject]

![Une consigne placée dans le texte de la contribution est souvent repoussée ; placée dans un fichier de configuration, elle est lue avec une priorité plus haute](../../../../assets/ia-et-securite-gitinject-configuration.webp)

*Deux chemins pour la même attaque. En haut, la consigne est dans le texte de la contribution, et l’agent résiste souvent. En bas, elle est dans un fichier de configuration ajouté par cette contribution : l’agent la lit comme une règle du projet. Figure : [arXiv 2606.09935](https://arxiv.org/abs/2606.09935), figure 1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr).*

```mermaid
flowchart TB
    I["Ticket ou contribution<br/>d'un inconnu"] --> T["Travail 1 : agent<br/>lecture seule, sans secret"]
    T --> R["Résultat structuré<br/>étiquette, résumé"]
    R --> C["Contrôle<br/>format et valeurs permises"]
    C --> P["Travail 2 : sans IA<br/>jeton minimal, publie"]
    I -.->|à interdire| P
```


**La parade reprend la règle des trois conditions du chapitre 5.** Du contenu non fiable, des secrets et un moyen d’agir ou d’envoyer ne doivent jamais se trouver réunis dans la même étape. On sépare donc le travail en deux. Une première étape fait lire le texte à l’agent, sans aucun secret, et ne rend qu’un résultat contraint : une étiquette choisie dans une liste, un résumé. Une seconde étape, sans modèle, vérifie ce résultat et agit avec un jeton limité.

Les autres mesures relèvent de l’hygiène de ces chaînes. L’agent ne se déclenche pas pour un contributeur inconnu sans l’accord d’un mainteneur. Les fichiers de configuration d’agent proposés dans une contribution ne sont jamais chargés avant sa fusion. Les actions sont figées à une version précise. La machine qui exécute le travail est détruite ensuite. Et l’outil d’intégration se met à jour en urgence, comme un serveur exposé : la faille critique de TeamCity publiée le 2 décembre 2026 était visée par des attaquants dès le lendemain.[^teamcity]

**La fusion automatique reste la dernière frontière.** Un agent qui écrit, un autre qui relit et une chaîne qui publie forment une boucle où personne ne regarde. Deux modèles proches partagent les mêmes angles morts, et l’accord de l’un ne prouve rien sur le travail de l’autre. Au moins une personne identifiée approuve ce qui part en production, et son nom figure dans l’historique.

[^anssi-bsi]: ANSSI et BSI, [recommandations sur les assistants de programmation basés sur l’IA](https://cyber.gouv.fr/actualites/lanssi-et-le-bsi-publient-leurs-recommandations-de-securite-concernant-les-assistants-de-programmation-bases-sur-lia/), 4 octobre 2024.
[^slopsquatting-2]: Socket, [le slopsquatting](https://socket.dev/blog/slopsquatting-how-ai-hallucinations-are-fueling-a-new-class-of-supply-chain-attacks), 8 avril 2025. Selon l’[étude sur laquelle l’article s’appuie](https://arxiv.org/abs/2406.10279), les modèles commerciaux inventent au moins 5,2 % des noms de packages, les modèles ouverts 21,7 %.
[^cs47]: MITRE ATLAS, étude de cas AML.CS0047 ; CVE.org, [CVE-2025-8217](https://www.cve.org/CVERecord?id=CVE-2025-8217).

-----

[^promptpwnd]: Aikido Security, [*PromptPwnd*](https://aikido.dev/blog/promptpwnd-github-actions-ai-agents), décembre 2025.
[^ms-cicd]: Microsoft, [*Securing CI/CD in an agentic world*](https://www.microsoft.com/en-us/security/blog/2026/06/05/securing-ci-cd-in-agentic-world-claude-code-github-action-case), 5 juin 2026.
[^gitinject]: [*GitInject*](https://arxiv.org/abs/2606.09935), 2026 (prépublication).
[^teamcity]: [BleepingComputer](https://www.bleepingcomputer.com/news/security/critical-jetbrains-teamcity-flaw-exploited-to-hijack-build-agents/), 4 décembre 2026, à propos de CVE-2026-136858.
