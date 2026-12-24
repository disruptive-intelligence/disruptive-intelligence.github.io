---
title: 'Chapitre 39 — IA et dark web : menaces émergentes et défensives'
source: Cyber/01 CTI & renseignement/Menace cyber/Dark Web.md
note: Dark Web
up:
- - Dark Web
  - ../index.md
- - Partie VII — Cas d'usage, tendances et prospective
  - index.md
---

L'**intelligence artificielle générative** transforme l'écosystème dark web depuis 2022-2023. Ce chapitre cartographie les usages observés, en menaces et en défenses, et anticipe les évolutions.

## 39.1 L'arrivée des LLM dans le dark web

L'arrivée publique des LLM (ChatGPT novembre 2022, puis cascade — Claude, Gemini, Llama open source, etc.) a immédiatement été détournée. Plusieurs angles.

**Bypass des garde-fous des LLM commerciaux**. Les LLM mainstream (OpenAI, Anthropic, Google) ont des restrictions contre usages malveillants. Techniques de jailbreaking, prompt injection, role-playing — apparaissent rapidement dans la communauté cybercriminelle. Efficacité variable selon les versions. S'y ajoute le **vol d'accès** : clés d'API et comptes d'IA figurent dans les logs de stealers et se revendent.

**Modèles alternatifs sur dark web**. Émergence de LLM spécifiquement marketés pour usage criminel.

- **WormGPT** (2023) : fondé sur GPT-J, vendu autour de 60 à 100 euros par mois, fermé la même année sous l'effet de la publicité. Le nom est devenu une **marque générique**.
- **Variantes récentes** : en 2025, Cato Networks a montré que deux « WormGPT » étaient en fait Grok et Mixtral, détournés par des consignes et vendus sur Telegram[^wormgpt].
- **FraudGPT, WolfGPT, EvilGPT…** : beaucoup de publicité, parfois rien derrière. Des **arnaques entre criminels**, là aussi.
- **DarkBERT** : à l'origine, un modèle universitaire coréen entraîné sur des textes du dark web. Le nom a été repris par des vendeurs : ne pas confondre.

**Usage des LLM open source**. Les LLM open source (Llama, Mistral, Qwen, DeepSeek…) ont souvent une licence qui interdit ces usages, mais **rien ne l'impose techniquement** : exécutés localement, sans journal chez un fournisseur, leurs refus peuvent être retirés. Pour l'enquêteur, il n'y a alors personne à réquisitionner.

## 39.2 Les usages offensifs

**Génération de phishing**. LLM produisent emails de phishing en multiples langues, avec qualité linguistique excellente — fin du « phishing avec fautes d'orthographe identifiable ». Personnalisation à grande échelle (mention de détails du destinataire scrapés sur LinkedIn).

**Génération de code malveillant**. LLM aident à écrire malware. Trois paliers observés : aide au développement (courant), logiciel qui **interroge un modèle pendant l'attaque** (LAMEHUG, attribué à APT28 en 2025), agent qui enchaîne lui-même les étapes (§39.10).

**Génération de contenu pour social engineering**. Pretexts crédibles, scénarios élaborés, faux profils LinkedIn cohérents.

**Deepfakes vocaux**. Voice cloning à partir de quelques secondes d'audio. Usage : fraude au CEO (faux appel téléphonique du CEO demandant transfert urgent). Cas documentés multiples 2023-2025.

**Deepfakes vidéo**. Plus complexes mais accessibles. Usage : usurpation d'identité en visio-conférence (un employé voit son CEO en visio demandant transfert — c'est un deepfake animé). Incident à grande échelle documenté à Hong Kong début 2024 (Arup, environ 25 M USD perdus après une visioconférence où tous les autres participants étaient faux).

**Vishing automatisé**. Appels téléphoniques automatisés avec voix IA, conversation interactive. Plus convaincant que les robocalls classiques. En émergence.

**Génération de leak sites et phishing kits**. Création accélérée d'infrastructures cosmétiques.

**Reconnaissance et profilage**. LLM aident à analyser des grandes quantités de données OSINT pour profiler des cibles.

**Translation et adaptation linguistique**. Acteurs russophones produisent emails phishing impeccables en français, anglais, allemand.

## 39.3 Les marchés IA criminels

**Marketplaces**. Plusieurs marketplaces dark web et Telegram listent des **services IA criminels** :

- Génération de phishing emails personnalisés.
- Génération de malware sur commande.
- Voice cloning à la demande.
- Deepfake vidéo à la commande, et surtout **contournement des contrôles d'identité** par vidéo.
- Faux profils LinkedIn générés (avec photo, historique).
- LLMs sans restrictions par abonnement.

