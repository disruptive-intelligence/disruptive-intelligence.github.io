---
title: Annexe A — Glossaire
source: Cyber/07 Vulnérabilités & MCS/Maintenir dans la durée/Guide des mises à jour Windows et WSUS.md
note: Guide des mises à jour Windows et WSUS
up:
- - Guide des mises à jour Windows et WSUS
  - ../index.md
- - Annexes
  - index.md
---

| Terme | Définition courte |
|---|---|
| 24H2 / 25H2 / 26H2 | Version annuelle de Windows 11 : année + semestre (*Half*) |
| 26H1 | Version de Windows 11 sur un socle distinct, réservée à certains PC neufs ; pas de passage direct vers 26H2 |
| AD DS / domaine | Annuaire Microsoft qui centralise comptes, machines et stratégies |
| Amont / aval | WSUS central synchronisé sur Microsoft / WSUS de site synchronisé sur le central |
| Anneau (*ring*) | Groupe de déploiement progressif ; dans WSUS, un groupe d'ordinateurs |
| Approbation | Décision WSUS « ce groupe doit installer cette mise à jour » |
| ARM64 / x64 | Architectures de processeur ; les paquets .msu ne sont pas interchangeables |
| AUM | *Azure Update Manager* : évaluation et fenêtres de mise à jour des serveurs, y compris locaux par Azure Arc |
| AUOptions | Valeur de stratégie : 2 notifier, 3 télécharger et notifier, 4 installer selon un planning, 7 télécharger et notifier installation + redémarrage |
| Azure Arc | Agent qui fait apparaître un serveur local dans Azure |
| BitLocker | Chiffrement du disque ; demande sa clé de récupération si le démarrage change |
| B release | Mise à jour de sécurité du Patch Tuesday |
| Baseline (hotpatch) | Mois avec cumulative classique et redémarrage, sur lequel s'appuient les hotpatchs suivants |
| BITS | Service de téléchargement en arrière-plan |
| Build | Numéro de compilation d'une version (26200 = 25H2) |
| BYOVD | *Bring Your Own Vulnerable Driver* : charger un pilote signé vulnérable pour désactiver des protections |
| CAB | *Change Advisory Board* : comité de validation des changements |
| catroot2 | Base des catalogues de signatures de Windows |
| CAU | *Cluster-Aware Updating* : mise à jour d'un cluster nœud par nœud |
| CBS | *Component-Based Servicing* : moteur d'installation des composants Windows |
| CERT-FR | Centre gouvernemental français de veille, d'alerte et de réponse aux attaques (ANSSI) |
| Checkpoint | Cumulative de référence (24H2+) que les suivantes complètent |
| Ciblage côté client / serveur | La machine annonce son groupe (stratégie) / l'administrateur la place dans la console |
| Classification | Type de mise à jour dans WSUS (Security Updates, Updates…) |
| Co-gestion | Gestion d'un même parc par ConfigMgr et Intune |
| Connected Cache | Cache local Microsoft pour les téléchargements venus du cloud |
| Couverture | Part des machines de l'annuaire réellement vues par l'outil de mise à jour |
| CVE | Identifiant universel d'une vulnérabilité |
| CVSS | Note de gravité technique d'une vulnérabilité (0 à 10) |
| D release | Ancienne appellation de la préversion non sécurité de la 4e semaine |
| Deadline (échéance) | Date d'installation forcée |
| Declined (refusée) | Masquée de WSUS, plus évaluée ; ne désinstalle rien |
| Delivery Optimization | Partage pair à pair des téléchargements (sources cloud) |
| Dérogation | Exception écrite, datée, validée, avec mesures compensatoires |
| DISM | Outil de gestion des paquets et images Windows |
| Dynamic Update | Paquets utilisés pendant une mise à niveau / installation |
| eKB / enablement package | Petit paquet qui active une version annuelle (24H2 → 25H2 → 26H2) |
| Entra ID | Annuaire cloud de Microsoft |
| EPSS | Score statistique de probabilité d'exploitation d'une CVE |
| Épinglage (*pinning*) | Le client n'accepte que le certificat précis du WSUS |
| ESC17 | Faux certificat WSUS obtenu de la PKI interne (Ch.19) |
| ESU | Correctifs de sécurité payants après la fin de support |
| Exploit Wednesday | Le lendemain du Patch Tuesday, quand les correctifs sont analysés pour produire des exploits |
| Express | Fichiers différentiels d'une cumulative (lourds côté WSUS) |
| Feature update | Mise à jour de fonctionnalités : change la version |
| Fenêtre d'exposition | Durée entre publication d'un correctif et son activation sur la machine |
| FQDN | Nom complet d'une machine sur le réseau (`wsus.orian.local`) |
| GPO / OU | Stratégie de groupe / dossier de l'annuaire auquel on la lie |
| Grâce (période de) | Délai minimal laissé à l'utilisateur avant un redémarrage forcé |
| Heures d'activité | Plage pendant laquelle Windows ne redémarre pas de lui-même |
| Hotpatch | Correctif sans redémarrage (Windows 11 Entreprise via Autopatch/Intune, Server 2025 avec Arc) ; UBR propre |
| Intune | Gestion des appareils depuis le cloud |
| KB | Numéro d'article Microsoft, et par extension la mise à jour |
| KEV | Catalogue CISA des failles exploitées |
| KIR | *Known Issue Rollback* : désactivation à distance d'un changement non sécurité défectueux |
| LCU | *Latest Cumulative Update* : la cumulative mensuelle |
| LTSC | Canal à support long, sans nouvelles fonctions |
| MCO / MCS | Maintien en condition opérationnelle / de sécurité |
| Modern / Fixed Lifecycle | Politiques de cycle de vie : par version (Windows 11) / à date fixe (serveurs, LTSC) |
| MSRC | *Microsoft Security Response Center* : gravités, Security Update Guide |
| MSRT | Outil mensuel de suppression de logiciels malveillants (KB890830) |
| .msu | Paquet autonome du catalogue |
| n-day / 0-day | Faille corrigée mais encore exploitable / faille exploitée avant correctif |
| OOB | *Out-of-band* : correctif hors calendrier |
| Patch diffing | Comparaison avant/après d'un correctif pour en déduire la faille |
| Patch Tuesday | 2e mardi du mois, ~19 h à Paris |
| pending.xml | Liste des opérations CBS à appliquer au redémarrage |
| Point de restauration dans le temps | *Point-in-time restore* : retour récent de Windows 11 à un état antérieur complet de la machine |
| Port | Numéro qui désigne un service sur une machine (8530, 8531) |
| Préversion non sécurité | *Optional non-security preview* : cumulative facultative de la 4e semaine |
| QMR | *Quick Machine Recovery* : réparation à distance d'une machine qui ne démarre plus |
| Quality update | Mise à jour de qualité : correctifs mensuels |
| RACI | Tableau des rôles : réalise, répond, est consulté, est informé |
| Remplacée (*superseded*) | Rendue inutile par une plus récente |
| Réplica | WSUS aval qui reprend groupes et approbations de l'amont |
| Report (*deferral*) | Délai entre la publication et la proposition d'une mise à jour par Windows Update |
| Révision | Nouvelle version des métadonnées d'une mise à jour WSUS |
| Safeguard hold | Blocage automatique d'une mise à niveau sur les machines à incompatibilité connue (sources cloud) |
| Secure Boot | Vérification de la signature des composants de démarrage par le firmware |
| SetupDiag | Outil Microsoft qui explique l'échec d'une mise à niveau |
| Socle (*platform release*) | Base de code commune à plusieurs versions (26100 pour 24H2/25H2/26H2) |
| SSU | *Servicing Stack Update* : mise à jour du moteur d'installation |
| SUSDB | Base de données de WSUS |
| SusClientId | Identifiant unique d'un client WSUS |
| SYSTEM | Compte interne sous lequel Windows installe les mises à jour |
| TargetGroup | Valeur de stratégie : nom du groupe WSUS de la machine |
| TrustedInstaller | Service qui installe les paquets (*Windows Modules Installer*) |
| UBR | *Update Build Revision* : le numéro après le build, niveau de cumulative |
| UpdateID | GUID d'une mise à jour dans WSUS |
| UsoSvc | *Update Orchestrator* : planification et redémarrages |
| UUP | Plateforme de livraison unifiée de Windows Update |
| VBS | *Virtualization-Based Security* : isolation matérielle, condition du hotpatch |
| Vecteur CVSS | Lettres qui décrivent l'attaque (`AV:N/PR:N/UI:N` : réseau, sans compte, sans clic) |
| WaaSMedicSvc | Service qui répare les composants Windows Update |
| WebView2 | Composant Edge embarqué par de nombreuses applications |
| WID | *Windows Internal Database* : base locale gratuite de WSUS |
| winget | Gestionnaire de paquets de Windows |
| WinRE | Environnement de récupération de Windows |
| WinSxS | Magasin de composants de Windows |
| WSUS | *Windows Server Update Services* |
| WsusPool | Pool IIS de WSUS (son arrêt = erreur 503 / 0x80244022) |
| WUA | *Windows Update Agent* : l'agent client (`wuauserv`) |
| WUfB | *Windows Update for Business*, aujourd'hui « stratégies client Windows Update » : anneaux et reports depuis le cloud |

---
