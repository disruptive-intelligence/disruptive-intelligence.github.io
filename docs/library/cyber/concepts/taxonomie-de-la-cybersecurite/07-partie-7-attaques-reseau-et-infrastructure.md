---
title: Partie 7 — Attaques réseau et infrastructure
source: Cyber/11 Concepts/Cartes & familles/Taxonomie de la cybersécurité.md
note: Taxonomie de la cybersécurité
up:
- - Taxonomie de la cybersécurité
  - index.md
---

## Vue d'ensemble taxonomique

Les attaques réseau se rangent en grandes intentions :

- **Reconnaissance** : découvrir la cible (scan, énumération).
- **Interception** : lire ce qui n'est pas pour soi (sniffing, MITM).
- **Usurpation** : se faire passer pour un autre élément du réseau (spoofing ARP/DNS/DHCP).
- **Rejeu et dégradation** : réutiliser ou affaiblir (replay, downgrade).
- **Exploitation et déplacement** : entrer puis circuler (services exposés, SMB/RDP/VPN, pivoting, lateral movement).
- **Disponibilité** : empêcher de fonctionner (DoS, DDoS, amplification, reflection, botnets).
- **Couche 2 / sans fil / routage** : abuser de l'infrastructure elle-même (VLAN hopping, evil twin, rogue AP, deauth, BGP hijacking).

🧭 **Taxonomie** — Beaucoup de ces attaques correspondent aux tactiques MITRE ATT&CK *Reconnaissance, Discovery, Lateral Movement, Collection, Impact*.

---


## Chapitre 127 — Reconnaissance et scan

Phase de collecte d'informations sur une cible : identifier hôtes, ports, services, versions, technologies. Avant d'attaquer, l'adversaire cartographie la surface : reconnaissance *passive* (sources ouvertes, OSINT, sans toucher la cible) et *active* (scan de ports/services qui interroge directement la cible).

Tout ce qui est relié à Internet est exploré en permanence, par des chercheurs, des entreprises et des criminels. Une alerte à chaque balayage ne servirait donc à rien. En revanche, un balayage qui part de *l'intérieur* du réseau est rarement innocent. Faites aussi l'exercice sur vous-même, avec l'autorisation nécessaire : regardez votre organisation de l'extérieur, comme le ferait un inconnu.

🔧 **Exemple** — Recenser les sous-domaines et services exposés d'une organisation pour repérer une cible vulnérable, sans interaction intrusive.

**Où la ranger.** Reconnaissance (ATT&CK *Reconnaissance/Discovery*). Formes rencontrées : reconnaissance passive (OSINT, DNS public, fuites), scan de ports, détection de services/versions, balayage réseau, découverte d'hôtes.

**Conséquences possibles :** préparation d'attaque ciblée ; en soi, peu de dommage, mais signal d'intention.

**Signaux à surveiller :** pics de connexions vers de nombreux ports/hôtes, schémas de balayage, requêtes inhabituelles, signatures IDS.

🛡️ **Comment s'en protéger** — Réduction de surface (chapitre 22), minimisation de l'exposition, masquage des bannières/versions, surveillance, gestion de l'empreinte externe (ASM), pare-feu.

⚠️ **Erreur fréquente** — Exposer des services et bannières détaillées qui facilitent le ciblage.

🎯 **À retenir** — La reconnaissance précède tout : réduire ce qui est visible et exposé limite les options de l'attaquant dès le départ.


## Chapitre 128 — Énumération

Approfondissement de la reconnaissance : extraire des détails précis (comptes, partages, utilisateurs, configurations) d'un service identifié. Une fois un service repéré, l'attaquant l'interroge pour lister ses objets : utilisateurs, groupes, partages réseau, informations d'annuaire, points d'API.

« Mot de passe incorrect » et « compte inconnu » semblent deux messages polis. Leur différence offre la liste des comptes à qui prend le temps de demander. Le même renseignement peut fuir par la durée de la réponse ou par le formulaire d'inscription. Une formule unique — « si ce compte existe, un message a été envoyé » — ferme la porte sans gêner personne.

🔧 **Exemple** — Interroger un service pour distinguer les noms de comptes valides des invalides (énumération d'utilisateurs).

**Où la ranger.** Reconnaissance/Discovery. Formes rencontrées : énumération de comptes, de partages, d'annuaire (LDAP/AD), de services, d'API/endpoints.

**Conséquences possibles :** cartographie fine, préparation du brute force/spraying ciblé, découverte de chemins.

**Signaux à surveiller :** requêtes répétitives systématiques, réponses différenciées exploitées, volume anormal.

🛡️ **Comment s'en protéger** — Réponses uniformes (anti-énumération), durcissement des services, limitation de débit, restriction d'accès, surveillance.

⚠️ **Erreur fréquente** — Renvoyer des messages d'erreur qui distinguent « compte inexistant » de « mauvais mot de passe » (énumération offerte).

🎯 **À retenir** — L'énumération transforme une liste vague en cibles précises : uniformiser les réponses et limiter les requêtes la freine.


## Chapitre 129 — Sniffing

Capture passive du trafic réseau pour en lire le contenu. Sur un réseau partagé ou après un détournement de flux, l'attaquant écoute les paquets ; tout ce qui n'est pas chiffré (identifiants, données, jetons) est lisible.

Sur un réseau moderne, un poste ne reçoit normalement que ses propres messages. L'écoute suppose donc une position particulière : un commutateur mal réglé, un Wi-Fi ouvert, un équipement compromis. Le chiffrement rend la position moins intéressante, sans la rendre inutile, puisque l'on voit encore qui parle à qui, quand et combien.

🔧 **Exemple** — Sur un réseau mal segmenté, des identifiants transmis en clair par un protocole non chiffré sont capturés.

**Où la ranger.** Interception (ATT&CK *Collection — Network Sniffing*) ; lié à l'absence de chiffrement (chapitre 68). Formes rencontrées : sniffing passif (sur média partagé), sniffing après spoofing/MITM, capture sur Wi-Fi.

**Conséquences possibles :** vol d'identifiants et de données, atteinte à la confidentialité, préparation d'autres attaques.

**Signaux à surveiller :** difficile (passif) ; indices via la détection de mode promiscuité, d'équipements suspects, d'attaques de redirection associées.

🛡️ **Comment s'en protéger** — **Chiffrement de bout en bout** (TLS), segmentation, commutation (vs hubs), 802.1X, désactivation des protocoles en clair, VPN sur réseaux non fiables.

⚠️ **Erreur fréquente** — Supposer que le réseau interne est « sûr » et y laisser circuler des données en clair.

🎯 **À retenir** — Le sniffing ne lit que ce qui n'est pas chiffré : chiffrer en transit neutralise l'essentiel de la menace.


## Chapitre 130 — Spoofing (vue d'ensemble)

Usurpation d'identité d'un élément du réseau (adresse, hôte, service) pour tromper d'autres systèmes. De nombreux protocoles historiques font *confiance par défaut* sans authentifier l'origine ; l'attaquant se fait passer pour une entité légitime (passerelle, serveur DNS, etc.).

Toutes ces techniques exploitent la même politesse. Un protocole ancien pose une question à la cantonade et croit la première réponse. Personne ne demande de pièce d'identité, car ces protocoles ont été conçus pour des réseaux où tout le monde se connaissait. La protection consiste soit à vérifier la réponse, soit à rendre son contenu inutilisable grâce au chiffrement.

🔧 **Exemple** — Se présenter comme la passerelle du réseau pour que les autres machines envoient leur trafic à l'attaquant.

**Où la ranger.** Usurpation. Englobe ARP (131), DNS (132), DHCP (134) spoofing, et le spoofing d'adresses en général. Formes rencontrées : spoofing d'adresse IP/MAC, ARP, DNS, DHCP, d'e-mail (Partie 9), d'identité de service.

**Conséquences possibles :** MITM, interception, redirection, déni de service, base de nombreuses autres attaques réseau.

**Signaux à surveiller :** incohérences d'association (adresse/identité), changements anormaux de tables, surveillance réseau.

🛡️ **Comment s'en protéger** — Authentification des protocoles, fonctions de sécurité des commutateurs (inspection ARP dynamique, snooping DHCP), segmentation, chiffrement, supervision.

⚠️ **Erreur fréquente** — S'appuyer sur des protocoles non authentifiés sans activer les protections des équipements.

🎯 **À retenir** — Le spoofing exploite la confiance non vérifiée des protocoles : authentifier et activer les protections de commutateur sont les parades clés.


## Chapitre 131 — ARP spoofing

Usurpation au niveau de la résolution adresse IP↔MAC (protocole ARP) sur un réseau local. ARP n'authentifie pas les réponses ; l'attaquant annonce que sa propre adresse MAC correspond à l'IP de la passerelle (ou d'un hôte), détournant le trafic vers lui (MITM/sniffing).