**Prix**. Peu fiables : annonces courtes, services souvent fictifs, aucun relevé public solide. Retenir la tendance : le coût d'un faux convaincant s'approche de zéro, ce qui se paie est la **mise en œuvre** (compte ouvert, contrôle passé, appel réussi).

**Évolution**. Une bonne partie de ces usages n'a plus besoin du dark web : les outils ordinaires suffisent.

## 39.4 Les usages défensifs

L'IA n'est pas qu'offensive. Côté défensif, applications croissantes.

**Détection d'anomalies**. ML pour détecter comportements anormaux (fraude, intrusion, exfiltration). Complète les règles, ne les remplace pas : le taux de faux positifs décide de l'utilité.

**Analyse de logs à grande échelle**. SIEM augmentés par ML, threat hunting assisté par LLM.

**Classification de threat intelligence**. Tri automatique des alertes, scoring de pertinence, regroupement des indicateurs liés.

**Analyse stylométrique automatisée**. Pour pivoting et corrélation pseudonymes (Ch.29).

**Synthèse de rapports**. LLM aident l'analyste à rédiger rapports plus vite, à synthétiser corpus volumineux. **Deux garde-fous** : relire chaque fait à la source, et ne jamais coller de données client ou volées dans un service externe non prévu au contrat.

**Détection de deepfakes**. Outils dédiés (Reality Defender, Hive et autres). Video Authenticator, annoncé par Microsoft en 2020, n'a jamais été ouvert au public. Course offense/défense permanente.

**Détection de phishing IA-généré**. Peu utile en soi : beaucoup d'entreprises écrivent aussi leurs courriels avec une IA. Chercher l'**intention** (urgence, changement de RIB, lien) et l'infrastructure.

**Veille dark web automatisée**. LLM analysent posts forums, traduisent, classifient. Réduit la charge humaine. Attention au texte piégé : un message de forum peut contenir une **instruction destinée au modèle** (injection de consigne). L'outil qui lit ne doit pas pouvoir agir.

**Sandboxing intelligent**. ML pour analyser comportements de fichiers suspects, détecter malware obfusqué.

## 39.5 Les marchés défensifs IA

Côté défense, écosystème commercial structuré.

**Vendors mainstream** intégrant IA : Microsoft Security Copilot, CrowdStrike Charlotte AI, SentinelOne Purple AI, Google, Palo Alto Networks, Recorded Future.

**Vendors spécialisés** : entreprises focused sur détection deepfake, sur détection phishing IA, sur threat intelligence avec LLM.

**Open source** : projets variés, performance variable.

**Standards émergents** : initiatives de watermarking (C2PA pour authentification de contenus), provenance des contenus.

## 39.6 Le problème de la prolifération

L'IA criminelle pose un problème structurel : **prolifération vers acteurs moins sophistiqués**.

Avant IA : compromettre une entreprise nécessitait compétences techniques. Phishing efficace requérait talent linguistique. Deepfake nécessitait expertise.

Avec IA : un acteur sans compétences profondes peut produire phishing crédible, malware basique, deepfake convaincant. Le **plancher technique** descend.

**Impact** : explosion potentielle du volume d'attaques. Plus d'attaquants, attaques plus crédibles.

**Mais** : l'IA défensive aussi proliférise. Les organisations sans compétences cyber peuvent maintenant déployer des outils défensifs IA pré-emballés. Course technologique.

**Résultat net** : incertain. Hypothèses possibles : (a) avantage offensif court terme (les défenseurs sont réactifs), puis stabilisation ; (b) avantage défensif long terme (correction plus rapide des failles, meilleure détection) ; (c) escalade continue sans déséquilibre net. Le facteur qui compte déjà : le **délai** entre une faille publiée et son exploitation se réduit, donc le temps pour corriger aussi.

## 39.7 La menace deepfake spécifique

Les deepfakes méritent un traitement à part car leur impact peut être disproportionné.

**Types** :

- **Fraude financière** : faux CEO en visio demandant transfert. Cas Arup (2024).
- **Désinformation politique** : fausses déclarations de dirigeants pour influencer.
- **Sextorsion** : fausses images/vidéos compromettantes pour chantage. Pratique en croissance contre individus.
- **Diffamation** : faux contenus pour discréditer cibles.
- **Manipulation boursière** : faux contenus déstabilisant titres cotés.

**Défenses** :

