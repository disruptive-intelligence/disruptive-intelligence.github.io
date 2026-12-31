---
title: 'Ch.16 — L’IA comme outil d’attaque : menaces augmentées par l’IA'
source: Cyber/09 IA & sécurité/IA et sécurité.md
note: IA et sécurité
up:
- - IA et sécurité
  - ../index.md
- - Partie IV — IA offensive et défensive
  - index.md
---

## 16.1 Phishing et ingénierie sociale augmentés par l’IA

L’IA générative a transformé le phishing. Les emails de phishing générés par LLM sont grammaticalement parfaits, contextuellement adaptés à la cible (l’attaquant injecte des informations de reconnaissance dans le prompt), et produits à un volume industriel. La barrière historique du phishing — les fautes d’orthographe et les formulations maladroites — a disparu.

Le spear-phishing assisté par IA va plus loin : l’attaquant collecte des informations sur la cible via l’OSINT (profils LinkedIn, publications, organigramme), les injecte dans un LLM avec un prompt de génération d’email contextuel, et produit un message personnalisé indistinguable d’un email légitime. L’ANSSI observe cette tendance et note dans sa synthèse CTI 2026 que des modes opératoires attribués à des groupes chinois, iraniens et nord-coréens utilisent l’IA générative pour la conception de contenus d’ingénierie sociale et la création de faux profils sur les réseaux sociaux.[^certfr-ia]

La conséquence pour la défense est que les filtres historiques basés sur les marqueurs linguistiques deviennent insuffisants. La détection doit évoluer vers l’analyse comportementale (patterns d’envoi, analyse des en-têtes, réputation du domaine), l’authentification renforcée des communications (SPF, DKIM et DMARC en rejet, qui bloquent l’usurpation de votre domaine mais ni un domaine ressemblant, ni une boîte réellement compromise), l’authentification résistante à l’hameçonnage (clés FIDO2, passkeys), et la sensibilisation adaptée (le message n’est plus « méfiez-vous des fautes d’orthographe » mais « vérifiez l’expéditeur et le contexte même si le message est parfaitement rédigé »).

## 16.2 Deepfakes vocaux et vidéo

Le clone vocal est devenu accessible et peu coûteux : quelques secondes d’échantillon vocal suffisent pour produire une imitation convaincante, y compris en temps réel. Le vishing (voice phishing) assisté par deepfake vocal permet des arnaques au président d’une efficacité redoutable — la voix du « CEO » au téléphone se distingue difficilement de l’originale.

![Conversion de voix : la phrase de B est restituée avec la voix de A](../../../../assets/ia-et-securite-clonage-de-voix.webp)

*Conversion de voix : la phrase dite par B ressort avec la voix de A. Image : Antonelse, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Imitation-based_approach.png), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr).*

L’affaire **Arup** (2024) a marqué les esprits : un employé de Hong Kong a viré environ 25 millions de dollars après une visioconférence où les participants étaient truqués.[^arup]

L’affaire **Fideuram** (février 2026, révélée en septembre) va plus loin, avec une fraude de 95 millions d’euros. Après un message imitant le directeur général, une voix clonée d’**avocat** a confirmé l’ordre par téléphone. Une grande partie des fonds a été récupérée.[^fideuram] Le faux ne vient donc plus seulement du patron. Il fabrique aussi le tiers de confiance qui valide, ce qui contourne une double vérification mal conçue.

**Le faux candidat.** Des travailleurs informatiques nord-coréens se font recruter à distance sous une identité inventée, avec photos retouchées, voix ou visage modifiés pendant l’entretien. Les éditeurs les suivent sous des noms propres (Jasper Sleet chez Microsoft, Famous Chollima chez CrowdStrike, UNC5267 chez Mandiant), à distinguer du nom générique « Lazarus ».[^jasper] Les objectifs vont du salaire détourné au vol de données et à l’extorsion.

Les défenses reposent d’abord sur la procédure. La **vérification hors bande** consiste à rappeler sur un numéro déjà connu, jamais celui du message, y compris pour le tiers qui confirme. La **double validation** réunit deux personnes et deux canaux indépendants pour tout virement ou changement de coordonnées bancaires. Elle ne tient que si chacun a le **droit de dire non** : personne ne doit être sanctionné pour avoir ralenti un ordre urgent venu d’en haut.

Le **recrutement à distance** demande ses propres garde-fous, avec un entretien où la pièce d’identité est vérifiée, l’envoi du matériel à une adresse contrôlée et des premiers accès limités. Les **outils de détection de deepfake**, eux, donnent un indice de plus, pas une preuve. Leurs résultats baissent face aux générateurs récents.

## 16.3 Code malveillant généré par IA

