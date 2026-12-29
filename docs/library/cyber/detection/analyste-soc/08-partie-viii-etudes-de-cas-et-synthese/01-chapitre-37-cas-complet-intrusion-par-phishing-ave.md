---
title: 'Chapitre 37 — Cas complet : intrusion par phishing avec mouvement latéral et pré-ransomware (synthèse FALCONWATCH)'
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - Partie VIII — Études de cas et synthèse
  - index.md
---

Ce chapitre rassemble le fil rouge en un cas autonome : 48 heures d'intrusion reconstituées de bout en bout. À chaque étape figure aussi **la question que l'on aurait dû se poser**, parce qu'une attaque réussie est presque toujours une suite de petites occasions manquées.

**Samedi 08 h 12 — Accès initial.** Marc Dubois, ingénieur de production, ouvre un document Word reçu d'un sous-traitant de maintenance. Le message vient réellement de ce sous-traitant, dont la messagerie est détournée : ses identifiants ont été volés par un infostealer trois semaines plus tôt, puis revendus. La macro du document lance `certutil`, qui télécharge `lib.dll` depuis `update-norexia[.]xyz`, puis `rundll32` l'exécute. L'outil d'accès à distance s'installe et commence à appeler `185.xx.xx.xx` toutes les 45 secondes.

Deux protections auraient dû l'arrêter. Les macros venues d'Internet sont bloquées par défaut depuis 2022, mais le dossier d'échange du sous-traitant avait été déclaré **emplacement approuvé**, pour simplifier le travail. Et l'EDR a bien vu quelque chose ; seulement, sur ce poste, il était en mode **détection seule**. Il a levé une alerte de sévérité moyenne, dans une file que personne ne suivait le week-end. *La question : qui lit les alertes moyennes le samedi ?*

**Samedi 22 h 30 — Reconnaissance et mouvement latéral.** L'attaquant revient le soir. Il exécute des commandes de reconnaissance (`whoami /all`, `net group "Domain Admins"`, `nltest /domain_trusts`), puis utilise PsExec pour se déplacer vers WKS-IT-045, le poste d'un administrateur, cible de valeur pour les identifiants qu'il contient. *La question : pourquoi un poste de production peut-il se connecter à un poste d'administration ?*

**Dimanche 06 h 15 — Kerberoasting et vol de données.** Depuis WKS-PROD-112, il demande les tickets de huit comptes de service en deux minutes. Vers 06 h 40, il lance `rclone` sur WKS-IT-045 et envoie 12 Go de données de recherche, des formulations chimiques, vers un espace S3 externe. *La question : pourquoi `svc-scada` a-t-il un mot de passe que l'on puisse casser ?*

**Lundi 04 h à 07 h — Préparation du rançongiciel.** Les clichés instantanés sont supprimés sur trois machines (`vssadmin delete shadows /all`). Un programme de chiffrement est déposé dans `C:\Windows\Temp\` sur ces mêmes machines, mais pas encore exécuté. L'attaquant prépare un déploiement massif. *La question : une suppression de clichés à 4 h du matin ne devrait-elle pas réveiller quelqu'un ?*

**Lundi 07 h 42 — Détection.** Marc arrive au travail et rouvre le document. La même chaîne se répète, et l'EDR la relie cette fois à la connexion vers le serveur de commande : l'alerte est critique. Karim la prend.

La suite se joue en une heure et demie :

| Heure (UTC) | Action de l'équipe |
|---|---|
| 07:42 | Karim lit l'arbre des processus, confirme le vrai positif |
| 07:55 | WKS-PROD-112 isolé |
| 08:05 | Recherche d'étendue : l'adresse mène à WKS-IT-045, isolé à son tour |
| 08:20 | Kerberoasting trouvé sur le contrôleur de domaine |
| 08:30 | Escalade au responsable de la réponse et au RSSI du client |
| 08:45 | Clichés supprimés et programme de chiffrement trouvés sur trois machines, isolées |
| 09:15 | C2 bloqué, comptes traités, `svc-scada` renouvelé avec l'équipe industrielle |

Trois moments de cette matinée méritent que l'on s'y arrête. À 08 h 05, Karim cherche l'étendue par l'**adresse**, et pas seulement par l'empreinte du fichier : c'est ce qui révèle la deuxième machine. À 08 h 30, il escalade alors qu'il n'a pas encore tout compris ; il ignore même l'existence du programme de chiffrement, trouvé un quart d'heure plus tard. Et à 09 h 15, le mot de passe de `svc-scada` est renouvelé **avec** l'équipe industrielle, parce qu'un changement fait dans son dos aurait pu arrêter la production.

**Pourquoi ne pas simplement supprimer le programme de chiffrement ?** Parce que c'est une preuve, et parce que l'effacer ne dit rien de ce que l'attaquant a laissé d'autre. Les machines sont isolées, copiées, puis réinstallées.

**Après l'incident.** Le retour d'expérience débouche sur des changements précis :

- trois règles ajoutées : téléchargement par `certutil`, rafale de tickets Kerberos, suppression de clichés ;
- emplacement approuvé supprimé, agent EDR passé en mode blocage ;
- comptes de service passés en comptes gérés (gMSA) quand c'est possible ;
- flux interdits entre postes de production et postes d'administration.

Sysmon est également déployé sur les postes industriels, où il manquait, le playbook rançongiciel est mis à jour, et les indicateurs sont transmis à Sofia, qui enrichit le profil de l'attaquant.

**Bilan.** Détection 47 h 30 après l'entrée, confinement en 1 h 33. Le chiffrement est évité, le vol de données ne l'est pas : la suite juridique appartient à la réponse à incident.

---
