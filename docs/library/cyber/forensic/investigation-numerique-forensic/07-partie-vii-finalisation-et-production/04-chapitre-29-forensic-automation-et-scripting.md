---
title: Chapitre 29 — Forensic automation et scripting
source: Cyber/04 Forensic/Investigation numérique (forensic).md
note: Investigation numérique (forensic)
up:
- - Investigation numérique (forensic)
  - ../index.md
- - Partie VII — Finalisation et production
  - index.md
---

## 29.1 Pourquoi l'automatisation est devenue indispensable

La réalité du forensic opérationnel : les volumes de données sont massifs (des téraoctets d'images disque, des millions d'événements dans les logs), les parcs à investiguer sont étendus (vérifier 800 postes pour la présence d'un IoC), et les délais sont serrés. L'analyste qui fait tout manuellement est submergé. L'automatisation ne remplace pas le raisonnement analytique (Ch.11) — elle libère du temps pour le raisonnement en automatisant les tâches répétitives.

## 29.2 Python pour le forensic

Python est le langage de scripting dominant en forensic. Les librairies essentielles : **python-evtx** (parsing des Event Logs Windows), **python-registry** (parsing du registre Windows), **pefile** (analyse de binaires PE), **yara-python** (matching de règles YARA), **volatility3** comme librairie Python (analyse de dumps mémoire programmable), **pandas** (manipulation de données tabulaires — essentiel pour travailler avec les CSV produits par les outils Zimmerman), et **sqlite3** (accès aux bases de données SQLite des navigateurs, de Teams, de WhatsApp, etc.).

**dissect** (Fox-IT, open source) réunit une grande partie de ces lectures sous une seule interface et s'applique directement à une image disque ou à une collecte.

Exemple concret : un script Python qui parse le Prefetch de 800 postes collectés par Velociraptor, filtre les exécutions de `rclone.exe`, `psexec.exe`, et `mimikatz.exe`, et produit un CSV des machines sur lesquelles ces outils ont été exécutés — en quelques minutes au lieu de plusieurs jours d'analyse manuelle.

## 29.3 PowerShell pour la collecte et l'analyse Windows

PowerShell est l'outil natif pour la collecte et l'analyse sur Windows. `Get-WinEvent -FilterHashtable @{LogName='Security'; Id=4624}` interroge les Event Logs. `Get-ItemProperty -Path 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Run'` lit les clés de registre. PowerShell Remoting (`Invoke-Command -ComputerName`) permet la collecte à distance sur un parc entier. Attention au compte utilisé : se connecter en administrateur du domaine sur une machine compromise peut lui livrer ses identifiants. Préférer l'agent EDR ou Velociraptor, ou un compte local à usage unique.

## 29.4 Velociraptor VQL et KAPE custom

**Velociraptor** utilise le VQL (Velociraptor Query Language) pour définir des collectes et des hunts personnalisées. Un hunt Velociraptor peut scanner 1 000 machines en quelques minutes pour la présence d'un IoC spécifique (hash de fichier, nom de processus, clé de registre). **KAPE** permet la création de targets et modules custom — l'analyste peut définir exactement quels artefacts collecter et comment les parser, adapté à son environnement.

## 29.5 L'IA dans l'enquête, et l'IA comme objet d'enquête

**Comme outil.** Un assistant est utile pour écrire un analyseur, traduire une requête, expliquer un script obfusqué ou résumer un long journal. Il est dangereux dès qu'il **conclut** : il peut inventer un horodatage ou un événement parfaitement plausible.

Quelques règles permettent d'en tirer parti sans fragiliser l'enquête. Aucune pièce ne part dans un service public : on utilise un modèle local ou une offre contractuelle, avec accord écrit. Tout fait cité dans le rapport est vérifié dans la donnée d'origine, par une personne. L'usage est noté (modèle, version, question, réponse), car un résultat qu'on ne peut pas reproduire se défend mal.

Le dernier risque est moins intuitif : **les journaux sont écrits par l'attaquant**. Un user-agent ou un nom de fichier peut contenir une consigne destinée à l'IA de l'analyste. Le texte analysé est une donnée, pas un ordre.

Aux États-Unis, un projet de règle (FRE 707) voulait soumettre les preuves produites par une machine aux mêmes exigences qu'un expert humain. Il n'a pas été adopté.[^fo-fre707] La question sera posée partout : « qui a fait cette analyse, et comment la vérifier ? »

**Comme source de traces.** Les assistants et agents installés sur les postes laissent un historique précieux :

| Trace | Ce qu'elle montre |
|---|---|
| Historique local des conversations et sessions d'agents de code | Questions posées, fichiers lus, commandes exécutées |
| Fichiers de configuration et de mémoire, liste des connecteurs | À quoi l'agent avait accès |
| Journaux du fournisseur (offre entreprise) | Compte, heure, parfois contenu |
| Processus enfants de l'agent (EDR, 4688) | Ce qui a vraiment été exécuté |

La question neuve est celle de l'**intention** : la commande a-t-elle été tapée par la personne, proposée par l'agent et acceptée, ou exécutée par l'agent après lecture d'une page piégée ? Des travaux récents commencent à décrire ces artefacts.[^fo-agents] En attendant, corréler l'historique de l'agent avec les processus et les fichiers, comme pour n'importe quel autre programme.

[^fo-fre707]: Bloomberg Law, [Proposed FRE 707 stalls](https://news.bloomberglaw.com/bloomberg-law-analysis/analysis-proposed-fre-707-stalls-but-is-that-such-a-bad-thing).
[^fo-agents]: [Forensic Implications of Localized AI](https://arxiv.org/abs/2603.23996) (Ollama, LM Studio, llama.cpp) et [SANS ISC, 8 octobre 2026](https://isc.sans.edu/diary.html?date=2026-10-08).

---