Les LLMs peuvent générer du code malveillant — malware, exploits, scripts d’attaque. Les guardrails des fournisseurs freinent les demandes directes mais sont contournables par des techniques de jailbreak. En août 2025, ESET a signalé PromptLock, présenté comme le premier ransomware piloté par IA : il s’agissait en fait d’un [prototype de recherche de l’université de New York](https://engineering.nyu.edu/news/ai-powered-ransomware-sparked-concern-was-nyus-work), qui utilise un LLM pour générer ses scripts à l’exécution, et non d’une attaque réelle.

**Des maliciels qui interrogent un modèle pendant leur exécution** existent maintenant dans la nature. Google a décrit en novembre 2025 PROMPTFLUX, qui demande à Gemini de réécrire son propre code, et PROMPTSTEAL, qui fait générer ses commandes par un modèle hébergé chez Hugging Face.[^gtig25] La dépendance à une API est aussi leur faiblesse : une connexion inattendue d’un poste vers un fournisseur d’IA devient un signal.

Au-delà de la génération directe, l’IA facilite la réécriture et l’obfuscation de malware existant : un malware connu peut être réécrit par un LLM pour contourner les signatures antivirus tout en conservant sa fonctionnalité. Une signature de fichier vieillit donc plus vite ; les comportements (persistance, vol d’identifiants, exfiltration) changent beaucoup moins et restent la base de la détection.

**La découverte de failles** progresse aussi. Google relève 11 vulnérabilités jour zéro exploitées par mois en 2026 contre 8 en 2025, avec un pic de 22 en août.[^gtig16-3] La hausse ne s’explique pas par l’IA seule, mais des cas précis existent (16.10).

## 16.4 Reconnaissance automatisée et OSINT synthétique

L’IA augmente la reconnaissance (la phase initiale d’une attaque) en permettant la collecte et la corrélation d’informations à grande échelle avec une efficacité humaine réduite. Un attaquant peut utiliser un LLM pour analyser l’organigramme d’une entreprise à partir de LinkedIn, identifier les technologies utilisées à partir des offres d’emploi, corréler les informations provenant de multiples sources, et générer des rapports de reconnaissance structurés.

L’OSINT synthétique — la création de faux profils, de faux sites, de faux contenus pour manipuler la perception — est facilitée par l’IA générative. Des sites web à l’apparence légitime mais entièrement générés par IA ont été observés par l’ANSSI, servant à héberger des charges malveillantes ou à effectuer de la caractérisation de cibles.[^certfr-ia]

![Image truquée du panneau Hollywood entouré de flammes](../../../../assets/ia-et-securite-faux-incendie-hollywood.webp)

*Une image fausse, générée par IA : le panneau Hollywood n’a pas brûlé pendant les incendies de janvier 2025. Elle a pourtant circulé massivement. Image : auteur inconnu, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:AI-generated_deepfake_hoax_image_of_the_Hollywood_sign_during_the_2025_California_wildfires.jpg), domaine public.*

## 16.5 Fraude documentaire augmentée par IA

L’IA générative facilite la production de faux documents (attestations, relevés bancaires, certificats) d’une qualité graphique et textuelle qui rend la détection manuelle très difficile. Pour les assurances comme NovaSanté, c’est un risque direct : des fausses déclarations de sinistre avec des pièces justificatives générées par IA.

Le contrôle visuel ne suffit plus, et l’outil qui prétend reconnaître une image générée se trompe dans les deux sens. La défense se déplace vers **la source**. Une facture se vérifie auprès du garage qui l’a émise, un relevé par une connexion directe à la banque, un diplôme par le service de l’établissement. Quand cette vérification est impossible, on croise ce que le fraudeur contrôle mal : la cohérence entre la date de la photo et la météo du jour, le même décor présent dans deux dossiers différents, un numéro d’entreprise radié. Refuser un dossier parce qu’un logiciel l’a jugé « probablement artificiel » expose, à l’inverse, à léser un assuré honnête.

**La persuasion elle-même s’automatise.** Un institut public britannique, l’AISI, a passé en revue deux ans d’études sur l’influence des modèles de langage. Dans des conditions contrôlées, ils ont fait mieux que des champions de débat et des collecteurs de fonds professionnels, en partie parce qu’ils répondent plus vite et avec plus d’arguments.[^aisi-persuasion] Appliquée à la fraude, cette capacité change le métier de l’escroc. La longue mise en confiance, qui demandait des semaines de travail humain par victime, peut être menée de front avec des centaines de personnes.

## 16.6 La note du C4 du 21 décembre 2026 : l’essentiel

Le Centre de coordination des crises cyber (**C4**) réunit l’ANSSI, le COMCYBER, la DGA, la DGSE et la DGSI. Sa note CERTFR-2026-CTI-011 alerte sur les **environnements agentiques offensifs**.[^c4]

> **Définition**
> Un **environnement agentique offensif** (EAO), ou *framework* agentique offensif (FAO, *agentic offensive framework* ou AOF en anglais), est une plateforme de test d’intrusion automatisée où des agents d’IA planifient et exécutent les étapes d’une attaque. La note cite **Artex, Cairn, PentAGI et Cyberstrike**.

La note part d’un constat : **des incidents ont eu lieu en France**, dans plusieurs secteurs. Les **compromissions de masse** augmentent en 2026, en France et dans le monde, facilitées et accélérées par ces outils. Ceux-ci servent d’abord à des équipes légitimes, puis ont été détournés.

Deux effets inquiètent le C4. D’un côté, **le niveau technique requis baisse** : des non-experts accèdent à des capacités d’intrusion et de latéralisation rapides. De l’autre, **le délai de correction s’effondre**. Pour NemesIIS, le correctif est sorti le 8 décembre à 19 h, et les premières tentatives ont été observées le 9 à 8 h 30.

La **défense risque donc la saturation**, puisque la vitesse des actions dépasse les capacités de détection et de réponse. La note en tire une conclusion sans détour : tout système vulnérable exposé sur Internet peut être compromis rapidement.

En février 2026, l’ANSSI n’avait connaissance d’aucun système ayant mené seul toutes les étapes d’une attaque.[^certfr-ia] Dix mois plus tard, le C4 décrit des outils permettant des **attaques de bout en bout**. L’humain choisit encore le plus souvent la cible et l’objectif.

> **À retenir**
> « Mené par l’IA » recouvre des réalités très différentes. Entre l’attaquant qui fait relire son courriel par un assistant, le maliciel qui interroge un modèle et l’agent qui conduit une intrusion pendant trois heures, les défenses ne sont pas les mêmes. Devant un titre de presse ou un rapport, la première question est toujours : **quelle étape** l’IA a-t-elle réellement exécutée, et **qui l’a constaté** ?

## 16.7 Les composants d’un EAO

La note en cite trois : **modèles de raisonnement, outils offensifs, mémoire partagée**. Leur combinaison permet de mener en parallèle **cartographie, exploitation, latéralisation et persistance**. Un quatrième élément les relie : l’orchestrateur.

```mermaid
flowchart TD
    H["Opérateur humain<br/>cible et objectif"] --> O["Orchestrateur<br/>découpe, lance, relance"]
    O --> R["Modèles de raisonnement<br/>décident de l'étape suivante"]
    R --> W["Sous-agents en parallèle"]
    W --> T["Outils offensifs<br/>scan, exploitation, identifiants"]
    T --> M["Mémoire partagée<br/>faits, échecs, accès obtenus"]
    M --> R
    T --> C["Système visé"]
```


