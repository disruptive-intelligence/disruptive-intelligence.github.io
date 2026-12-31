---
title: Partie 4 — Taxonomie des surfaces d'attaque
source: Cyber/11 Concepts/Cartes & familles/Taxonomie de la cybersécurité.md
note: Taxonomie de la cybersécurité
up:
- - Taxonomie de la cybersécurité
  - index.md
---

> Une **surface d'attaque** est l'ensemble des points exploitables d'un actif. Cette partie cartographie les grandes surfaces du SI moderne. Pour chacune : *ce qu'elle contient*, *pourquoi elle est exposée*, *les attaques typiques*, *les erreurs fréquentes*, *les défenses*. C'est la carte géographique du champ de bataille.


## Chapitre 40 — Poste utilisateur

**Ce qu'elle contient.** Postes de travail (Windows, macOS, Linux), leur système, leurs applications (navigateur, bureautique, lecteurs PDF), les sessions et identifiants de l'utilisateur, ses fichiers locaux.

**Pourquoi exposée.** C'est le point de contact direct entre l'humain et le SI : l'utilisateur ouvre des mails, navigue, branche des clés USB, installe des logiciels. C'est le *point d'entrée n°1* des attaques (phishing, pièce jointe piégée, drive-by).

Observez une journée ordinaire : un courriel ouvert, une réunion en ligne, un fichier reçu d'un client, un onglet personnel. Chaque geste est une petite prise de risque, et le métier l'exige. On ne peut donc pas demander au poste d'être impénétrable. On peut en revanche décider que sa perte sera banale : réinstallé en une heure, sans donnée unique et sans clé importante dans sa mémoire.

**Attaques typiques.** Phishing et pièces jointes malveillantes, macro malware, drive-by download, infostealer, vol de jetons de session, exécution de LOLBins, escalade de privilèges locale.

⚠️ **Erreur fréquente** — Donner les droits administrateur local aux utilisateurs : une compromission devient immédiatement totale sur le poste, et facilite le vol d'identifiants.

