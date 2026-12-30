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

[^anssi-bsi]: ANSSI et BSI, [recommandations sur les assistants de programmation basés sur l’IA](https://cyber.gouv.fr/actualites/lanssi-et-le-bsi-publient-leurs-recommandations-de-securite-concernant-les-assistants-de-programmation-bases-sur-lia/), 4 octobre 2024.
[^slopsquatting-2]: Socket, [le slopsquatting](https://socket.dev/blog/slopsquatting-how-ai-hallucinations-are-fueling-a-new-class-of-supply-chain-attacks), 8 avril 2025. Selon l’[étude sur laquelle l’article s’appuie](https://arxiv.org/abs/2406.10279), les modèles commerciaux inventent au moins 5,2 % des noms de packages, les modèles ouverts 21,7 %.
[^cs47]: MITRE ATLAS, étude de cas AML.CS0047 ; CVE.org, [CVE-2025-8217](https://www.cve.org/CVERecord?id=CVE-2025-8217).

-----