La machine demande : « Qui est la passerelle ? » L'attaquant répond plus souvent et plus vite que la vraie. Le réseau continue de fonctionner, ce qui explique que l'on ne remarque rien. L'attaque s'arrête aux limites du réseau local : un attaquant situé dans un autre segment ne peut pas la mener. La segmentation réduit donc directement le nombre de victimes possibles.

🔧 **Exemple** — Les machines du réseau local sont amenées à envoyer leur trafic « vers la passerelle » à l'attaquant, qui relaie en écoutant.

**Où la ranger.** Spoofing (chapitre 130), couche 2. Formes rencontrées : détournement vers l'attaquant (MITM), déni de service (associations erronées).

**Conséquences possibles :** MITM, sniffing, vol d'identifiants, manipulation de trafic, DoS local.

**Signaux à surveiller :** associations IP/MAC changeantes ou dupliquées, surveillance ARP, alertes des outils dédiés.

🛡️ **Comment s'en protéger** — **Inspection ARP dynamique (DAI)**, snooping DHCP, entrées statiques pour les actifs critiques, segmentation, chiffrement (limite l'impact), 802.1X.

⚠️ **Erreur fréquente** — Réseau local plat sans protections de commutateur.

🎯 **À retenir** — L'ARP spoofing rend le MITM local trivial ; l'inspection ARP dynamique et la segmentation sont les défenses de référence.


## Chapitre 132 — DNS spoofing

Falsification des réponses DNS pour rediriger une victime vers une adresse contrôlée par l'attaquant. En répondant à une requête DNS avant le serveur légitime (ou en empoisonnant un cache), l'attaquant fait correspondre un nom de domaine à une mauvaise adresse.

L'annuaire donne la mauvaise adresse, et le visiteur a pourtant composé le bon nom. Avec HTTPS, le navigateur affiche normalement une alerte, puisque le faux serveur ne possède pas le bon certificat. C'est pourquoi l'habitude de « continuer malgré l'avertissement » est si coûteuse. DNSSEC protège la réponse entre serveurs ; le chiffrement du DNS protège la question entre le poste et son résolveur.

🔧 **Exemple** — Une victime saisit un nom de site légitime mais est dirigée vers un serveur malveillant à cause d'une réponse DNS falsifiée.

**Où la ranger.** Spoofing (chapitre 130). Formes rencontrées : réponse falsifiée locale (souvent après MITM), empoisonnement de cache DNS, manipulation de résolveur.

**Conséquences possibles :** redirection vers phishing/malware, MITM, interception, contournement de confiance.

**Signaux à surveiller :** réponses DNS incohérentes, résolutions anormales, surveillance DNS.

🛡️ **Comment s'en protéger** — **DNSSEC** (intégrité des réponses), DNS chiffré (DoH/DoT), résolveurs de confiance, protection contre l'ARP/MITM en amont, surveillance.

⚠️ **Erreur fréquente** — Faire confiance aveuglément à la résolution DNS sur un réseau non maîtrisé.

🎯 **À retenir** — Le DNS spoofing détourne la « carte » du réseau ; DNSSEC et DNS chiffré renforcent l'intégrité des résolutions.


## Chapitre 133 — DNS tunneling

Détournement du protocole DNS comme *canal caché* pour exfiltrer des données ou commander un implant (C2). Le DNS est souvent autorisé à sortir même quand le reste est filtré ; l'attaquant encode des données dans les requêtes/réponses DNS pour traverser discrètement le pare-feu.

Le DNS est l'ouvre-boîte universel des réseaux : même une machine privée d'Internet peut souvent poser une question sur un nom. L'attaquant cache ses données dans la question. Le débit est faible, la patience compense. Un résolveur interne unique, dont on garde les journaux, permet de voir les noms anormalement longs et les domaines interrogés des milliers de fois par une seule machine.

🔧 **Exemple** — Des données sont encodées dans des noms de sous-domaines résolus vers un serveur DNS contrôlé par l'attaquant, qui les reconstitue.

**Où la ranger.** Exfiltration / commande et contrôle (ATT&CK *Exfiltration/C2*). Formes rencontrées : exfiltration de données via DNS, canal C2 via DNS, selon l'encodage et la fréquence.

**Conséquences possibles :** exfiltration furtive, contrôle d'implants, contournement du filtrage.