🛡️ **Défense** — EDR, moindre privilège (pas d'admin local), durcissement, désactivation des macros, filtrage mail/web, application allowlisting, chiffrement disque, mises à jour.

🧭 **Taxonomie** — Souvent le **Tier 2** (chapitre 19) et la première étape d'un chemin d'attaque vers l'identité puis les serveurs.

🎯 **À retenir** — Le poste utilisateur est la porte d'entrée privilégiée : on le suppose tôt ou tard compromis (assume breach) et on limite ce qu'il permet d'atteindre.


## Chapitre 41 — Serveur

**Ce qu'elle contient.** Serveurs applicatifs, bases de données, serveurs de fichiers, contrôleurs de domaine, hyperviseurs — hébergeant services et données de valeur.

**Pourquoi exposée.** Concentration de valeur (données, services critiques) et souvent grande longévité (systèmes legacy, patchs retardés pour ne pas interrompre la production).

Un serveur vit longtemps et change de propriétaire. Celui qui l'a installé est parti, et plus personne n'ose y toucher. Cette peur est le premier symptôme. Avant de parler de correctifs, assurez-vous que l'on sait le reconstruire. Une équipe qui peut recréer un serveur en deux heures corrige sans angoisse ; une autre reporte, mois après mois, une mise à jour dont elle craint les effets.

**Attaques typiques.** Exploitation de service exposé/non patché, exécution de code à distance (RCE), abus de comptes de service, mouvement latéral, déploiement de ransomware, exfiltration.

⚠️ **Erreur fréquente** — Exposer directement des services d'administration (RDP, SSH, bases) sur Internet ; retarder indéfiniment les patchs critiques.

🛡️ **Défense** — Durcissement, segmentation, gestion stricte des vulnérabilités, accès d'administration via bastion, journalisation, EDR serveur, sauvegardes immuables.

🧭 **Taxonomie** — Typiquement **Tier 1** (applications/données) ou **Tier 0** (contrôleurs de domaine, IAM, PKI — joyaux).

🎯 **À retenir** — Le serveur concentre la valeur : sa compromission a un impact direct sur les actifs essentiels.


## Chapitre 42 — Réseau

**Ce qu'elle contient.** Commutateurs, routeurs, pare-feu, VLAN, protocoles (ARP, DNS, DHCP, BGP), liaisons filaires et sans fil, flux de données en transit.

**Pourquoi exposée.** Le réseau relie *tout* : il transporte identifiants, données et commandes. Un réseau « plat » (non segmenté) permet à un attaquant d'atteindre tout depuis n'importe où.

Les équipements réseau occupent une place à part. Ils voient passer tout le trafic, n'ont presque jamais d'agent de sécurité et peuvent rester allumés dix ans. Un intrus installé dans un routeur se trouve derrière le miroir. Comparez régulièrement leur configuration à une version de référence, et remplacez ceux que le fabricant ne corrige plus.

**Attaques typiques.** Sniffing, spoofing (ARP/DNS/DHCP), MITM, scan/énumération, mouvement latéral, pivoting, DoS/DDoS, attaques sur les protocoles de routage (BGP).

🛡️ **Défense** — Segmentation et microsegmentation, chiffrement en transit (TLS), inspection (NDR/IDS), durcissement des équipements, contrôle d'accès réseau (NAC), supervision des flux.

🧭 **Taxonomie** — Surface centrale traitée en détail en Partie 7. Le réseau est aussi le *terrain* du chemin d'attaque.

🎯 **À retenir** — Un réseau non segmenté transforme toute intrusion locale en compromission globale.


## Chapitre 43 — Active Directory et IAM

**Ce qu'elle contient.** L'annuaire central (Active Directory, Entra ID, LDAP), la gestion des identités et des accès (IAM) : comptes, groupes, droits, authentification (Kerberos, NTLM), politiques (GPO).

**Pourquoi exposée.** C'est le *cerveau des accès* : qui contrôle l'AD/IAM contrôle tout le SI. Surface complexe, riche en relations de confiance et en chemins d'élévation souvent invisibles.

L'annuaire ressemble à une vieille maison de famille. Chaque génération a ajouté une porte, et personne ne connaît plus le plan complet. Il ne se nettoie pas en un week-end. Commencez par compter les membres des groupes les plus puissants. Beaucoup d'entreprises en découvrent quarante là où trois suffiraient. Passer de quarante à cinq produit davantage d'effet que n'importe quel achat.

**Attaques typiques.** Kerberoasting, AS-REP roasting, pass-the-hash/ticket, DCSync, abus de délégation, abus d'ACL/GPO, AD CS abuse, password spraying, credential dumping.

🛡️ **Défense** — Tiering (Tier 0), PAM/bastion, durcissement AD, surveillance des objets et ACL, LAPS, désactivation des protocoles faibles, détection comportementale.

🧭 **Taxonomie** — **Tier 0** par excellence ; objet de toute la Partie 8. « L'identité est le nouveau périmètre. »

🎯 **À retenir** — Compromettre l'AD/IAM, c'est souvent compromettre l'entreprise entière. C'est la cible finale de la majorité des intrusions.


## Chapitre 44 — Application web

**Ce qu'elle contient.** Sites et applications accessibles par navigateur : code serveur, code client (JS), sessions, formulaires, logique métier, bases de données associées.

**Pourquoi exposée.** Souvent accessible depuis Internet, par nature ouverte au public, traitant des entrées non fiables. Surface immense et en évolution permanente.

Une application web est ouverte toute la nuit et parle à des inconnus. Le navigateur du visiteur lui obéit ; toute règle appliquée uniquement à cet endroit peut donc être supprimée par le visiteur. Gardez cette image : le code envoyé au client est une politesse, le code du serveur est la loi. Un prix, un rôle ou une limite se décident toujours du bon côté.

**Attaques typiques.** Toute la Partie 6 : injection (XSS, SQLi), contrôle d'accès cassé (IDOR/BOLA), SSRF, désérialisation, CSRF, abus de logique métier, etc.

🛡️ **Défense** — Secure by design, validation/encodage des entrées-sorties, contrôle d'accès systématique côté serveur, WAF, tests (SAST/DAST/IAST), gestion des dépendances, en-têtes de sécurité (CSP).

🧭 **Taxonomie** — Surface la plus riche en sous-types d'attaques (OWASP Top 10). Détaillée en Partie 6.

🎯 **À retenir** — L'application web traite par définition des entrées hostiles : *ne jamais faire confiance à l'entrée utilisateur* est la règle d'or.


## Chapitre 45 — API

**Ce qu'elle contient.** Interfaces programmatiques (REST, GraphQL, gRPC, SOAP) exposant fonctions et données aux applications, partenaires et clients mobiles.

**Pourquoi exposée.** Les API exposent directement la logique et les données, souvent sans interface humaine pour « masquer » les failles. Multiplication rapide (microservices), documentation parfois publique, contrôle d'accès souvent insuffisant.

Les API se comptent difficilement. L'application mobile de 2021 en utilise une que plus personne ne mentionne, mais qui répond encore. Ces versions oubliées échappent aux corrections apportées aux nouvelles. Demandez aux serveurs eux-mêmes, en lisant les journaux de la passerelle : ils connaissent les adresses réellement appelées, y compris celles qui manquent dans la documentation.

**Attaques typiques.** OWASP API Top 10 : BOLA (autorisation au niveau objet cassée), BFLA (au niveau fonction), exposition excessive de données, consommation de ressources non limitée, mauvaise gestion d'inventaire (shadow/zombie APIs).

⚠️ **Erreur fréquente** — Supposer qu'une API « non documentée publiquement » est invisible (sécurité par obscurité). Les endpoints sont découvrables.

🛡️ **Défense** — Authentification/autorisation robustes par objet *et* par fonction, validation de schéma, limitation de débit (rate limiting), inventaire d'API, passerelle API, journalisation.

🧭 **Taxonomie** — Surface en forte croissance ; traitée en Partie 10. L'autorisation par objet (BOLA) est l'équivalent API de l'IDOR web.

🎯 **À retenir** — Les API sont les nouvelles portes du SI ; leur faille la plus fréquente est l'**autorisation** (BOLA/BFLA), pas l'authentification.


## Chapitre 46 — Cloud

**Ce qu'elle contient.** Ressources IaaS/PaaS/SaaS : machines virtuelles, stockage objet (buckets), bases managées, IAM cloud, réseaux virtuels, fonctions serverless, services de secrets.

**Pourquoi exposée.** Surface gérée par configuration (et non plus par périmètre physique) : une simple erreur de configuration expose des données au monde entier. Modèle de **responsabilité partagée** souvent mal compris.

Le cloud a déplacé le chantier. Il n'y a plus de porte de salle à verrouiller, mais des milliers de réglages que n'importe quelle équipe peut modifier en une seconde. La réponse n'est pas de ralentir tout le monde par des autorisations. Définissez quelques barrières automatiques, comme l'interdiction de rendre public un espace de stockage, et laissez les équipes libres à l'intérieur.

**Attaques typiques.** Buckets publics, secrets/clés exposés, abus du service de métadonnées, élévation de privilèges via IAM mal configuré, mouvement latéral cloud, prise de contrôle de comptes.

⚠️ **Erreur fréquente** — Croire que « le cloud est sécurisé par le fournisseur ». Le fournisseur sécurise *l'infrastructure* ; *vos* configurations et données restent *votre* responsabilité.

🛡️ **Défense** — Moindre privilège IAM, chiffrement, CSPM (détection de mauvaises configurations), gestion des secrets, journalisation cloud, durcissement par défaut, revue des accès.

🧭 **Taxonomie** — Surface détaillée en Partie 10. La mauvaise *configuration* y remplace souvent la *vulnérabilité* logicielle classique.

🎯 **À retenir** — Dans le cloud, l'erreur n°1 est la **mauvaise configuration**, pas la faille logicielle. La responsabilité partagée doit être comprise.


## Chapitre 47 — Conteneurs et Kubernetes

**Ce qu'elle contient.** Images de conteneurs, registres, moteurs d'exécution (Docker/containerd), orchestrateurs (Kubernetes : pods, RBAC, secrets, API server, etcd).

**Pourquoi exposée.** Densité (beaucoup de charges sur un même hôte), images héritées de dépendances vulnérables, complexité de configuration de Kubernetes (RBAC, réseau), API server parfois exposée.

Kubernetes est un système d'exploitation pour centre de données, avec la complexité que cela suppose. Une petite équipe qui l'adopte pour deux applications ajoute plus de surface d'attaque qu'elle n'en retire. Un service géré, ou de simples conteneurs, convient souvent mieux. Si vous l'utilisez, protégez en premier l'interface de commande : celui qui la contrôle n'a plus besoin de s'évader de quoi que ce soit.

**Attaques typiques.** Image vulnérable/malveillante, registre exposé, abus de RBAC Kubernetes, évasion de conteneur (container escape) vers l'hôte, secrets mal protégés, mouvement latéral entre pods.

🛡️ **Défense** — Images minimales et scannées, registres privés, RBAC au moindre privilège, isolation (politiques réseau, security contexts), gestion des secrets, durcissement de l'orchestrateur, admission control.

🧭 **Taxonomie** — Sous-surface du cloud moderne (Partie 10). L'évasion de conteneur est l'équivalent « escalade vers l'hôte ».

🎯 **À retenir** — Un conteneur n'est pas une frontière de sécurité parfaite : une mauvaise config peut permettre l'évasion vers l'hôte.


## Chapitre 48 — CI/CD

**Ce qu'elle contient.** La chaîne d'intégration et de déploiement continus : dépôts de code, pipelines de build, runners, artefacts, secrets de déploiement, accès aux environnements de production.

**Pourquoi exposée.** La CI/CD a, par conception, des *droits puissants* (déployer en production) et manipule du code et des secrets. La compromettre permet d'injecter du code malveillant *dans tout ce qui est déployé*.

Posez cette question à une équipe de développement : qui peut, aujourd'hui, mettre un programme en production sans qu'une seconde personne le voie ? La réponse officielle est « personne ». La réponse réelle inclut le robot de construction, l'auteur du modèle de projet et le compte technique dont le jeton n'expire pas. Ces trois-là doivent être traités comme des administrateurs.

**Attaques typiques.** Pipeline poisoning (injection dans le build), vol de secrets de pipeline, dependency confusion, compromission du système de build, altération d'artefacts, abus de tokens CI.

⚠️ **Erreur fréquente** — Stocker des secrets en clair dans les fichiers de pipeline ou les variables non protégées ; donner aux pipelines des droits de production illimités.

🛡️ **Défense** — Moindre privilège des pipelines, gestion des secrets dédiée, signature des artefacts, isolation des runners, revue de code obligatoire, provenance (SLSA), SBOM.

🧭 **Taxonomie** — Maillon critique de la **supply chain logicielle** (Partie 10). Cible à fort effet de levier.

🎯 **À retenir** — Compromettre la CI/CD, c'est empoisonner la source : le code malveillant est ensuite distribué « légitimement » partout.


## Chapitre 49 — Messagerie

**Ce qu'elle contient.** Serveurs et services de mail, boîtes des utilisateurs, passerelles, protocoles (SMTP, IMAP), mécanismes d'authentification d'expéditeur (SPF/DKIM/DMARC).

**Pourquoi exposée.** Canal d'entrée privilégié des attaques (phishing, malware, BEC), ouvert au monde par nature, reposant sur la confiance de l'utilisateur.

La messagerie transporte aussi les clés des autres maisons. Presque tous les services envoient leur lien de réinitialisation à cette adresse. Celui qui lit la boîte peut donc prendre le reste. Elle mérite par conséquent la protection la plus forte, y compris à titre personnel : si vous ne devez activer une clé d'accès qu'à un seul endroit, choisissez celui-ci.

**Attaques typiques.** Phishing/spear phishing, BEC (fraude au président), malspam, usurpation d'expéditeur (spoofing), consent phishing, pièces jointes et liens piégés.

🛡️ **Défense** — Filtrage anti-spam/anti-malware, SPF/DKIM/DMARC, bac à sable des pièces jointes, réécriture/analyse des liens, sensibilisation, MFA pour contrer le vol de comptes.

🧭 **Taxonomie** — Vecteur d'entrée majeur ; relié à toute la Partie 9 (phishing, social engineering).

🎯 **À retenir** — La messagerie est le vecteur d'attaque le plus utilisé ; SPF/DKIM/DMARC + filtrage + sensibilisation forment la base.


## Chapitre 50 — Navigateur

**Ce qu'elle contient.** Le navigateur web et son écosystème : moteur de rendu, JavaScript, extensions, cookies/sessions, stockage local.

**Pourquoi exposée.** C'est l'application la plus exposée à du contenu hostile (chaque site visité est du code non fiable). Très ciblé par les exploits et le vol de session.

Une extension de navigateur peut lire tout ce que vous voyez, y compris votre banque et votre messagerie. Elle change parfois de propriétaire, et une mise à jour silencieuse suffit à modifier ses intentions. Comptez celles qui sont installées sur votre poste. Pour l'entreprise, une liste autorisée est l'une des mesures les moins chères et les moins souvent prises.

**Attaques typiques.** Drive-by download, exploitation de vulnérabilités du moteur, extensions malveillantes, vol de cookies/jetons de session, XSS côté client, malvertising.

🛡️ **Défense** — Mises à jour automatiques, contrôle des extensions, isolation/sandboxing, filtrage web/DNS, politiques (CSP côté sites), navigateur durci, isolation de la navigation à risque.

🧭 **Taxonomie** — Surface client-side ; pont entre le poste utilisateur (chapitre 40) et les attaques web (Partie 6).

🎯 **À retenir** — Le navigateur exécute en permanence du code étranger ; sa mise à jour et son isolation sont critiques.


## Chapitre 51 — Mobile

**Ce qu'elle contient.** Smartphones/tablettes (iOS, Android), applications mobiles, données locales, accès aux ressources d'entreprise (mail, MFA, VPN), capteurs.

**Pourquoi exposée.** Appareils nomades, souvent personnels (BYOD), hors du périmètre, cibles de smishing, d'applications malveillantes et de vol physique. Souvent dépositaires du second facteur MFA.

Le téléphone réunit la messagerie, la banque, les codes de connexion et la vie privée. L'entreprise veut le protéger, la personne ne veut pas être surveillée, et les deux ont raison. Un espace professionnel séparé, que l'employeur peut effacer sans toucher aux photos, offre un compromis acceptable. Expliquez clairement ce que vous voyez et ce que vous ne voyez pas ; la rumeur fera sinon beaucoup de dégâts.

**Attaques typiques.** Smishing, applications malveillantes, MFA fatigue/SIM swapping, vol/perte d'appareil, exploitation d'OS non mis à jour, interception sur Wi-Fi public.

🛡️ **Défense** — MDM/MAM (gestion de flotte), chiffrement, conteneurisation pro/perso, magasins d'applications contrôlés, mises à jour, MFA résistant au phishing, effacement à distance.

🧭 **Taxonomie** — Extension nomade du poste utilisateur ; relié à l'identité (porteur du MFA) et au social engineering (smishing).

🎯 **À retenir** — Le mobile est souvent le coffre du second facteur : sa compromission peut faire tomber le MFA.


## Chapitre 52 — IoT

**Ce qu'elle contient.** Objets connectés (caméras, capteurs, imprimantes, domotique, dispositifs médicaux), souvent à faible puissance et faible sécurité.

**Pourquoi exposée.** Sécurité native faible (mots de passe par défaut, firmware rarement mis à jour, protocoles non chiffrés), nombre massif, durée de vie longue, souvent non inventoriés (shadow IoT).

L'objet connecté a une durée de vie plus longue que l'attention de son fabricant. La caméra fonctionnera encore dans douze ans ; ses mises à jour s'arrêteront dans trois. Avant l'achat, demandez jusqu'à quand elle sera corrigée. Après l'achat, placez-la dans un réseau d'où elle ne peut joindre que son enregistreur. Une caméra qui n'a pas accès à la paie ne pourra jamais la voler.

**Attaques typiques.** Identifiants par défaut, enrôlement dans des botnets (DDoS), pivot vers le réseau interne, espionnage (caméras/micros), exploitation de firmware non patché.

🛡️ **Défense** — Segmentation dédiée (VLAN IoT isolé), changement des mots de passe par défaut, inventaire, mises à jour firmware, désactivation des services inutiles, supervision.

🧭 **Taxonomie** — Surface en explosion ; souvent un *point de pivot* faible vers des surfaces plus sensibles. Recoupe l'OT (chapitre 53).

🎯 **À retenir** — L'IoT élargit massivement la surface d'attaque avec des objets peu sécurisables : la segmentation est la parade clé.


## Chapitre 53 — OT / ICS

**Ce qu'elle contient.** Technologies opérationnelles : systèmes industriels (ICS), automates (PLC), SCADA, capteurs/actionneurs pilotant des processus physiques (usines, énergie, eau, transport).

**Pourquoi exposée.** Priorité historique à la *disponibilité et la sûreté physique* plutôt qu'à la cybersécurité ; systèmes très anciens, protocoles non chiffrés/non authentifiés, convergence IT/OT qui les expose désormais.

Les événements récents montrent que le danger n'est plus théorique. En Pologne, le 29 décembre 2025, une trentaine de parcs éoliens et solaires ont été attaqués en même temps ;[^certpl] en octobre 2026, des vitrines réfrigérées ont été déréglées à distance dans environ sept cents magasins français. Dans les deux cas, l'accès à distance était mal protégé.[^cti009] Avant tout projet savant, dressez la liste des équipements que l'on peut commander depuis l'extérieur, et demandez pourquoi.

![Trois modèles côte à côte : Purdue avec DMZ, ISA/IEC 62443 et IIC](../../../assets/taxonomie-de-la-cybersecurite-purdue-iec62443.webp)

*À gauche, le modèle Purdue et ses deux DMZ. Au centre, l’approche ISA/IEC 62443, par zones reliées par des conduits contrôlés. Figure : NIST, [SP 800-82r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-82r3.pdf), figure 16 (recadrée).*

**Attaques typiques.** Sabotage de processus physique, ransomware débordant de l'IT vers l'OT, manipulation d'automates, déni de service industriel. Impact potentiel : *physique* (sécurité des personnes, environnement).

⚠️ **Erreur fréquente** — Appliquer tels quels les outils IT (patchs intempestifs, scans agressifs) sur de l'OT fragile, au risque d'interrompre un processus critique.

🛡️ **Défense** — Séparation stricte IT/OT (modèle de zones type Purdue), diodes/relais unidirectionnels, surveillance passive, durcissement prudent, plans de continuité spécifiques.

🧭 **Taxonomie** — Surface à part : ici l'impact peut être *physique et vital*, ce qui change la hiérarchie CIA (la disponibilité/sûreté prime).

🎯 **À retenir** — En OT, une cyberattaque peut avoir des conséquences physiques. L'isolation IT/OT est la priorité absolue.


## Chapitre 54 — Wi-Fi

**Ce qu'elle contient.** Réseaux sans fil, points d'accès, protocoles de chiffrement (WPA2/WPA3), portails captifs, clients connectés.

**Pourquoi exposée.** Le signal déborde des murs physiques : un attaquant à proximité peut écouter, usurper ou brouiller sans accès filaire.

Le réseau invité révèle le niveau d'une organisation. S'il est vraiment séparé, un visiteur ne voit rien d'autre qu'Internet. S'il partage un commutateur mal réglé, il aperçoit l'imprimante, puis le reste. Faites l'essai vous-même, avec l'accord du responsable, depuis la salle d'attente. Le mot de passe affiché au mur n'est pas un problème, à condition qu'il n'ouvre que cette porte-là.

**Attaques typiques.** Evil twin (faux point d'accès), rogue AP, deauthentication, capture de poignées de main, exploitation de protocoles faibles, interception sur Wi-Fi public.

🛡️ **Défense** — WPA3/WPA2-Enterprise (802.1X), réseaux invités isolés, détection de points d'accès indésirables, VPN sur réseaux non fiables, désactivation des protocoles faibles.

🧭 **Taxonomie** — Sous-surface réseau (Partie 7) ; point d'entrée physique de proximité.

🎯 **À retenir** — Le Wi-Fi étend le réseau au-delà des murs : il faut un chiffrement fort et la détection des faux points d'accès.


## Chapitre 55 — VPN

**Ce qu'elle contient.** Passerelles d'accès distant chiffré au réseau interne, clients VPN, concentrateurs.

**Pourquoi exposée.** Exposé sur Internet *par conception* (point d'entrée distant) et donnant accès au cœur du réseau. Cible récurrente d'exploits critiques et de vol d'identifiants.

Le VPN est né pour quelques personnes en déplacement. Il transporte aujourd'hui toute l'entreprise, sans que son principe ait changé : une fois à l'intérieur, on voit beaucoup de choses. Vous pouvez améliorer la situation sans tout remplacer. Limitez chaque groupe aux applications qu'il utilise, puis regardez qui se connecte encore. Les prestataires partis depuis un an forment une catégorie étonnamment fournie.

**Attaques typiques.** Exploitation de vulnérabilités de la passerelle (RCE), credential stuffing/brute force, contournement de MFA, accès trop large une fois connecté.

⚠️ **Erreur fréquente** — VPN sans MFA, ou donnant un accès *plat* à tout le réseau interne une fois connecté (contraire au Zero Trust).

🛡️ **Défense** — Patch prioritaire des passerelles, MFA résistant au phishing, moindre privilège d'accès, journalisation, et migration progressive vers le **ZTNA** (accès par application plutôt que par réseau).

🧭 **Taxonomie** — Point d'entrée distant majeur ; le ZTNA (chapitre 280) en est le successeur Zero Trust.

🎯 **À retenir** — Le VPN est une porte exposée vers le cœur du réseau : patch + MFA + moindre privilège sont impératifs.


## Chapitre 56 — SaaS

**Ce qu'elle contient.** Applications en ligne tierces (messagerie cloud, CRM, stockage, collaboration), où *vos données* résident chez le fournisseur, gérées par configuration et identités.

**Pourquoi exposée.** Accessible de partout, dépendante de la configuration (partages, permissions) et de la sécurité des identités. Multiplication non maîtrisée (shadow SaaS) et intégrations OAuth à risque.

Chaque service s'installe avec une carte bancaire et une adresse électronique, sans que l'informatique le sache. Interdire ne fait que rendre l'usage invisible. La liste des dépenses et celle des connexions déléguées donnent une bonne vue d'ensemble. Pour chaque service important, posez une question que l'on oublie toujours : comment récupérons-nous nos données si nous partons, ou s'il ferme ?

**Attaques typiques.** Prise de contrôle de comptes (sans MFA), partages publics involontaires, consent phishing (octroi d'autorisations OAuth à une app malveillante), mauvaises configurations, intégrations tierces compromises.

🛡️ **Défense** — SSO + MFA, revue des permissions et partages, contrôle des intégrations OAuth, CASB/SSPM, journalisation des accès, gouvernance des applications autorisées.

🧭 **Taxonomie** — Surface « données hors les murs » ; recoupe l'identité (chapitre 57) et le cloud (Partie 10).

🎯 **À retenir** — En SaaS, la sécurité repose surtout sur l'**identité** et la **configuration** : SSO/MFA et revue des partages sont essentiels.


## Chapitre 57 — Identité

**Ce qu'elle contient.** L'ensemble des comptes, identifiants, jetons, droits et mécanismes d'authentification — humains et machines — à travers tout le SI (on-prem et cloud).

**Pourquoi exposée.** « L'identité est le nouveau périmètre » : dans un monde cloud/SaaS/télétravail, l'identité est ce qui donne accès, indépendamment du réseau. Voler une identité = obtenir ses accès partout.

Les personnes ne sont plus les plus nombreuses. Pour un employé, on compte souvent plusieurs dizaines d'identités techniques : scripts, robots, applications, agents d'IA. Elles ne partent jamais à la retraite, ne changent pas de mot de passe et ne signalent rien. Chacune devrait avoir un propriétaire humain. Celle dont personne ne se déclare responsable est la première à désactiver.

**Attaques typiques.** Phishing d'identifiants, credential stuffing, password spraying, vol de jetons de session, MFA fatigue, abus d'OAuth, attaques AD (Partie 8).

🛡️ **Défense** — MFA résistant au phishing, SSO, moindre privilège et revue d'accès, gestion des identités (gouvernance IGA), détection des connexions anormales, PAM pour les privilèges.

🧭 **Taxonomie** — Surface transverse et centrale, pont entre AD (chapitre 43), cloud, SaaS et Zero Trust.

🎯 **À retenir** — Protéger l'identité est devenu *la* priorité : c'est elle, plus que le réseau, qui garde les accès.


## Chapitre 58 — Données

**Ce qu'elle contient.** L'information elle-même, dans ses trois états : *au repos* (stockée), *en transit* (sur le réseau), *en cours d'utilisation* (en mémoire/traitement).

**Pourquoi exposée.** Les données sont l'objectif final de la plupart des attaques (vol, chiffrement, falsification). Elles se dispersent (copies, exports, cloud, SaaS, postes), rendant leur protection diffuse.

La donnée voyage plus que ses gardiens. Elle quitte la base bien protégée pour un tableur, le tableur pour une pièce jointe, et la pièce jointe pour un ordinateur personnel. Le chiffrement du serveur n'y peut rien. Demandez pourquoi les gens exportent : la réponse est souvent « parce que l'outil ne permet pas de filtrer ». Améliorer cet outil supprimera plus de copies qu'une interdiction.

**Attaques typiques.** Exfiltration, chiffrement (ransomware), falsification (intégrité), fuite par mauvaise configuration, vol de sauvegardes, interception en transit.

🛡️ **Défense** — Classification (chapitre 34), chiffrement au repos et en transit, DLP, contrôle d'accès et besoin d'en connaître, minimisation et rétention maîtrisée, sauvegardes protégées.

🧭 **Taxonomie** — *L'actif* ultime du fil rouge ; toutes les autres surfaces ne sont que des chemins vers la donnée.

🎯 **À retenir** — Les données sont la cible finale ; les protéger dans leurs trois états (repos, transit, usage) est l'objectif de tout le reste.


## Chapitre 59 — Humain

**Ce qu'elle contient.** Les personnes : utilisateurs, administrateurs, dirigeants, prestataires — leurs décisions, leur vigilance, leurs droits.

**Pourquoi exposée.** L'humain prend des décisions sous influence (urgence, autorité, peur, appât du gain) et détient des accès. Il est la cible de l'ingénierie sociale, qui contourne *toutes* les défenses techniques.

Dire que l'humain est le maillon faible est une facilité. Les personnes suivent la voie qui leur permet de travailler. Si la procédure sûre demande vingt minutes et la procédure dangereuse trente secondes, le résultat est connu d'avance. Avant de former, essayez vous-même la procédure. Il est fréquent que la meilleure mesure de sensibilisation soit une simplification.

**Attaques typiques.** Phishing, vishing, BEC, manipulation/ingénierie sociale, MFA fatigue, menace interne (négligence ou malveillance), corruption.

🛡️ **Défense** — Sensibilisation continue, culture du signalement sans punition, procédures de vérification (double validation des paiements), moindre privilège, séparation des tâches, surveillance des comportements à risque.

🧭 **Taxonomie** — Surface transverse ; cœur de la Partie 9 (social engineering). « On ne patche pas l'humain, on l'accompagne. »

🎯 **À retenir** — L'humain est à la fois la cible la plus exploitée et le meilleur capteur : la sensibilisation est un contrôle de sécurité à part entière.


## Chapitre 60 — Physique

**Ce qu'elle contient.** Les locaux, datacenters, postes, équipements réseau, supports (disques, sauvegardes, clés USB), badges, et l'accès physique en général.

**Pourquoi exposée.** Un accès physique contourne la plupart des protections logiques : « qui contrôle le matériel contrôle souvent les données ». Vol, branchement de périphériques, accès aux consoles.

Un gilet fluorescent et une échelle ouvrent beaucoup de portes. Les employés sont polis, et retenir la porte à un inconnu est un réflexe sympathique. Donnez-leur une phrase qui ne vexe pas : « Bonjour, je vous accompagne jusqu'à l'accueil ? » Elle rend service au visiteur légitime et embarrasse l'autre. Les salles de réunion, avec leurs prises réseau actives, méritent une attention particulière.

**Attaques typiques.** Vol d'équipements/supports, intrusion dans les locaux (tailgating), branchement de périphériques malveillants, accès aux consoles/ports, photographie d'écrans, fouille (dumpster diving).

🛡️ **Défense** — Contrôle d'accès physique (badges, sas), vidéosurveillance, chiffrement disque (protège la donnée en cas de vol), verrouillage des sessions, gestion des supports, destruction sécurisée, sensibilisation au tailgating.

🧭 **Taxonomie** — Surface fondamentale souvent négligée ; le chiffrement disque est le pont entre sécurité physique et protection de la donnée.

🎯 **À retenir** — La sécurité logique s'effondre sans sécurité physique : un accès matériel est un quasi-game over, sauf chiffrement.


## Chapitre 61 — Firmware et matériel

**Ce qu'elle contient.** Le code de bas niveau (BIOS/UEFI, firmware des cartes, microcontrôleurs), les composants matériels, les chaînes d'approvisionnement matérielles.

**Pourquoi exposée.** Couche *sous* le système d'exploitation : une compromission y est très furtive, persistante (survit à la réinstallation) et difficile à détecter. Rarement mise à jour, peu surveillée.

Ces attaques restent rares, et la plupart des organisations n'ont pas à les craindre en premier. Trois habitudes suffisent généralement : acheter auprès d'un circuit identifié, appliquer aussi les mises à jour du micrologiciel, et ne jamais accepter une clé USB ou un chargeur d'origine inconnue. Pour un poste d'administration ou un dirigeant très exposé, on y ajoute un contrôle de l'intégrité au démarrage.

**Attaques typiques.** Bootkits/implants firmware, altération de la chaîne d'approvisionnement matérielle, exploitation de vulnérabilités UEFI, attaques par canaux auxiliaires (side-channel), périphériques malveillants.

🛡️ **Défense** — Secure Boot, mesure d'intégrité (TPM, attestation), mises à jour de firmware signées, approvisionnement de confiance, surveillance de l'intégrité, désactivation des interfaces de debug.

🧭 **Taxonomie** — La surface la plus *basse* de la pile ; recoupe la supply chain (chapitre 38) côté matériel. Persistance maximale pour l'attaquant.

🎯 **À retenir** — Une compromission firmware/matériel est furtive et persistante : Secure Boot et intégrité matérielle (TPM) sont les garde-fous.

[^certpl]: CERT Polska, [rapport du 30 janvier 2026](https://cert.pl/en/posts/2026/01/incident-report-energy-sector-2025/) et [rapport complémentaire du 8 août 2026](https://cert.pl/en/posts/2026/08/incident-follow-up-report-energy-sector-2025/).
[^cti009]: C4 / CERT-FR, [attaque contre des équipements frigorifiques en France](https://cert.cyber.gouv.fr/cti/CERTFR-2026-CTI-009/), CERTFR-2026-CTI-009, 9 novembre 2026 ; [déclaration du ministère](https://www.diplomatie.gouv.fr/en/presse-et-ressources/decouvrir-et-informer/actualites/declaration-d-attribution-a-l-iran-de-cyberattaques-visant-la-france).

---