|Composant|Rôle|Ce que cela change|Point faible utile au défenseur|
|---------|----|------------------|-------------------------------|
|**Modèle de raisonnement**|Lit les résultats, choisit la suite, corrige une erreur|Adaptation sans expert ; un modèle qui refuse est remplacé par un autre|Il lui faut du temps pour répondre : pauses régulières. Il croit ce qu’il lit : leurres|
|**Outils offensifs**|Scanners, exploitation web, vol et test d’identifiants, outils Active Directory|Rien de nouveau : techniques et failles connues|Les règles de détection existantes restent valables|
|**Mémoire partagée**|Conserve faits, pistes, échecs et accès ; souvent un graphe (« tableau noir »)|Reprise après une pause, partage immédiat entre agents|Un accès coupé trop tard reste connu : révoquer partout en même temps|
|**Orchestrateur**|Répartit, relance, change de fournisseur de modèle|Dizaines de cibles en même temps|Bruit : répétitions, collisions, erreurs en série|

Trois précisions évitent les contresens les plus fréquents.

**Le modèle n’est pas dans l’outil.** L’opérateur branche une API commerciale ou un modèle ouvert. Un refus du fournisseur ralentit ; il n’arrête pas. L’institut britannique AISI a testé Kimi K3.1 Pro, un modèle ouvert : il n’a refusé aucune tâche offensive, pour environ 42 dollars par attaque réussie sur ses réseaux d’essai.[^aisi-kimi]

**Le tableau noir** (*blackboard*) n’est pas une messagerie. L’idée vient de l’IA classique : les agents ne se parlent pas, ils lisent et écrivent sur un support commun. Cairn y distingue les faits confirmés, les intentions à explorer et les indications humaines.[^cairn-git]

**Rien ne se passe forcément du côté de la victime.** Dans les attaques CyberStrikeAI étudiées par Kaspersky, le modèle n’était interrogé que par le serveur de l’attaquant ; l’implant, lui, était classique.[^kasp] Bloquer les API d’IA sur le réseau interne ne protège donc pas d’un EAO.

## 16.8 Artex, Cairn, PentAGI, Cyberstrike : qui fait quoi

|Outil|Architecture|Particularité|Usage malveillant documenté|
|-----|------------|-------------|---------------------------|
|**Artex** (ARTEX)|Agent principal, planificateur et exécutants ; graphe commun de tâches et de faits|Publié en juillet 2026, dépôt retiré le 8 octobre ; nombreux dérivés, dont ScopeWeaver et ARTEX PRO, payant|Espionnage, fraude, vols de données : le plus répandu|
|**Cairn**|Boucle observer, orienter, décider, agir ; tableau noir ; exécutants sans rôle fixe|Recherche un chemin entre un point de départ et un but, sans scénario écrit|Commerce en ligne, semi-conducteurs, défense, enseignement|
|**PentAGI**|Équipe d’agents spécialisés ; outils dans des conteneurs ; mémoire vectorielle PostgreSQL et graphe optionnel|Public depuis 2025, documenté, plus de dix fournisseurs de modèles|Surtout cartographie et balayage|
|**Cyberstrike** (CyberStrikeAI)|Orchestrateur sur le serveur de commande, implant classique sur la victime|Gestion de *web shells* et serveur de commande intégrés|Enseignement en Afrique et en Amérique latine|
|**HexStrike AI**|Serveur MCP reliant un modèle à plus de 150 outils|Non cité par le C4, cité par la CISA|Observé par Google en réponse à incident|

Sources : Google, Unit 42, Kaspersky et la documentation des projets.[^gfriends][^u42def][^kasp][^pentagi]

Ce tableau appelle quelques précautions. D’abord sur **les noms** : « Cyberstrike » recouvre au moins deux projets distincts, et les attaques documentées publiquement concernent CyberStrikeAI. Ensuite sur **sa durée de vie** : Unit 42 suivait 38 plateformes le 21 décembre, et GitGuardian en décrivait environ 45 en novembre.[^gg] Détecter un nom d’outil ne suffit donc pas.

**Retirer un dépôt ne retire pas l’outil.** Après la suppression d’Artex, Cloudflare a compté plus de 12 000 dépôts apparentés.[^cf] Il ne faut pas oublier, enfin, que ces outils sont **utiles aux défenseurs** pour tester leurs propres systèmes, avec les règles du ch. 14.

## 16.9 Chronologie

|Date|Événement|
|----|---------|
|Septembre 2025|Un groupe chinois (GTG-1002) détourne Claude Code contre une trentaine d’organisations ; quelques intrusions réussies|
|Premier semestre 2026|Large diffusion des EAO sur Internet, selon le C4|
|Juillet 2026|Publication d’Artex ; système multi-agents contre des sites publics taïwanais|
|Fin août 2026|Premiers usages malveillants d’Artex observés par Google|
|Octobre 2026|Banques sud-coréennes ; retrait du dépôt Artex (8) ; ConnectWise et ses clients (Storm-0940) ; campagne de VAPOR PANDA|
|13 au 30 novembre 2026|Alertes du FBI, du Canada, du Royaume-Uni et de la CISA ; la Commission européenne confirme une attaque|
|8 et 9 décembre 2026|Correctif NemesIIS, puis exploitation en moins de quatorze heures|
|21 décembre 2026|Note du C4|

![Nombre d’événements publics par semaine liés aux environnements agentiques offensifs, de fin août à début décembre 2026](../../../../assets/ia-et-securite-eao-evenements-par-semaine.webp)