**Signaux à surveiller :** volumes/longueurs de requêtes DNS anormaux, domaines à forte entropie, fréquence inhabituelle, analyse DNS.

🛡️ **Comment s'en protéger** — Filtrage et inspection DNS, résolveurs internes contrôlés, détection d'anomalies, limitation des résolutions sortantes, filtrage de réputation.

⚠️ **Erreur fréquente** — Laisser le DNS sortir sans inspection ni journalisation, le considérant « inoffensif ».

🎯 **À retenir** — Le DNS peut servir de tunnel furtif : inspecter et journaliser le DNS sortant est essentiel.


## Chapitre 134 — DHCP spoofing

Usurpation d'un serveur DHCP pour distribuer aux clients une configuration réseau malveillante. Un faux serveur DHCP (rogue) répond aux demandes des clients en fournissant une passerelle/DNS contrôlés par l'attaquant, le plaçant en position de MITM.

Un appareil qui arrive demande : « Quelle adresse dois-je utiliser, et par où sort-on ? » Le premier qui répond décide. Avant de penser à un attaquant, cherchez un petit routeur personnel branché dans un bureau : c'est la cause la plus fréquente. La fonction « DHCP snooping » des commutateurs n'accepte ces réponses que depuis les ports prévus et règle les deux cas.

🔧 **Exemple** — Un client obtient une configuration réseau d'un serveur DHCP pirate, désignant l'attaquant comme passerelle.

**Où la ranger.** Spoofing (chapitre 130), couche 2/3. Formes rencontrées : rogue DHCP, épuisement d'adresses (DHCP starvation) précédant l'installation du rogue.

**Conséquences possibles :** MITM, redirection DNS, interception, déni de service.

**Signaux à surveiller :** présence de serveurs DHCP non autorisés, baux incohérents, surveillance.

🛡️ **Comment s'en protéger** — **DHCP snooping** (n'autoriser le DHCP que sur des ports de confiance), segmentation, surveillance, 802.1X.

⚠️ **Erreur fréquente** — Ne pas activer le DHCP snooping, laissant n'importe quel hôte jouer au serveur DHCP.

🎯 **À retenir** — Le DHCP snooping empêche les serveurs DHCP pirates et coupe ce vecteur de MITM.


## Chapitre 135 — Man-in-the-Middle (MITM)

Position d'attaque où l'adversaire s'intercale entre deux parties pour lire et/ou altérer leurs échanges. Après un détournement de flux (ARP/DNS/DHCP spoofing, rogue AP), l'attaquant relaie les communications en les écoutant, voire en les modifiant, idéalement sans que les parties s'en aperçoivent.

Le facteur ouvre l'enveloppe, lit la lettre, la referme et la livre. Les deux correspondants sont satisfaits. Le certificat joue le rôle du sceau : il ne rend pas l'interception impossible, il la rend visible. L'hameçonnage moderne pratique la même chose au niveau du site : un relais placé entre la victime et la vraie page capture la session, malgré le code à usage unique.

🔧 **Exemple** — L'attaquant relaie le trafic entre une victime et un service, capturant ce qui transite et pouvant l'altérer.

**Où la ranger.** Interception/usurpation (ATT&CK *Collection — Adversary-in-the-Middle*). Formes rencontrées : MITM passif (écoute) vs actif (modification), sur LAN, sur Wi-Fi, via proxy malveillant, downgrade TLS.

**Conséquences possibles :** vol d'identifiants/données, manipulation de contenu, contournement d'intégrité, injection.

**Signaux à surveiller :** anomalies de certificats, alertes de spoofing en amont, latences/erreurs TLS, surveillance.

🛡️ **Comment s'en protéger** — **Chiffrement fort et authentifié** (TLS validé, HSTS), épinglage le cas échéant, protections couche 2 (DAI, DHCP snooping), VPN sur réseaux non fiables, vigilance aux avertissements de certificat.

⚠️ **Erreur fréquente** — Ignorer/accepter les avertissements de certificat (qui signalent souvent un MITM).

🎯 **À retenir** — Le MITM est l'aboutissement de l'interception : le chiffrement *authentifié* (et le respect des alertes de certificat) le rend inefficace.


## Chapitre 136 — Replay attack

Réémission de données légitimes capturées (jetons, requêtes authentifiées) pour reproduire une action sans connaître les secrets. Si un message d'authentification/transaction n'est pas lié à un usage unique (nonce, horodatage, séquence), l'attaquant qui l'a capturé peut le « rejouer » pour se faire passer pour l'émetteur.

Le message est authentique, il a simplement déjà servi. Une signature seule ne protège donc pas. Il faut y ajouter quelque chose d'unique, comme un numéro qui ne sert qu'une fois, ou une date très courte. On retrouve le problème dans les vieilles télécommandes de garage, qui envoyaient toujours le même code.

🔧 **Exemple** — Un message d'autorisation capturé est renvoyé tel quel plus tard pour répéter l'action autorisée.

**Où la ranger.** Rejeu (CWE-294). Formes rencontrées : rejeu de jetons/sessions, de requêtes de paiement, de messages d'authentification.

**Conséquences possibles :** usurpation, transactions répétées, contournement d'authentification.

**Signaux à surveiller :** messages identiques répétés, horodatages incohérents, séquences anormales.

🛡️ **Comment s'en protéger** — **Nonces**, horodatages avec fenêtre courte, numéros de séquence, jetons à usage unique, canaux chiffrés authentifiés, idempotence.

⚠️ **Erreur fréquente** — Authentifier sans garantir la *fraîcheur* du message (pas de nonce/horodatage).

🎯 **À retenir** — Sans élément de fraîcheur (nonce/horodatage), un message valide peut être rejoué : lier chaque message à un usage unique.


## Chapitre 137 — Downgrade attack

Forcer deux parties à utiliser une version/un algorithme *plus faible* d'un protocole, exploitable ensuite. Pendant la négociation, l'attaquant supprime/altère les options fortes pour imposer un mode vulnérable (chiffrement obsolète, protocole ancien), qu'il peut alors attaquer.

« Je ne parle que l'ancienne langue », prétend l'attaquant au nom de l'un des deux interlocuteurs. L'autre, conciliant, s'y met. La compatibilité devient une faiblesse. TLS 1.3 vérifie que la négociation n'a pas été modifiée. Pour le reste, la seule protection sûre est de ne plus accepter l'ancienne version du tout, après avoir recensé les machines qui s'en servent encore.

🔧 **Exemple** — Une négociation est manipulée pour retomber sur une version ancienne et faible d'un protocole, ouvrant la voie à l'interception.