- Procédures double-vérification pour transactions critiques (canal indépendant, code secret).
- Sensibilisation employés, avec un droit explicite de **raccrocher et rappeler**, même face à un dirigeant.
- Outils de détection technique.
- Watermarking des contenus officiels (provenance vérifiable).
- Cadre réglementaire émergent (règlement européen sur l'IA : obligation de signaler les contenus truqués, en application depuis le 2 août 2026[^ai-act]).

**Limites** : la course détection/génération est asymétrique. Les générateurs s'améliorent plus vite que les détecteurs. Approche structurée : ne pas se reposer uniquement sur détection technique, ajouter procédures organisationnelles.

## 39.8 Les hallucinations et leurs implications criminelles

Les LLM **hallucinent** — produisent affirmations confiantes mais incorrectes. Pour un criminel utilisateur, conséquence ambivalente.

**Pour le criminel** : LLM peut produire malware qui ne fonctionne pas, conseils techniques erronés, identifiants fictifs. Réduit la fiabilité de l'IA criminelle pour acteurs peu sophistiqués qui ne peuvent pas vérifier.

**Pour la défense** : l'erreur factuelle reste un indice (référence de commande inexistante, service qui n'existe pas), mais elle signale une **campagne générique**, pas forcément une IA. Côté défenseur, la même faiblesse frappe : un rapport écrit par un modèle peut inventer un IoC ou une source.

**Évolution** : les hallucinations diminuent avec versions. RAG (Retrieval Augmented Generation) atténue. Mais ne disparaîtront pas totalement.

## 39.9 Le cadre réglementaire

**Règlement européen sur l'IA (2024)**. Cadre majeur. Obligations de transparence, classification de risques, interdictions de certains usages (manipulation, social scoring), exigences pour les systèmes à haut risque, **reportées** au 2 décembre 2027 et au 2 août 2028 selon les cas[^ai-act]. Impact sur produits commerciaux IA, peu d'impact direct sur usage criminel (qui est déjà illégal).

**États-Unis**. Le décret d'octobre 2023 sur la sécurité de l'IA a été **abrogé en janvier 2025**. L'encadrement passe par les États et par des normes volontaires.

**Initiatives sectorielles**. Standards C2PA, watermarking, partenariats public-privé.

**Pour l'analyste** : connaître ces cadres, anticiper les obligations qu'ils créent pour les organisations clients (déploiement IA légal, gestion des risques).

## 39.10 Anticipation 2026-2030

Tendances probables.

**Multi-modalité IA**. Combinaison voix + vidéo + texte cohérent dans deepfakes. Contenus indistinguables du réel pour œil humain non-formé.

**Agents IA autonomes**. L'IA capable d'exécuter chaînes d'actions complexes (recon, exploitation, exfiltration). Ce n'est plus une projection :

- **GTG-1002** (novembre 2025) : Anthropic décrit un acteur qu'elle juge chinois et étatique, dont un agent aurait mené 80 à 90 % des tâches contre une trentaine de cibles. Des chercheurs ont regretté l'absence d'indicateurs techniques[^gtg1002].
- **PromptLock** (août 2025) : annoncé comme premier rançongiciel à IA, c'était un **prototype universitaire** repéré sur VirusTotal[^promptlock]. Bon rappel : vérifier avant de relayer une « première mondiale ».
- **Limite** : les agents se trompent, inventent des identifiants et font du bruit. La détection par comportement reste valable.

**LLMs domain-specific criminels**. Modèles fine-tunés sur larges corpus criminels (malware code, phishing samples, fraud schemes). Performance technique en hausse.

**IA dans investigations défensives**. Analystes augmentés par agents qui automatisent collecte, corrélation, première analyse — humain valide et oriente.

**Régulation accrue**. Marquage des contenus générés (UE), obligations de provenance, avec une limite évidente : un criminel ne marque rien.

**Course armements**. Pas d'équilibre attendu — chaque progrès offensif appelle progrès défensif et vice versa.

Pour l'analyste actuel, **rester à jour** sur l'évolution IA est devenu une compétence centrale. Dater chaque affirmation sur l'IA, comme on date un prix.

[^wormgpt]: Cato Networks, [des variantes de WormGPT fondées sur Grok et Mixtral](https://www.catonetworks.com/blog/cato-ctrl-wormgpt-variants-powered-by-grok-and-mixtral/), juin 2025.
[^ai-act]: [Calendrier révisé du règlement européen sur l'IA](https://artificialintelligenceact.eu/ai-act-explorer/digital-omnibus/).
[^gtg1002]: Anthropic, [première campagne d'espionnage orchestrée par IA](https://assets.anthropic.com/m/ec212e6566a0d47/original/Disrupting-the-first-reported-AI-orchestrated-cyber-espionage-campaign.pdf), novembre 2025 ; [doutes de chercheurs](https://www.bleepingcomputer.com/news/security/anthropic-claims-of-claude-ai-automated-cyberattacks-met-with-doubt/), BleepingComputer.
[^promptlock]: NYU Tandon, [le rançongiciel PromptLock était une recherche universitaire](https://engineering.nyu.edu/news/ai-powered-ransomware-sparked-concern-was-nyus-work), 2025.

---