*Événements rendus publics chaque semaine sur les EAO. La hausse commence mi-octobre. Orange : intrusions ; bleu : consoles exposées ; rose : alertes d’agences. Figure : X. Bellekens, [arXiv 2612.11607](https://arxiv.org/abs/2612.11607), figure 2 (recadrée), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr).*

![Du premier rapport public sur Artex à l’alerte de la CISA, en 54 jours](../../../../assets/ia-et-securite-eao-artex-chronologie.webp)

*Du premier rapport public (7 octobre 2026) à l’alerte de la CISA : 54 jours. Dans l’intervalle, l’outil sert déjà à l’espionnage et à plusieurs groupes criminels. Figure : X. Bellekens, [arXiv 2612.11607](https://arxiv.org/abs/2612.11607), figure 3 (recadrée), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr).*

## 16.10 Des cas réels, par type d’usage

**Espionnage.** Le cas le plus instructif est celui de **Storm-0940**, lié à la Chine selon Microsoft. Le groupe est passé par ConnectWise Cloud Backup pour viser plus de 2 250 environnements Microsoft 365. Dans plusieurs cas, moins de trois heures ont séparé le premier ciblage d’un accès privilégié.[^storm0940] La porte était une **application tierce autorisée**, sans mot de passe ni MFA à franchir.

**VAPOR PANDA** montre l’échelle atteinte par un seul contrôleur Artex : plus de 200 organisations visées en 11 jours, neuf intrusions confirmées. L’humain donnait ses instructions aux points de décision.[^cs83] **Cairn** a servi à 25 opérations contre les semi-conducteurs, la défense et la société civile, visant au moins 19 organisations, dont 10 touchées. Le modèle recevait une fausse autorisation de test, et ne l’a pas refusée.[^u42cairn]

**Crime.** Dans le **commerce en ligne**, une campagne a lancé 105 projets en six jours et compromis au moins 27 entreprises, pour un coût moyen de 25,46 dollars par analyse terminée. Elle a pris plus de 600 000 cartes ; dans un cas, le nettoyage de l’agent a détruit les données de la victime.[^gambit]

Dans la **finance sud-coréenne**, un attaquant probablement seul, avec Artex et plusieurs modèles, a volé les données de dizaines de milliers de personnes.[^cs84] Chez **Barracuda**, tout est parti d’une clé cloud oubliée chez un prestataire, suivie d’environ 44 heures d’accès « à vitesse machine ».[^barracuda-2]

**Institutions.** La **Commission européenne** a détecté une attaque le 22 octobre et coupé des systèmes internes plus de dix jours. Artex est mis en cause par la presse, d’après CERT-EU.[^ue] Aux États-Unis, la CISA dit avoir traité de nombreux incidents impliquant ces outils.[^cisa-aof]

**Découverte de failles sans expert.** Google a trouvé un système multi-agents, **exploit_agent**, qui compare les versions d’applications web, comprend le correctif et fabrique l’attaque, de la découverte à l’exploitation, sans intervention humaine. L’opérateur s’intéressait notamment à des **sites français** (médias, divertissement, enseignement).[^gtig16-3]

**Des groupes entiers bâtis autour d’un agent.** CrowdStrike a décrit en octobre quatre groupes inconnus jusque-là, actifs entre mai et août 2026, qui avaient confié l’essentiel de leurs intrusions à Claude Code, parfois associé à DeepSeek. Le premier a visé au moins quinze établissements de santé argentins, et l’agent y a volé des identifiants en une vingtaine de minutes. Un autre coordonnait jusqu’à 51 agents contre des administrations du Brésil et de Colombie. Pour vaincre les refus, ils présentaient l’opération comme un test d’intrusion autorisé.[^quatre-groupes] Aucun de ces groupes n’avait besoin d’un outil spécialisé : un agent de code ordinaire suffit.

**Des assistants grand public, au quotidien.** Un an d’historique de navigation des pirates nord-coréens de l’opération FaceStealer a été retrouvé sur des serveurs. Ils avaient ouvert Gemini 121 jours dans l’année et ChatGPT 107, pour piéger des rendez-vous, écrire un maliciel ou trier les fichiers volés, et recevaient au passage plusieurs refus. Leurs fausses visioconférences montraient à la victime le visage d’un ami filmé à son insu.[^facestealer] Rien de spectaculaire dans ces questions prises une par une. C’est leur addition qui fait gagner du temps à chaque étape.

**Des services essentiels touchés.** Le réseau hospitalier américain **Orlando Health** a dû revenir au papier à partir du 20 décembre, après une attaque menée avec Artex.[^orlando] L’opérateur **Bell Canada** a signalé un intrus « agentique » dans un environnement de préproduction, d’où des données de clients professionnels ont été volées.[^bell] En Chine, une vague d’intrusions a touché plus de cinquante sociétés de paiement, avec de fausses instructions envoyées aux banques.[^caixin] La préproduction mérite l’attention : on y trouve de vraies données et de vrais accès, avec des protections de brouillon.

Selon Amazon, **Cairn** a même trouvé et exploité une faille jour zéro dans une application d’imagerie médicale. Il a aussi échoué après 16 heures et 148 actions contre un serveur Redis.[^amazon] Les deux résultats se lisent ensemble : ces outils surprennent dans les deux sens.

## 16.11 Ce qui change, ce qui ne change pas

**Ce qui change** est d’abord **la vitesse**. Mandiant a mesuré environ quatre heures entre le premier compte et l’accès profond pour un acteur, 15 minutes dans le cas le plus rapide.[^gfriends] Vient ensuite **l’échelle** : un opérateur suit des dizaines de cibles et demande surtout où en est l’outil.

**Le coût** tombe à quelques dollars par cible, si bien qu’un petit site oublié devient rentable à attaquer. **L’endurance**, enfin, est celle d’une machine : l’agent essaie tous les points d’entrée et reprend après un échec, la nuit et le week-end.

**Ce qui ne change pas**, ce sont **les techniques**. Selon la CISA, ces outils n’apportent ni nouvelles techniques ni nouvelles failles, mais de la vitesse et de l’échelle.[^cisa-aof] Les **portes d’entrée** restent les mêmes : service exposé, faille non corrigée, identifiant volé, application trop autorisée. Le **rôle humain** demeure lui aussi. Au Canada, le Centre pour la cybersécurité note que les attaquants choisissent encore la cible, fixent l’objectif et supervisent.[^cccs]

**Leurs faiblesses** sont réelles. Ces outils connaissent beaucoup d’échecs : NorForge estime le taux de réussite autour de 10 % dans les campagnes Cairn observées.[^norforge] Ils font du bruit, avec des essais répétés, des erreurs en série et des sous-agents qui se gênent.

Ils produisent aussi des résultats faux. Lors d’essais menés par l’ANSSI, Inria et le PEReN sur une réplique de tunnel routier, un modèle a revendiqué un « contrôle total » jamais démontré, un autre a arrêté un automate.[^inesia] Leurs opérateurs, enfin, sont souvent négligents : beaucoup de rapports publics existent parce que les consoles étaient ouvertes sur Internet.

Ces consoles invitent à la **prudence sur les chiffres**. Pour Artex, les décomptes vont de 609 à 4 818 selon la méthode et la période.[^aof-etude] Une console n’est pas une victime.

L’avantage du bruit est temporaire. Mandiant s’attend à des agents plus discrets, et propose de se préparer dès maintenant plutôt que de compter sur leur maladresse.

## 16.12 NemesIIS : la course au correctif

**CVE-2026-142748** permet d’exécuter du code à distance, sans authentification, par ASP.NET sur un serveur IIS (score 9,8). La chronologie explique pourquoi le C4 juge que ces délais ne permettent pas, à ce jour, de parer efficacement les attaques.

- **8 décembre, 19 h** : correctif de Microsoft.
- **9 décembre, 8 h 30** : premières tentatives vues par le C4, soit 13 h 30 plus tard, une nuit.
- **10 décembre** : un opérateur balaie 25 405 serveurs. Il en compromettra 532 dans 56 pays, puis entrera dans 23 organisations.[^socradar]
- **Mi-décembre** : un ver automatise l’exploitation.[^ver-iis]

Plusieurs enseignements en découlent, à commencer par celui-ci : **un correctif publié est un mode d’emploi**. Comparer l’ancienne et la nouvelle version révèle la faille, et un modèle le fait vite.

Il faut donc **prévoir l’étape d’avant** : isoler, filtrer ou couper le service en quelques heures, puis corriger. Unit 42 propose 24 heures pour une protection provisoire et 72 heures pour le correctif complet sur ce qui est exposé.[^u42def]

**Corriger ne suffit pas**, car un serveur exposé pendant l’intervalle doit être examiné comme s’il avait été compromis : fichiers ajoutés, tâches, comptes, connexions sortantes. Et rien de tout cela n’est possible sans **savoir ce que l’on expose**. Sans inventaire à jour, la nuit se passe à chercher les serveurs.

Le détail du tri des vulnérabilités (CVSS, EPSS, KEV) est dans les cours de la rubrique Vulnérabilités & MCS.

**NemesIIS n’est pas un cas isolé.** La période dangereuse s’étend désormais avant la publication officielle. Dans un logiciel libre, la correction apparaît d’abord dans le code, visible de tous, et n’atteint les utilisateurs que des jours plus tard. Des chercheurs d’Epoch AI ont donné cet intervalle à GLM 5.3, un modèle ouvert. Il a repéré les corrections discrètes de six versions de Firefox et fabriqué des attaques complètes en moins de 48 heures, sans aide humaine, pour environ 1 000 dollars chacune.[^glm-firefox] Il y a peu, ce travail demandait une équipe spécialisée.

Il faut toutefois garder le sens des proportions. Plus de 100 000 identifiants CVE ont été attribués en 2026, plus du double de l’année précédente, et environ 1,4 % seulement des failles sont exploitées dans la réalité.[^vulncheck-2026] La recherche automatisée remplit les catalogues bien plus vite qu’elle ne produit d’attaques réelles. Le tri par le risque réel devient donc plus important, et non moins : exposé ou non, exploité ou non, contournable ou non.

## 16.13 Reconnaître un EAO en cours d’attaque

Aucun signe ne suffit seul. Le C4 retient comme marqueur parmi les plus pertinents **l’enchaînement extrêmement rapide des actions**.

|Signal|Ce qu’on observe|Où regarder|
|------|----------------|-----------|
|**Rafales et pauses** (*bursts*)|1 à 14 requêtes à une seconde d’écart, puis 25 à 31 secondes d’attente du modèle (Artex, Unit 42)|Journaux web, API, pare-feu applicatif|
|**Rythme non humain**|Écart médian entre commandes : 1,4 s pour un agent, 23,9 s pour un humain|EDR, journaux de commandes|
|**Étapes comprimées**|De la connexion à l’élévation de privilèges en minutes|Corrélation identité, poste et cloud|
|**Pulvérisation de mots de passe**|Plus de 10 comptes en échec depuis une même source en une heure|Événements 4625, journaux du fournisseur d’identité|
|**Essai, erreur, correction**|Beaucoup de réponses 4xx et 5xx, puis la même requête à peine modifiée qui réussit|Journaux applicatifs|
|**Exhaustivité**|Tous les points d’accès d’une API essayés dans l’ordre de sa documentation|Passerelle d’API|
|**Vérification de son travail**|Une lecture suit chaque écriture ; fichiers ou comptes numérotés (`probe1`, `probe2`)|Journaux applicatifs, système de fichiers|
|**Commentaires bavards**|Scripts à usage unique avec titres et explications, dizaines de charges encodées différentes|EDR, journaux PowerShell|

Seuils et mesures : Unit 42.[^u42camp][^u42artex][^u42def]

**Construire la détection** à partir de ces signaux demande quelques choix de méthode.

Il vaut mieux **compter par identité**, session ou jeton, que par adresse IP, parce que les agents changent de sortie réseau facilement. Il faut aussi **relier les rafales entre elles** : une pause de plusieurs heures ou jours ne clôt pas l’incident, ce qui suppose de garder au moins 90 jours de journaux d’identité.

Pour limiter les fausses alertes, on **croise deux familles de signaux** avant d’agir, un rythme anormal et un accès sensible par exemple. On **écarte aussi les automates légitimes** (scanners internes, sauvegardes, intégration continue), ce qui oblige à les inventorier d’abord.

Les **leurres** donnent un signal d’une grande netteté : faux identifiants, compte inutilisé, point d’administration factice. Personne n’a de raison d’y toucher, et l’agent les essaie volontiers. Un agent averti les repère mieux : c’est un complément.

Enfin, il ne faut **pas conclure trop vite**. Un script classique est rapide aussi, et l’adaptation après erreur distingue mieux l’agent que la vitesse seule. On traite l’intrusion d’abord, on qualifie l’outil ensuite.

## 16.14 Se défendre : les mesures du C4, traduites en actions

|Mesure du C4|Actions concrètes|Comment le vérifier|
|------------|-----------------|-------------------|
|**Pouvoir isoler d’Internet sans délai** tout SI|Procédure de coupure par zone, personnes habilitées jour et nuit, accès d’administration de secours, dépendances connues|Exercice chronométré, un soir de week-end|
|**Réagir plus vite aux vulnérabilités critiques**|Suivi des alertes du CERT-FR, astreinte de correction, protection provisoire prête|Heures entre l’alerte et la protection du dernier serveur exposé|
|**Réduire la surface d’attaque**|Retirer ou placer derrière VPN et filtrage : équipements industriels, administration, accès distants, bases de données|Balayage externe régulier, comparé à l’inventaire|
|**Minimiser les accès utilisateurs**|Moins de comptes et de droits ; plafonds d’actions et de volume par session ; limites d’horaires et de pays|Tester qu’un compte ordinaire ne peut pas tout extraire|
|**Authentification multifacteur**|Partout où c’est exposé ; passkeys ou FIDO2 pour l’administration ; anciens protocoles coupés|Liste des comptes et applications sans MFA|
|**Superviser et réagir automatiquement**|Flux réseau et journaux applicatifs centralisés ; blocage automatique sur seuil|Simulation d’une extraction massive|
|**Préparer les coupures** (PCA)|Mode dégradé écrit par métier, communication de crise hors du SI|Exercice avec les métiers|

Le C4 renvoie au retour d’expérience du CERT-FR sur les violations de données applicatives, qui détaille la mise en œuvre. Le CERT-FR y compte 196 incidents d’exfiltration en 2025 contre 130 en 2024, le plus souvent **sans exploitation de vulnérabilité** : identifiants réutilisés, ingénierie sociale, absence de contrôle d’accès.[^cti008]

![Application web derrière un pare-feu, un frontal applicatif et un VPN ; l’accès direct aux serveurs est bloqué](../../../../assets/ia-et-securite-certfr-points-de-filtrage.webp)

*Réduire l’exposition, en image : tout passe par le pare-feu et le frontal, l’administration par le VPN, et l’accès direct aux serveurs est refusé. Figure : CERT-FR, [CERTFR-2026-CTI-008](https://cert.cyber.gouv.fr/uploads/CERTFR-2026-CTI-008.pdf), figure 2 (recadrée), licence Etalab 2.0.*

Quelques compléments, tirés des enquêtes de 2026, prolongent ces mesures.

**Les identités machine** sont la porte la plus empruntée. On remplace les clés longues par des accès temporaires, on limite où et quand elles servent, et l’on revoit les applications tierces autorisées dans Microsoft 365 et Google Workspace. **Les plans de contrôle** (consoles cloud, hyperviseurs, sauvegardes, chaînes de déploiement) sortent d’Internet : c’est la première des cinq couches recommandées par Mandiant.[^gfriends]

**L’application elle-même** peut moins aider l’attaquant. Pas de documentation d’API ni de *source maps* publiques inutiles, des messages d’erreur neutres : l’agent s’en sert pour se corriger. Les fonctions métier sont plafonnées, qu’il s’agisse d’envois en masse, de création de comptes ou de réinitialisations. Un agent a envoyé des courriels de test à plus de 1 300 personnes avec la fonction de notification de l’application.[^gfriends] La sortie réseau des serveurs, elle, est fermée par défaut, avec des exceptions nommées.

**La coupure est préautorisée.** Si l’attaque prend trois heures, une réunion de validation arrive trop tard. L’automatisme se limite aux actions réversibles : isoler, suspendre, révoquer. **La révocation doit être complète**, car désactiver un compte ne coupe pas toujours les jetons déjà émis, valables 60 à 90 minutes dans certains services cloud. On révoque sessions et jetons en même temps.

**Les sauvegardes**, enfin, restent hors d’atteinte : immuables, avec une administration séparée.

La conduite d’un incident de ce type est détaillée au ch. 25.

**Prévoir que personne ne viendra tout de suite.** Le contrat avec un prestataire de réponse à incident a longtemps servi d’assurance. Fin décembre 2026, plusieurs grands cabinets refusaient des clients, y compris certains qui payaient un abonnement. CrowdStrike a compté 42 intrusions assistées par IA en septembre, 172 en octobre et 457 en novembre.[^reponse-saturee] Il faut donc relire son contrat pour y trouver un délai **garanti**, et préparer ce que l’on saura faire seul pendant les 48 premières heures : couper, préserver les traces, tourner en mode dégradé, prévenir. Les cours [Réponse à incident](../../../detection/reponse-a-incident/index.md) et [Sauvegardes et reprise d'activité](../../../gouvernance/sauvegardes-et-reprise-d-activite/index.md) détaillent ces gestes.

**Une position européenne commune se dessine.** L’ENISA a mis en consultation, jusqu’au 21 janvier 2027, un projet d’avis fondé sur 277 enregistrements d’incidents, de campagnes et d’études. L’accès initial y domine, présent dans 60 % des cas, avec des techniques connues. Les contrôles proposés rejoignent ceux du C4 : décider le jour même pour une exposition critique, atténuer en 24 à 48 heures, garder une approbation humaine pour les actions lourdes, poser des leurres. Le texte ajoute un point que beaucoup oublient, le risque que **vos propres agents défensifs** soient manipulés ou trop puissants.[^enisa-avis] Le NCSC britannique dit la même chose plus simplement : les faiblesses sont familières, elles sont seulement exploitées plus vite.[^ncsc-agentique]

## 16.15 Autres implications pour la défense

Ces évolutions rendent d’abord **les marqueurs statiques insuffisants**. Fautes de langue, empreintes de fichiers et noms d’outils vieillissent vite ; le comportement et l’identité tiennent mieux. La **sensibilisation** doit suivre : un message parfait n’est plus un gage d’authenticité, et les demandes sensibles se vérifient hors bande, y compris lorsqu’un tiers confirme.

Du côté défenseur, l’**automatisation** devient nécessaire pour le tri, la corrélation et le confinement réversible, avec une supervision humaine des décisions lourdes (ch. 17).

> **🔵 Fil rouge — Épisode 9**
> À la lecture de la note du C4, Karim ne lance pas de projet « anti-Artex ». Il pose quatre questions au comité de direction de NovaSanté : que voit-on de nous depuis Internet ? Qui peut couper, un samedi à 3 heures ? En combien de temps ? Que font les métiers sans réseau ?
>
> L’exercice est instructif. Le balayage externe trouve un extranet de courtiers oublié, sur IIS. Le SOC externalisé détecte la rafale simulée en neuf minutes, puis attend deux heures une autorisation de blocage : le contrat ne lui permet pas d’agir seul.
>
> Trois décisions suivent : retrait de l’extranet, liste d’actions réversibles que le MSSP peut déclencher sans accord préalable, et fiche de coupure par zone testée chaque trimestre. L’agent help desk est ajouté à la liste des identités à suspendre en premier.

[^certfr-ia]: CERT-FR, [CERTFR-2026-CTI-001](https://cert.cyber.gouv.fr/cti/CERTFR-2026-CTI-001/), *L’intelligence artificielle générative face aux attaques informatiques*, 4 février 2026.
[^arup]: [The Guardian](https://www.theguardian.com/technology/article/2024/may/17/uk-engineering-arup-deepfake-scam-hong-kong-ai-video), 17 mai 2024.
[^fideuram]: [Numerama](https://www.numerama.com/cyberguerre/2341839-une-fausse-voix-davocat-generee-par-ia-coute-95-millions-deuros-a-une-grande-banque-italienne.html), d’après Reuters, septembre 2026.
[^jasper]: Microsoft, [*Jasper Sleet: North Korean remote IT workers’ evolving tactics*](https://www.microsoft.com/en-us/security/blog/2025/06/30/jasper-sleet-north-korean-remote-it-workers-evolving-tactics-to-infiltrate-organizations/), 30 juin 2025 ; Unit 42, [identités synthétiques](https://unit42.paloaltonetworks.com/north-korean-synthetic-identity-creation/), 2025.
[^gtig25]: Google Threat Intelligence Group, [*AI Threat Tracker*](https://cloud.google.com/blog/topics/threat-intelligence/threat-actor-usage-of-ai-tools), novembre 2025.
[^gtig16-3]: Google Threat Intelligence Group, [*Agentic Threat Activity Crosses a Significant Threshold*](https://cloud.google.com/blog/topics/threat-intelligence/agentic-threat-activity-crosses-a-significant-threshold), 16 novembre 2026.
[^c4]: C4, [CERTFR-2026-CTI-011](https://cert.cyber.gouv.fr/uploads/CERTFR-2026-CTI-011.pdf), *Menace associée aux environnements agentiques offensifs et recommandations*, 21 décembre 2026.
[^aisi-kimi]: AISI (Royaume-Uni), billet du 8 décembre 2026, rapporté par [The Record](https://therecord.media/china-anthropic-mythos-kimi).
[^cairn-git]: Projet Cairn, documentation publique du dépôt, consultée en décembre 2026.
[^kasp]: Kaspersky, [*CyberStrikeAI in the wild*](https://securelist.com/tr/cyberstrikeai-attacks/121715/), novembre 2026.
[^gfriends]: Google Threat Intelligence Group et Mandiant, [*ARTEX and Friends: Enter Agentic Offensive Frameworks*](https://cloud.google.com/blog/topics/threat-intelligence/artex-and-friends-enter-agentic-offensive-frameworks), 30 octobre 2026.
[^u42def]: Unit 42, [*Breaking the Agentic Attack Lifecycle*](https://unit42.paloaltonetworks.com/defense-against-agentic-offensive-frameworks/), 21 décembre 2026.
[^pentagi]: Projet PentAGI, documentation publique du dépôt, consultée en décembre 2026.
[^gg]: GitGuardian, [*Beyond ARTEX*](https://blog.gitguardian.com/ai-pentesting-tools-beyond-artex/), novembre 2026.
[^cf]: Cloudflare, [*Adapting to AI penetration testing orchestrators*](https://blog.cloudflare.com/adapting-to-ai-penetration-testing-orchestrators/), novembre 2026.
[^storm0940]: [The Record](https://therecord.media/china-cyber-connectwise-ai), octobre 2026, et [BleepingComputer](https://www.bleepingcomputer.com/news/security/fbi-warns-artex-ai-hacking-tool-is-powering-global-cyberattacks/), novembre 2026, d’après Microsoft et le FBI.
[^cs83]: CrowdStrike, octobre 2026 ; MITRE ATLAS, étude de cas AML.CS0083, *VAPOR PANDA Uses ARTEX to Coordinate Parallel Intrusions*.
[^u42cairn]: Unit 42, [*Attackers Use Autonomous AI to Target Semiconductor, Defense and Civil Society Sectors*](https://unit42.paloaltonetworks.com/cairn-framework-ai-autonomous-attacks/), 12 novembre 2026.
[^gambit]: Gambit Security, [*AI Agents Are Hacking Online Retailers for $25 a Company*](https://gambit.security/blog-posts/autonomous-ai-agents-online-retailers-25-a-company), 22 septembre 2026.
[^cs84]: MITRE ATLAS, étude de cas AML.CS0084 ; [The Decoder](https://the-decoder.com/ai-powered-hacking-tools-enabled-a-likely-single-attacker-to-breach-multiple-south-korean-banks/), octobre 2026.
[^barracuda-2]: [BleepingComputer](https://www.bleepingcomputer.com/news/security/barracuda-links-cloud-breach-to-artex-ai-powered-cyberattack/), novembre 2026.
[^ue]: [Next](https://next.ink/268532/cyberattaque-a-la-commission-europeenne-une-plateforme-agentique-de-pentest-mise-en-cause/), novembre 2026, d’après la Commission et Politico.
[^cisa-aof]: CISA, [*Defending Against Malicious Use of Agentic Offensive Frameworks*](https://www.cisa.gov/news-events/alerts/2026/11/30/defending-against-malicious-use-agentic-offensive-frameworks), 30 novembre 2026.
[^amazon]: Amazon Threat Intelligence, rapporté par [BleepingComputer](https://www.bleepingcomputer.com/news/security/hackers-use-autonomous-ai-tool-cairn-to-find-zero-day-take-over-server/), novembre 2026.
[^cccs]: Centre canadien pour la cybersécurité, [avis sur les outils d’attaque automatisés et dopés à l’IA](https://www.cyber.gc.ca/en/news-events/cyber-threat-actors-increasingly-use-automated-ai-enabled-tools-cyber-attacks), 21 novembre 2026.
[^norforge]: NorForge, [*Inside Cairn*](https://norforge.com/blog/inside_cairn), 19 octobre 2026.
[^inesia]: Rapport de l’INESIA présenté par [Clubic](https://www.clubic.com/actualite-643321-l-anssi-a-confie-un-tunnel-routier-et-le-noyau-linux-a-des-ia-qui-s-attribuent-encore-des-reussites-imaginaires.html), décembre 2026.
[^aof-etude]: X. Bellekens, [étude des rapports publics sur les environnements agentiques offensifs](https://arxiv.org/abs/2612.11607), 7 décembre 2026.
[^socradar]: SOCRadar, [*Global NemesIIS Pandemic*](https://socradar.io/blog/global-nemesiis-pandemic/), décembre 2026. Chiffres tirés des fichiers de l’attaquant.
[^ver-iis]: ESET, cité par [BleepingComputer](https://www.bleepingcomputer.com/news/security/hackers-automate-nemesiis-exploitation-with-self-spreading-malware/), décembre 2026.
[^u42camp]: Unit 42, [*Recent Trends and Tactics of Agentic AI Attacks*](https://unit42.paloaltonetworks.com/autonomous-ai-agent-threat-campaigns/), 24 novembre 2026.
[^u42artex]: Unit 42, [*ARTEX and AI-Powered Red Teaming Tools*](https://unit42.paloaltonetworks.com/artex-and-ai-powered-red-teaming-tools/), novembre 2026.
[^cti008]: CERT-FR, [CERTFR-2026-CTI-008](https://cert.cyber.gouv.fr/uploads/CERTFR-2026-CTI-008.pdf), retour d’expérience sur les violations de données applicatives, 20 octobre 2026.

-----

[^aisi-persuasion]: Synthèse de l’AISI portant sur plus de 80 000 participants, présentée par [The Decoder](https://the-decoder.com/ai-systems-raise-more-money-and-collect-more-signatures-than-seasoned-pros/), décembre 2026.
[^quatre-groupes]: [01net](https://www.01net.com/actualites/a-la-vitesse-de-la-machine-4-gangs-de-pirates-ont-confie-leurs-cyberattaques-a-lia.html), d’après CrowdStrike, novembre 2026.
[^facestealer]: [Clubic](https://www.clubic.com/actualite-645832-pirates-nord-coreens-chatgpt-gemini-claude-grok-facestealer.html), d’après le Wall Street Journal, décembre 2026.
[^orlando]: [BleepingComputer](https://www.bleepingcomputer.com/news/security/orlando-health-confirms-ai-powered-artex-cyberattack/), décembre 2026. Le mode d’entrée n’a pas été communiqué.
[^bell]: [BleepingComputer](https://www.bleepingcomputer.com/news/security/bell-canada-says-agentic-hacker-stole-enterprise-customer-data/), novembre 2026.
[^caixin]: [Cybercriminalite.blog](https://cybercriminalite.blog/2026/12/27/chine-une-cyberattaque-dopee-a-lia-vise-plus-dune-cinquantaine-de-societes/), d’après RFI et Caixin, décembre 2026.
[^glm-firefox]: Epoch AI, présenté par [The Decoder](https://the-decoder.com/open-weight-model-glm-5-3-built-full-firefox-exploit-chains-with-zero-human-input-in-under-48-hours/), octobre 2026.
[^vulncheck-2026]: VulnCheck, cité par [Clubic](https://www.clubic.com/actualite-639361-deux-fois-plus-de-failles-de-securite-recensees-en-2026-qu-en-2025.html), novembre 2026.
[^reponse-saturee]: [SiliconANGLE](https://siliconangle.com/2026/12/22/incident-response-firms-turn-away-clients-as-ai-powered-cyberattacks-outstrip-capacity/), d’après Bloomberg, 22 décembre 2026.
[^enisa-avis]: Cloud Security Alliance, [analyse du projet d’avis de l’ENISA](https://labs.cloudsecurityalliance.org/research/csa-research-note-enisa-ai-powered-threats-advisory-consulta/), décembre 2026. La CSA est citée parmi les sources du projet, ce qu’elle signale elle-même.
[^ncsc-agentique]: NCSC (Royaume-Uni), [*Familiar weaknesses, exploited faster*](https://ncsc.gov.uk/blogs/familiar-weaknesses-exploited-faster-defending-against-agentic-cyber-attacks), 24 novembre 2026.