**Où la ranger.** Dégradation / cryptographie faible (chapitre 68). Formes rencontrées : downgrade de version TLS/protocole, de suite cryptographique, désactivation forcée du chiffrement (strip).

**Conséquences possibles :** interception, MITM, cassage cryptographique, contournement de protections.

**Signaux à surveiller :** usage de versions/suites obsolètes, négociations anormales, surveillance TLS.

🛡️ **Comment s'en protéger** — **Désactiver les versions/algorithmes faibles**, exiger des minimums (TLS récent), HSTS, options anti-downgrade des protocoles, surveillance de la configuration.

⚠️ **Erreur fréquente** — Garder, « pour compatibilité », des protocoles/suites obsolètes activés.

🎯 **À retenir** — On ne peut pas être rétrogradé vers ce qui est désactivé : supprimer les versions et algorithmes faibles ferme la porte au downgrade.


## Chapitre 138 — Exploitation de service exposé

Exploitation d'une vulnérabilité dans un service réseau accessible (souvent depuis Internet) pour obtenir un accès. Un service exposé et vulnérable (non patché, mal configuré) est attaqué pour exécuter du code ou s'authentifier indûment, fournissant un point d'entrée.

Entre l'annonce d'une faille et les premières attaques, il s'écoulait autrefois des semaines. Dans les enquêtes de Mandiant, l'exploitation commence désormais, en moyenne, avant même la publication du correctif.[^mt26] La correction rapide reste nécessaire, mais elle ne suffit plus. Le meilleur service exposé est celui que l'on a retiré d'Internet ; le deuxième est celui dont on surveille les journaux depuis une autre machine.

🔧 **Exemple** — Une passerelle exposée et non patchée est exploitée pour obtenir un premier accès au réseau interne.

**Où la ranger.** Exploitation (ATT&CK *Initial Access / Exploitation of Remote Services*). Formes rencontrées : exploitation de RCE, de contournement d'authentification, de mauvaise configuration ; sur services web, VPN, bases, partages.

**Conséquences possibles :** accès initial, exécution de code, point de départ du mouvement latéral et de la compromission.

**Signaux à surveiller :** tentatives d'exploitation (signatures IDS/IPS), comportements anormaux du service, alertes EDR, journaux.

🛡️ **Comment s'en protéger** — **Gestion des vulnérabilités** (patch prioritaire des services exposés), réduction de surface, segmentation, durcissement, accès via bastion/VPN+MFA, supervision.

⚠️ **Erreur fréquente** — Exposer sur Internet des services d'administration ou non patchés (cf. KEV — chapitre 32).

🎯 **À retenir** — Un service exposé non patché est la porte d'entrée n°1 des intrusions : patcher en priorité ce qui est exposé.


## Chapitre 139 — SMB abuse

Abus du protocole de partage de fichiers Windows (SMB) pour accès, propagation ou exécution. SMB sert au partage de fichiers et à diverses opérations administratives ; mal configuré, exposé ou vulnérable, il permet l'accès aux partages, la capture/le relais d'authentification, ou l'exécution à distance.

Le partage de fichiers relie presque toutes les machines Windows, ce qui en fait une route idéale. En 2017, WannaCry et NotPetya l'ont empruntée pour se répandre en quelques heures. Posez une question simple : les postes de travail ont-ils besoin de se parler entre eux ? Presque jamais. Bloquer ce trafic sur le pare-feu de chaque poste coûte peu et retire à l'attaquant son chemin préféré.

🔧 **Exemple** — Un partage accessible et des authentifications relayées permettent de se déplacer vers d'autres machines.

**Où la ranger.** Exploitation / lateral movement (environnement Windows). Formes rencontrées : accès à des partages mal protégés, relais d'authentification (NTLM relay), exécution distante via SMB, propagation de malware/ransomware.

**Conséquences possibles :** accès aux données, mouvement latéral, propagation de ransomware, exécution de code.

**Signaux à surveiller :** connexions SMB anormales, relais NTLM, accès massifs aux partages, alertes EDR.

🛡️ **Comment s'en protéger** — Désactiver SMBv1, signature SMB, segmentation, ne jamais exposer SMB sur Internet, durcissement de l'authentification, moindre privilège, surveillance.

⚠️ **Erreur fréquente** — Laisser SMBv1 activé ou des partages largement accessibles ; exposer SMB hors du réseau interne.

🎯 **À retenir** — SMB est un vecteur classique de propagation interne : le durcir (signature, pas de v1) et le segmenter est crucial. Détaillé côté identité en Partie 8.


## Chapitre 140 — RDP abuse

Abus du Bureau à distance (RDP) pour accès interactif non autorisé. RDP donne un contrôle interactif d'une machine ; exposé sur Internet ou protégé par des identifiants faibles, il est ciblé par brute force, credential stuffing, ou exploitation de vulnérabilités.

Le bureau à distance ne pirate rien : il fait ce qu'il doit, au profit de la mauvaise personne. L'attaquant voit l'écran, utilise la souris et travaille comme un collègue. Les journaux montrent une connexion réussie, sans la moindre erreur. L'heure, l'origine et le compte sont donc les seuls signaux. Exposé directement sur Internet, ce service reçoit des essais de mots de passe quelques heures après son ouverture.

🔧 **Exemple** — Un serveur RDP exposé avec un mot de passe faible est compromis, offrant un accès interactif au réseau.

**Où la ranger.** Exploitation / accès distant. Formes rencontrées : brute force/spraying RDP, exploitation de vulnérabilités RDP, détournement de session, pivot via RDP.

**Conséquences possibles :** accès initial, contrôle interactif, mouvement latéral, déploiement de ransomware (vecteur très courant).

**Signaux à surveiller :** pics d'échecs/réussites RDP, connexions depuis l'extérieur ou à des heures anormales, alertes.

🛡️ **Comment s'en protéger** — **Ne pas exposer RDP sur Internet** (bastion/VPN+MFA), MFA, comptes forts, verrouillage anti-brute-force, restriction réseau, patch, surveillance.

⚠️ **Erreur fréquente** — Exposer directement RDP sur Internet : l'un des vecteurs de rançongiciel les plus exploités.

🎯 **À retenir** — RDP ne doit jamais être exposé nu sur Internet : passer par bastion/VPN + MFA et surveiller les accès.


## Chapitre 141 — VPN exploitation

Compromission des passerelles/accès VPN (chapitre 55) pour pénétrer le réseau interne. Le VPN, exposé par conception et donnant accès au cœur du réseau, est ciblé via vulnérabilités critiques de la passerelle, vol/réutilisation d'identifiants, ou contournement de MFA.

Corriger une passerelle ne chasse pas celui qui est déjà entré. Après une faille exploitée, il faut chercher des traces, fermer toutes les sessions et changer les secrets que l'appareil connaissait, y compris le compte qui interroge l'annuaire. L'oubli de cette étape explique que des entreprises « à jour » soient attaquées à nouveau quelques semaines plus tard.

🔧 **Exemple** — Une vulnérabilité critique non patchée d'une passerelle VPN permet un accès au réseau interne sans identifiants valides.

**Où la ranger.** Exploitation / accès initial. Formes rencontrées : exploitation de CVE de passerelle (RCE), credential stuffing/spraying, contournement/absence de MFA.

**Conséquences possibles :** accès initial direct au cœur du réseau, mouvement latéral, compromission étendue.

**Signaux à surveiller :** connexions VPN anormales (lieux, horaires), tentatives d'exploitation, échecs MFA, surveillance.

🛡️ **Comment s'en protéger** — Patch prioritaire des passerelles, MFA résistant au phishing, moindre privilège d'accès, segmentation post-connexion, migration vers ZTNA, journalisation.

⚠️ **Erreur fréquente** — Retarder les patchs de passerelle VPN ou ne pas y imposer le MFA.

🎯 **À retenir** — Le VPN est une cible de choix : patch immédiat + MFA + moindre privilège, et envisager le ZTNA.


## Chapitre 142 — Pivoting

Utiliser une machine compromise comme *relais* pour atteindre des segments réseau autrement inaccessibles. Une fois un hôte compromis, l'attaquant l'emploie comme tremplin pour rebondir vers d'autres réseaux qu'il « voit » mais que l'attaquant ne pouvait pas joindre directement.

Le premier poste compromis a rarement de la valeur. Il a en revanche une vue sur ce que l'extérieur ne voit pas. Regardez votre réseau depuis un bureau ordinaire : quelles machines répondent ? Tout ce que vous pouvez joindre, un intrus le peut aussi. Cette petite expérience convainc souvent mieux un responsable qu'un schéma d'architecture.

🔧 **Exemple** — Un poste compromis dans une zone bureautique sert de relais pour atteindre une zone serveur reliée à lui.

**Où la ranger.** Mouvement latéral / post-exploitation (ATT&CK *Lateral Movement*). Formes rencontrées : pivot via proxy, redirection de ports, tunneling (chapitre 143).

**Conséquences possibles :** extension de l'accès, contournement de la segmentation imparfaite, progression vers les cibles de valeur.

**Signaux à surveiller :** flux inhabituels entre segments via un hôte, relais/proxy anormaux, trafic est-ouest atypique, EDR/NDR.

🛡️ **Comment s'en protéger** — **Segmentation/microsegmentation** stricte, moindre privilège, surveillance est-ouest, restriction des flux entre zones, EDR.

⚠️ **Erreur fréquente** — Compter sur une segmentation « partielle » qu'un hôte à cheval sur deux zones annule.

🎯 **À retenir** — Le pivoting transforme un hôte compromis en pont entre zones : une segmentation rigoureuse et la surveillance est-ouest le contrent.


## Chapitre 143 — Tunneling

Encapsuler un trafic dans un autre protocole autorisé pour contourner filtrage et détection. L'attaquant fait passer son trafic « interdit » à l'intérieur d'un protocole « autorisé » (DNS, HTTP/S, ICMP), traversant les contrôles qui n'inspectent pas le contenu.

Un tunnel fait voyager une chose dans une autre, comme une lettre cachée dans un livre. L'administrateur s'en sert aussi, et légitimement. La présence d'un tunnel n'est donc pas une preuve ; un tunnel que personne ne revendique en est presque une. Une liste des outils autorisés, même courte, transforme cette ambiguïté en règle de détection.

🔧 **Exemple** — Un canal de commande est dissimulé dans du trafic web sortant chiffré, indistinct du trafic légitime.

**Où la ranger.** Évasion / exfiltration / C2 (ATT&CK *Command and Control — Protocol Tunneling*). Formes rencontrées : tunnel DNS (chapitre 133), HTTP/S, ICMP, via services cloud légitimes.

**Conséquences possibles :** contournement du filtrage, C2 furtif, exfiltration discrète.

**Signaux à surveiller :** anomalies de volume/forme dans les protocoles autorisés, destinations inhabituelles, analyse comportementale, inspection.

🛡️ **Comment s'en protéger** — Filtrage et inspection en sortie, proxys avec inspection TLS maîtrisée, allowlist de destinations, détection d'anomalies, journalisation, restriction des protocoles sortants.

⚠️ **Erreur fréquente** — N'inspecter que les ports/protocoles « à risque » et laisser HTTP/S/DNS sortir sans analyse.

🎯 **À retenir** — Le tunneling cache l'interdit dans l'autorisé : seules l'inspection et l'analyse comportementale des flux sortants le révèlent.


## Chapitre 144 — Lateral movement

Déplacement d'un attaquant d'un système à un autre *au sein* du réseau, après l'accès initial, pour progresser vers ses objectifs. Rarement l'accès initial atteint-il directement la cible. L'attaquant rebondit de machine en machine, en réutilisant des identifiants, en abusant de services d'administration (SMB/RDP/WinRM) et de relations de confiance, jusqu'aux actifs de valeur.

Suivez les identifiants, pas les machines. L'intrus avance là où ses clés ouvrent. Si le mot de passe de l'administrateur local est le même partout, une seule clé ouvre tout l'immeuble. S'il diffère sur chaque poste, il doit recommencer à zéro à chaque porte, et chaque essai produit une trace. La défense ne consiste pas à le bloquer d'un coup, mais à le ralentir assez pour le voir.

🔧 **Exemple** — Des identifiants récupérés sur un poste servent à se connecter à un serveur, puis à un contrôleur de domaine, de proche en proche.

**Où la ranger.** ATT&CK *Lateral Movement* — pivot central de toute intrusion sérieuse. Formes rencontrées : via identifiants volés (pass-the-hash/ticket — Partie 8), via SMB/RDP/WinRM, via tâches planifiées, via outils d'administration légitimes (living-off-the-land).

**Conséquences possibles :** extension de la compromission, accès aux joyaux, préalable au ransomware/exfiltration.

**Signaux à surveiller :** connexions inter-machines anormales, usage atypique de comptes/outils d'administration, trafic est-ouest, EDR/NDR, corrélation SIEM.

🛡️ **Comment s'en protéger** — **Segmentation/microsegmentation**, **tiering** (chapitre 19), moindre privilège, MFA, LAPS (mots de passe locaux uniques), durcissement de l'administration (bastion/PAM), détection comportementale.

⚠️ **Erreur fréquente** — Mots de passe d'administrateur local identiques partout : un seul vol permet de se déplacer sur tout le parc.

🎯 **À retenir** — Le mouvement latéral est le cœur des intrusions réelles : segmentation, tiering, identifiants locaux uniques (LAPS) et moindre privilège le rendent coûteux. Approfondi en Partie 8.


## Chapitre 145 — DoS (Denial of Service)

Attaque visant à rendre un service indisponible, en l'épuisant ou en exploitant une faiblesse. Submerger les ressources (calcul, mémoire, bande passante, connexions) ou déclencher un plantage par une entrée pathologique, jusqu'à l'arrêt du service pour les utilisateurs légitimes.

Le déni de service n'est pas toujours une question de puissance. Une recherche mal conçue, qui oblige la base à parcourir des millions de lignes, permet à une seule personne d'arrêter un site. Avant d'acheter une protection, mesurez les pages les plus coûteuses et limitez-les. C'est aussi pour cette raison qu'une panne ne prouve pas une attaque : une campagne publicitaire réussie produit les mêmes courbes.

🔧 **Exemple** — Une requête particulièrement coûteuse, répétée, sature les ressources et rend le service injoignable.

**Où la ranger.** Disponibilité (CIA — chapitre 5 ; ATT&CK *Impact*). CWE-400. Formes rencontrées : DoS volumétrique (saturation), applicatif (requêtes coûteuses), par exploitation (crash), par épuisement d'état.

**Conséquences possibles :** indisponibilité, perte de revenus/réputation, parfois diversion pour masquer une autre attaque.

**Signaux à surveiller :** pics de trafic/charge, requêtes coûteuses répétées, dégradation des performances, surveillance.

🛡️ **Comment s'en protéger** — Limitation de débit (chapitre 79), dimensionnement/élasticité, optimisation des opérations coûteuses, filtrage, time-outs, protections en amont.

⚠️ **Erreur fréquente** — Ignorer le DoS applicatif (peu de trafic mais requêtes très coûteuses) en se focalisant sur le volumétrique.

🎯 **À retenir** — Le DoS attaque la disponibilité ; au-delà du volume, surveiller le coût unitaire des requêtes et plafonner.


## Chapitre 146 — DDoS (Distributed Denial of Service)

DoS mené depuis de *nombreuses sources* distribuées (souvent un botnet), démultipliant la puissance. Des milliers de machines compromises (ou des techniques d'amplification) génèrent simultanément du trafic vers la cible, rendant le filtrage par source difficile et saturant la capacité.

Aucune entreprise ordinaire ne possède une connexion assez large pour absorber une grande attaque. Le trafic doit être filtré avant d'arriver, chez l'opérateur ou un prestataire spécialisé. Ce contrat se signe un jour calme. L'ENISA a compté 51,3 % d'attaques par saturation parmi les incidents recensés dans l'Union en 2025.[^etl26] Beaucoup sont brèves et revendiquées bruyamment : l'annonce de leurs auteurs fait alors plus de dégâts que l'attaque.

🔧 **Exemple** — Un grand nombre d'hôtes répartis envoient simultanément du trafic vers un service, dépassant sa capacité.

**Où la ranger.** Disponibilité (ATT&CK *Impact — Network Denial of Service*). Formes rencontrées : volumétrique distribué, par épuisement de protocole, applicatif distribué, combiné à l'amplification/reflection (chapitres 147–148).

**Conséquences possibles :** indisponibilité massive, coûts, parfois extorsion (DDoS for ransom), diversion.

**Signaux à surveiller :** pics massifs multi-sources, signatures de DDoS, alertes des protections amont.

🛡️ **Comment s'en protéger** — **Services anti-DDoS** (scrubbing, CDN), absorption à grande échelle, filtrage en amont (chez l'opérateur), surdimensionnement, plans de réponse, anycast.

⚠️ **Erreur fréquente** — Tenter d'absorber un DDoS volumétrique uniquement sur sa propre infrastructure (capacité insuffisante).

🎯 **À retenir** — Le DDoS exige une défense *en amont* (opérateur/CDN/scrubbing) : on ne le bloque pas seul à la porte de ses serveurs.


## Chapitre 147 — Reflection attack

DDoS où l'attaquant envoie des requêtes à des serveurs tiers en *usurpant l'adresse de la victime*, qui reçoit alors toutes les réponses. En falsifiant l'adresse source (spoofing), l'attaquant fait répondre des serveurs légitimes *vers la victime*, masquant l'origine réelle et concentrant le trafic sur la cible.

On écrit à mille personnes en signant du nom de la victime et en demandant une réponse. La victime reçoit mille lettres de correspondants honnêtes. Bloquer ces correspondants pénaliserait des innocents. Le vrai remède se trouve chez les opérateurs, qui peuvent refuser les paquets portant une fausse adresse d'expédition, et chez les propriétaires de serveurs trop bavards.

🔧 **Exemple** — De nombreux serveurs tiers, sollicités avec l'adresse usurpée de la victime, lui renvoient leurs réponses simultanément.

**Où la ranger.** DDoS (chapitre 146), technique de réflexion. Formes rencontrées : réflexion via divers protocoles UDP sans état ; souvent combinée à l'amplification (chapitre 148).

**Conséquences possibles :** saturation de la victime, anonymisation de l'attaquant.

**Signaux à surveiller :** afflux de réponses non sollicitées vers la victime, sources multiples « légitimes », surveillance.

🛡️ **Comment s'en protéger** — **Anti-spoofing** (filtrage des adresses source côté opérateurs — BCP38), durcissement des services réflecteurs, anti-DDoS amont, limitation.

⚠️ **Erreur fréquente** — Laisser des services exploitables comme réflecteurs accessibles publiquement.

🎯 **À retenir** — La réflexion détourne des serveurs tiers contre la victime ; l'anti-spoofing réseau et le durcissement des réflecteurs la limitent.


## Chapitre 148 — Amplification attack

Variante de réflexion où la *réponse* est bien plus grande que la requête, multipliant le volume envoyé à la victime. L'attaquant choisit des protocoles dont une petite requête déclenche une grosse réponse ; combiné au spoofing, un faible effort génère un trafic massif vers la victime (facteur d'amplification).

En 2018, des serveurs memcached mal configurés ont permis d'envoyer à GitHub plus d'un térabit par seconde. Une demande de quelques octets provoquait une réponse des milliers de fois plus lourde. L'attaquant n'avait pas besoin d'un grand réseau, seulement de serveurs laissés ouverts par d'autres. Vérifier que l'on n'en fait pas partie relève de la courtoisie autant que de la sécurité.

🔧 **Exemple** — Une petite requête usurpée déclenche une réponse volumineuse dirigée vers la victime, démultipliant le débit d'attaque.

**Où la ranger.** DDoS (chapitre 146), couplée à la réflexion. Formes rencontrées : selon les protocoles à fort facteur d'amplification.

**Conséquences possibles :** saturation très efficace avec peu de ressources côté attaquant.

**Signaux à surveiller :** trafic entrant volumineux d'un protocole donné, réponses massives non sollicitées, surveillance.

🛡️ **Comment s'en protéger** — Identiques à la réflexion (anti-spoofing, durcissement des services amplificateurs, anti-DDoS amont, désactivation/limitation des services exposés exploitables).

⚠️ **Erreur fréquente** — Exposer publiquement des services connus pour leur fort facteur d'amplification, sans restriction.

🎯 **À retenir** — L'amplification rend le DDoS « pas cher » pour l'attaquant : durcir les services amplificateurs et filtrer le spoofing en amont.


## Chapitre 149 — Botnet

Réseau de machines compromises (bots) contrôlées à distance par un attaquant pour des actions coordonnées. Des hôtes infectés (postes, serveurs, IoT) reçoivent des ordres d'un serveur de commande et contrôle (C2) et exécutent collectivement des tâches : DDoS, spam, minage, exfiltration, relais.

En 2016, Mirai a recruté des centaines de milliers de caméras et de routeurs en essayant une soixantaine de mots de passe d'usine. Leurs propriétaires n'ont rien remarqué : la caméra filmait toujours. Voilà la difficulté des botnets, dont la machine infectée n'est pas la victime. Une surveillance du trafic sortant permet de découvrir que l'on participe, à son insu, à l'attaque de quelqu'un d'autre.

🔧 **Exemple** — Des milliers d'objets connectés mal sécurisés sont enrôlés pour lancer un DDoS sur commande.

**Où la ranger.** Infrastructure offensive / C2 (ATT&CK *Command and Control*, *Impact*). Formes rencontrées : botnets DDoS, de spam, de minage, IoT, à C2 centralisé vs pair-à-pair, à C2 furtif (DNS/HTTP).

**Conséquences possibles :** DDoS massif, spam/phishing à grande échelle, minage, relais d'attaques, exfiltration.

**Signaux à surveiller :** trafic C2 (balises périodiques), connexions vers des domaines/IP malveillants, comportements coordonnés, EDR/NDR, renseignement (CTI).

🛡️ **Comment s'en protéger** — Hygiène anti-malware (EDR, patch), durcissement IoT (chapitre 52), filtrage sortant et de réputation, détection de C2, segmentation, sensibilisation.

⚠️ **Erreur fréquente** — Négliger les objets connectés peu sécurisés, principal réservoir de bots.

🎯 **À retenir** — Un botnet transforme des machines négligées en armée offensive : l'hygiène (patch, EDR, IoT durci) tarit la source, la détection de C2 repère l'enrôlement.


## Chapitre 150 — VLAN hopping

Attaque permettant à un hôte de communiquer avec un VLAN auquel il ne devrait pas avoir accès, brisant la segmentation de couche 2. En exploitant des configurations de commutateur permissives (négociation de trunk automatique, double étiquetage), un attaquant fait sortir son trafic du VLAN attribué vers un autre.

Un VLAN est une séparation logique, tracée à la craie et non en béton. Elle tient tant que le commutateur est bien réglé. Certains ports essaient encore de négocier automatiquement leur rôle, héritage d'une époque plus confiante. Fixer chaque port d'utilisateur en mode « accès » et désactiver les ports inutilisés suffit dans la grande majorité des cas.

🔧 **Exemple** — Un hôte se fait passer pour un commutateur et négocie un lien trunk, accédant à des VLAN normalement isolés.

**Où la ranger.** Couche 2 / contournement de segmentation. Formes rencontrées : via usurpation de commutateur (switch spoofing), via double tagging.

**Conséquences possibles :** contournement de la segmentation, accès à des zones sensibles, MITM inter-VLAN.

**Signaux à surveiller :** négociations de trunk inattendues, trafic inter-VLAN anormal, surveillance des commutateurs.

🛡️ **Comment s'en protéger** — **Désactiver la négociation automatique de trunk**, fixer explicitement les ports en mode accès, VLAN natif dédié, durcissement des commutateurs, restriction des ports.

⚠️ **Erreur fréquente** — Laisser les ports en négociation automatique (DTP) et un VLAN natif partagé.

🎯 **À retenir** — La segmentation VLAN n'est sûre que si les commutateurs sont durcis : désactiver la négociation de trunk et fixer les modes de port.


## Chapitre 151 — Wi-Fi Evil Twin

Faux point d'accès Wi-Fi imitant un réseau légitime pour capter les connexions des victimes. L'attaquant diffuse un point d'accès portant le même nom (SSID) qu'un réseau de confiance ; les appareils s'y connectent, plaçant l'attaquant en position de MITM.

L'appareil cherche un nom, pas un lieu. Si « Hôtel_Wifi » a été enregistré l'été dernier, le téléphone s'y connectera n'importe où. Sur un réseau d'entreprise, l'authentification mutuelle règle le problème, à condition que l'appareil vérifie réellement le certificat du réseau. Pour soi-même, supprimer les anciens réseaux enregistrés prend une minute et rend service.

🔧 **Exemple** — Dans un lieu public, un faux réseau au nom familier capte les appareils qui s'y connectent automatiquement.

**Où la ranger.** Sans fil / usurpation / MITM. Formes rencontrées : evil twin sur réseau ouvert, avec portail captif factice, couplé à la deauth (chapitre 153) pour forcer la reconnexion.

**Conséquences possibles :** MITM, vol d'identifiants, interception, injection, redirection vers phishing.

**Signaux à surveiller :** points d'accès dupliqués (même SSID, BSSID différent), détection de rogue AP (WIPS), surveillance.

🛡️ **Comment s'en protéger** — WPA2/WPA3-Enterprise (authentification mutuelle), VPN sur Wi-Fi non fiable, désactivation de la connexion automatique, sensibilisation, WIPS.

⚠️ **Erreur fréquente** — Se connecter automatiquement à des réseaux ouverts au nom familier.

🎯 **À retenir** — L'evil twin exploite la confiance dans un nom de réseau : l'authentification mutuelle (WPA-Enterprise) et le VPN le neutralisent.


## Chapitre 152 — Rogue access point

Point d'accès non autorisé branché sur le réseau (souvent par un employé bien intentionné ou un attaquant), créant une entrée incontrôlée. Un AP non géré relié au réseau interne ouvre un accès sans fil échappant aux contrôles, contournant le périmètre filaire sécurisé.

L'employé voulait seulement capter le Wi-Fi dans son bureau. Il a ouvert le réseau interne au parking. L'intention est innocente et l'effet est réel, ce qui invite à traiter la cause : si la couverture était bonne, personne n'apporterait sa borne. Exiger une authentification sur les prises murales empêche l'équipement inconnu de rejoindre le réseau.

🔧 **Exemple** — Un petit point d'accès personnel branché sur une prise réseau interne crée une porte d'entrée sans fil non sécurisée.

**Où la ranger.** Sans fil / extension non maîtrisée de surface. Formes rencontrées : rogue AP interne (employé), AP malveillant (attaquant), distinct de l'evil twin (qui imite, sans forcément être branché au réseau).

**Conséquences possibles :** accès non contrôlé au réseau interne, contournement des défenses, point d'entrée.

**Signaux à surveiller :** détection de points d'accès non autorisés (WIPS), inventaire, surveillance des ports, balayage radio.

🛡️ **Comment s'en protéger** — Contrôle d'accès réseau (802.1X/NAC), détection WIPS, politique stricte, désactivation des ports inutilisés, sensibilisation.

⚠️ **Erreur fréquente** — Ne pas surveiller l'apparition d'AP non autorisés ni verrouiller les ports réseau.

🎯 **À retenir** — Un rogue AP perce un trou sans fil dans le périmètre : NAC et détection WIPS sont les parades.


## Chapitre 153 — Deauthentication

Attaque sans fil forçant la déconnexion d'appareils d'un réseau Wi-Fi. En exploitant des trames de gestion non protégées, l'attaquant envoie des ordres de déconnexion qui éjectent les clients, provoquant un DoS ou les poussant à se reconnecter (vers un evil twin, ou pour capturer la reconnexion).

Ces messages de déconnexion n'étaient pas signés, si bien que n'importe qui pouvait les envoyer au nom de la borne. Le WPA3 impose leur protection. Une attaque de ce type sert parfois d'introduction : l'appareil déconnecté se reconnecte, et l'on observe l'échange ou on lui propose une fausse borne. Des coupures répétées au même endroit méritent donc mieux qu'un haussement d'épaules.

🔧 **Exemple** — Des trames de déconnexion répétées empêchent les clients de rester connectés, ou les forcent à se reconnecter sur un faux point d'accès.

**Où la ranger.** Sans fil / disponibilité / préparation MITM. Formes rencontrées : deauth comme DoS, deauth comme déclencheur de reconnexion (vers evil twin/capture).

**Conséquences possibles :** déni de service Wi-Fi, facilitation de l'evil twin et de la capture d'authentification.

**Signaux à surveiller :** volume anormal de trames de déconnexion, WIPS, déconnexions répétées.

🛡️ **Comment s'en protéger** — **Protection des trames de gestion** (802.11w/PMF), WPA3, WIPS, surveillance, réseaux filaires pour le critique.

⚠️ **Erreur fréquente** — Utiliser un Wi-Fi sans protection des trames de gestion (PMF).

🎯 **À retenir** — La deauth abuse de trames non protégées : activer la protection des trames de gestion (802.11w/WPA3) la contre.


## Chapitre 154 — BGP hijacking et route leak

Manipulation du routage Internet : détourner (hijack) ou divulguer par erreur (leak) des routes pour rediriger ou intercepter du trafic à grande échelle. BGP, protocole de routage entre opérateurs, repose historiquement sur la confiance ; une annonce illégitime de routes peut détourner du trafic destiné à un réseau vers un autre (interception, blackhole, MITM).

En février 2008, un opérateur pakistanais voulut bloquer YouTube dans son pays. Son annonce s'est propagée, et le site est devenu inaccessible dans une bonne partie du monde pendant environ deux heures. Il s'agissait d'une erreur. Internet repose sur la parole des opérateurs, que la signature des routes (RPKI) commence à vérifier. Une entreprise doit signer ses propres routes et choisir un opérateur qui contrôle celles des autres.

🔧 **Exemple** — Un opérateur annonce à tort être le meilleur chemin vers un réseau, attirant et détournant son trafic.

**Où la ranger.** Routage / infrastructure Internet / intégrité-disponibilité. Formes rencontrées : hijack (annonce malveillante d'un préfixe), route leak (propagation accidentelle de routes), détournement vers interception ou indisponibilité.

**Conséquences possibles :** interception/détournement de trafic à l'échelle d'Internet, indisponibilité, MITM, atteinte massive.

**Signaux à surveiller :** surveillance des annonces BGP, anomalies de chemins, services de monitoring du routage, alertes.

🛡️ **Comment s'en protéger** — **RPKI** (validation de l'origine des routes), filtrage des préfixes, bonnes pratiques opérateurs (MANRS), surveillance BGP, relations de peering maîtrisées.

⚠️ **Erreur fréquente** — Absence de validation d'origine (RPKI) et de filtrage de préfixes côté opérateur.

🎯 **À retenir** — Le BGP hijacking détourne le trafic à l'échelle d'Internet ; la validation d'origine (RPKI) et le filtrage des préfixes sont les défenses structurantes.

---

> Vous savez désormais analyser les attaques réseau par intention (reconnaissance, interception, usurpation, rejeu/dégradation, exploitation/déplacement, disponibilité, abus d'infrastructure) et leurs défenses (chiffrement authentifié, protections de commutateur, segmentation, anti-DDoS amont, durcissement sans fil et routage).

---

> Partie 8 : Identité, Active Directory et privilèges
>
> « L'identité est le nouveau périmètre. » Cette partie est centrale : la majorité des intrusions sérieuses convergent vers la compromission de l'annuaire et des comptes privilégiés. On y décrit les *fondations* (Kerberos, NTLM, LDAP, tiering), puis les grandes familles d'attaques d'identité, toujours côté défensif et conceptuel.
>
> **Posture** : on explique *pourquoi* et *comment se défendre*, sans procédure offensive opérationnelle ni commande exploitable.

[^mt26]: Mandiant, [M-Trends 2026](https://cloud.google.com/blog/topics/threat-intelligence/m-trends-2026), 23 mars 2026.
[^etl26]: ENISA, [Threat Landscape 2026](https://www.enisa.europa.eu/sites/default/files/2026-09/ENISA%20Threat%20Landscape%202026_Final.pdf), septembre 2026, 8 257 incidents de l'année 2025 ; [synthèse](https://www.helpnetsecurity.com/2026/09/24/enisa-eu-cyber-threats-report/) de Help Net Security.

---
