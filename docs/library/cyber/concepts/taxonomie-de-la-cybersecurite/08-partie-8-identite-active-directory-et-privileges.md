---
title: Partie 8 — Identité, Active Directory et privilèges
source: Cyber/11 Concepts/Cartes & familles/Taxonomie de la cybersécurité.md
note: Taxonomie de la cybersécurité
up:
- - Taxonomie de la cybersécurité
  - index.md
---

## Vue d'ensemble taxonomique

Les attaques d'identité suivent une logique de progression :

- **Obtenir des identifiants** : deviner (spraying, brute force, stuffing), arracher (kerberoasting, AS-REP roasting), voler en mémoire (credential dumping).
- **Réutiliser sans casser** : pass-the-hash/ticket, overpass-the-hash — l'authentification par « preuve » sans connaître le mot de passe.
- **Forger des accès** : golden/silver ticket, shadow credentials, AD CS abuse — fabriquer ses propres preuves d'identité.
- **Abuser des relations de confiance** : délégation, RBCD, ACL/GPO abuse — exploiter la configuration de l'annuaire.
- **Atteindre le cœur** : DCSync/DCShadow — se faire passer pour un contrôleur de domaine.
- **Se déplacer** : lateral movement Windows vers le contrôle total.

🧭 **Taxonomie** — Ces techniques correspondent aux tactiques ATT&CK *Credential Access, Lateral Movement, Privilege Escalation, Persistence*. La défense de fond : tiering, PAM/bastion, durcissement, surveillance comportementale.

---


## Chapitre 155 — L'identité comme nouveau périmètre

**Définition.** Constat structurant : dans un SI moderne (cloud, SaaS, télétravail), ce n'est plus le réseau qui délimite la confiance, mais l'*identité*. Voler une identité, c'est obtenir ses accès où qu'ils soient.

**Principe.** Le « château fort » périmétrique s'efface : les ressources sont dispersées, accessibles de partout. L'authentification et l'autorisation deviennent le vrai point de contrôle. D'où la centralité de l'IAM, du MFA, du Zero Trust et de la protection de l'annuaire.

🔧 **Exemple concret** — Un identifiant volé par phishing donne accès à la messagerie cloud, au SaaS et au VPN — sans jamais « entrer » physiquement dans un réseau.

Demandez-vous où se trouvent vos fichiers de travail. Probablement chez un éditeur, dans un pays que vous ne connaissez pas précisément, et vous y accédez depuis le train. Aucun mur ne passe entre ces trois endroits. Il n'y a plus qu'une question, posée des centaines de fois par jour : est-ce bien vous ? Le jour où un autre sait y répondre à votre place, tous les pare-feu de l'entreprise le laissent passer poliment. C'est aussi pourquoi le service qui réinitialise les accès est devenu un point aussi sensible que l'ancienne salle des serveurs.

🧭 **Taxonomie** — Cadre directeur de toute la partie ; relie AD on-prem, identité cloud (Partie 10) et Zero Trust (chapitre 17).

🎯 **À retenir** — Protéger l'identité est devenu *la* priorité défensive : c'est elle, plus que le réseau, qui détient les clés.


## Chapitre 156 — Annuaire, domaine, forêt, OU, GPO

**Définition.** Les briques structurelles d'Active Directory.

- **Annuaire** : base centralisée des objets (utilisateurs, machines, groupes).
- **Domaine** : unité d'administration et de sécurité regroupant ces objets.
- **Forêt** : ensemble de domaines partageant un schéma et des relations de confiance ; *frontière de sécurité ultime* d'AD.
- **OU (unité d'organisation)** : conteneur pour organiser et déléguer l'administration.
- **GPO (stratégie de groupe)** : mécanisme de configuration/sécurité appliqué massivement aux objets.

**Principe.** Cette structure détermine *qui administre quoi* et *comment les politiques se propagent*. Sa complexité crée des chemins d'attaque souvent invisibles (relations de confiance, délégations, héritage de GPO).

Une comparaison aide à retenir ces mots. La forêt est le pays, avec ses lois ; le domaine est une région ; l'OU est un quartier dont on confie l'entretien à quelqu'un ; la stratégie de groupe est un arrêté qui s'applique à tous ses habitants. Beaucoup d'entreprises ont cru se protéger en créant plusieurs domaines dans une même forêt. La région voisine partage pourtant la même frontière, et celui qui prend l'une finit par atteindre l'autre. Une vraie séparation exige une autre forêt.

🧭 **Taxonomie** — La **forêt** est la vraie frontière de sécurité : compromettre un domaine peut, via les relations de confiance, menacer toute la forêt.

🎯 **À retenir** — Comprendre la structure AD (forêt > domaine > OU, + GPO) est indispensable : c'est la carte du terrain que l'attaquant cherche à cartographier.


## Chapitre 157 — Kerberos

**Définition.** Protocole d'authentification d'AD fondé sur des *tickets* délivrés par un centre de distribution de clés (KDC, porté par le contrôleur de domaine).

**Principe.** Après authentification, l'utilisateur reçoit un ticket initial (TGT) lui permettant d'obtenir des tickets de service (TGS) pour accéder aux ressources, sans renvoyer son mot de passe. La sécurité repose sur des secrets cryptographiques (dont celui du compte *krbtgt*, clé de voûte du domaine).

Le parc d'attractions fournit une bonne image. À l'entrée, vous montrez votre pièce d'identité et recevez un bracelet : c'est le TGT. Devant chaque manège, le bracelet permet d'obtenir un billet, qui est le ticket de service. Personne ne vous redemande votre pièce d'identité de la journée. Chaque attaque de cette partie vise un moment précis de ce parcours : copier le billet, voler le bracelet, ou s'emparer de la machine qui fabrique les bracelets. Notez que l'horloge joue un rôle, puisque les billets expirent : un décalage de quelques minutes suffit à tout bloquer.

🧭 **Taxonomie** — De nombreuses attaques d'identité ciblent Kerberos : kerberoasting (TGS), AS-REP roasting (pré-auth), pass-the-ticket, golden ticket (forge de TGT via krbtgt), silver ticket (forge de TGS).

⚠️ **Erreur fréquente** — Ignorer la sensibilité extrême du compte *krbtgt* : sa compromission permet de forger des accès quasi indétectables (golden ticket).

🎯 **À retenir** — Kerberos évite de transmettre les mots de passe mais introduit des tickets et des secrets (krbtgt) dont l'abus est au cœur des attaques AD.


## Chapitre 158 — NTLM

**Définition.** Protocole d'authentification Windows plus ancien, par défi-réponse, encore présent pour compatibilité.

**Principe.** NTLM authentifie via un condensat (hash) du mot de passe plutôt que le mot de passe en clair. Cette mécanique rend possible la *réutilisation du hash* (pass-the-hash) et le *relais* (NTLM relay), car « prouver qu'on a le hash » suffit.

NTLM est l'ancien gardien que l'on n'a pas osé mettre à la retraite, parce qu'une imprimante et deux logiciels ne connaissent que lui. Microsoft a annoncé que NTLM serait désactivé par défaut pour les échanges en réseau, à partir de la prochaine grande version de Windows Server et des versions clientes associées.[^ntlm] Préparez ce départ en trois temps : enregistrer qui l'utilise encore, corriger les applications une par une, puis l'interdire d'abord aux comptes les plus puissants. L'enregistrement seul réserve souvent une bonne surprise, car quelques machines produisent l'essentiel du trafic.

🧭 **Taxonomie** — Racine du pass-the-hash (chapitre 168) et du NTLM relay (lié à SMB — chapitre 139).

⚠️ **Erreur fréquente** — Laisser NTLM (surtout ses versions anciennes) activé partout « pour compatibilité », au lieu de le restreindre et de privilégier Kerberos.

🎯 **À retenir** — NTLM, par sa mécanique de hash réutilisable, est un facilitateur majeur d'attaques d'identité : le restreindre et activer la signature/EPA est important.


## Chapitre 159 — LDAP

**Définition.** Protocole d'interrogation et de modification de l'annuaire (lecture/écriture des objets AD).

**Principe.** LDAP permet de *lire la structure* (énumération d'utilisateurs, groupes, ACL, délégations) et parfois de *modifier* des objets. C'est l'outil de reconnaissance interne d'AD par excellence, et un vecteur si les écritures sont mal contrôlées.

N'importe quel employé peut consulter l'annuaire, et c'est voulu : la messagerie et les applications en ont besoin. Un intrus muni d'un compte ordinaire lit donc lui aussi presque tout. On ne peut guère l'interdire, mais on peut le remarquer, car personne ne télécharge l'annuaire entier pour chercher un numéro de téléphone. Relisez également les champs « description » des comptes. On y trouve encore, dans de nombreuses entreprises, un mot de passe noté là pour rendre service à un collègue.

🧭 **Taxonomie** — Support de l'énumération AD (chapitre 128) et de l'analyse des chemins d'attaque (relations, ACL). Lié à l'injection LDAP côté applicatif (chapitre 101).

🎯 **À retenir** — LDAP est la « vue » de l'annuaire : un attaquant l'utilise pour cartographier les chemins vers les privilèges ; sa surveillance révèle la reconnaissance interne.


## Chapitre 160 — Comptes utilisateurs, machines et services

**Définition.** Les trois grands types de comptes dans AD.

- **Comptes utilisateurs** : personnes physiques.
- **Comptes machines** : ordinateurs joints au domaine (avec leur propre secret).
- **Comptes de service** : identités non humaines exécutant des applications/services, souvent à privilèges élevés et mots de passe rarement changés.

**Principe.** Les comptes de service sont une cible privilégiée : puissants, persistants, parfois avec un SPN exposé (cible du kerberoasting) et des mots de passe faibles/anciens.

Un compte de service ressemble à un employé qui ne dort jamais, ne part jamais et n'a pas de chef. Il a souvent été créé par un prestataire, avec des droits d'administrateur « pour que cela marche ». Changer son mot de passe fait peur, parce que nul ne sait ce qui s'arrêtera. Les comptes gérés par le système, appelés gMSA, renouvellent ce mot de passe tout seuls. Commencez par une application simple, réussissez, puis montrez le résultat aux autres équipes.

🧭 **Taxonomie** — Les comptes de service relient kerberoasting (chapitre 163), permissions excessives (chapitre 76) et persistance.

🎯 **À retenir** — Les comptes de service, puissants et négligés, sont un maillon faible classique : mots de passe forts, gMSA, moindre privilège et rotation.


## Chapitre 161 — Groupes privilégiés

**Définition.** Groupes conférant des droits étendus (administrateurs du domaine, de l'entreprise, opérateurs divers).

**Principe.** L'appartenance à ces groupes est la « clé du royaume ». Les attaquants cherchent à y accéder directement ou *indirectement* (via une chaîne d'ACL/délégations menant à un membre). Leur surveillance et leur minimisation sont prioritaires.

Le groupe des administrateurs du domaine devrait pouvoir se réciter de mémoire. S'il faut une page pour l'imprimer, il a perdu son sens. Pensez aussi aux groupes moins connus, comme les opérateurs de sauvegarde ou d'impression, créés à une autre époque et dotés de pouvoirs étonnants. L'idéal est un groupe presque vide, dans lequel on entre pour une heure après une demande, et dont chaque entrée envoie un message à deux personnes.

🧭 **Taxonomie** — Cible finale des chemins d'attaque AD ; lié au tiering (chapitre 162) et à l'abus d'ACL (chapitre 178).

⚠️ **Erreur fréquente** — Comptes nominatifs accumulés dans les groupes d'administration, jamais revus (privilege creep).

🎯 **À retenir** — Minimiser et surveiller l'appartenance aux groupes privilégiés est l'un des contrôles AD les plus rentables.


## Chapitre 162 — Tier 0, Tier 1, Tier 2

**Définition.** Modèle de cloisonnement des privilèges d'administration (rappel du chapitre 19, appliqué à AD).

- **Tier 0** : ce qui contrôle l'identité (contrôleurs de domaine, comptes d'admin du domaine, krbtgt, AD CS).
- **Tier 1** : serveurs et applications.
- **Tier 2** : postes de travail.

**Principe.** Étanchéité entre tiers : un identifiant d'un tier ne doit jamais s'exposer sur un tier inférieur. Casser cette règle (un admin du domaine se connectant à un poste) offre à l'attaquant un chemin direct vers le Tier 0.

En pratique, la règle se vérifie dans les journaux. Cherchez, sur le dernier mois, toutes les connexions de comptes de niveau 0 à des machines qui ne le sont pas. La liste n'est presque jamais vide. On y trouve un dépannage urgent, un outil de sauvegarde et parfois l'antivirus, dont le compte a accès à tout. Ce dernier cas est instructif : un outil qui peut exécuter une commande sur un contrôleur de domaine fait lui-même partie du niveau 0. Microsoft a depuis élargi le modèle au cloud, sous le nom de modèle d'accès d'entreprise, sans abandonner cette idée d'étanchéité.

🧭 **Taxonomie** — Contre-mesure structurante du pass-the-hash, du lateral movement et de l'élévation vers le domaine.

🎯 **À retenir** — Le tiering empêche qu'un poste banal compromis ne mène au contrôle du domaine. C'est l'ossature défensive d'AD.


## Chapitre 163 — Kerberoasting

Technique visant à obtenir, puis à casser hors ligne, le secret de *comptes de service* via leurs tickets Kerberos. Tout utilisateur authentifié peut demander un ticket de service pour un compte doté d'un SPN ; ce ticket est chiffré avec une clé dérivée du mot de passe du compte de service. Si ce mot de passe est faible, il peut être retrouvé hors ligne, sans alerter le système.

N'importe quel compte du domaine peut demander ce ticket : c'est le fonctionnement normal. L'étape suivante se déroule sur l'ordinateur de l'attaquant, sans aucune trace chez vous. Vous ne disposez donc que d'un bref instant pour voir quelque chose. Un compte de service fictif, que personne n'utilise, fournit la meilleure alerte : toute demande le concernant est suspecte. Le passage de Microsoft à un chiffrement plus fort par défaut, en 2026, réduit le risque,[^rc4] mais un mot de passe faible reste un mot de passe faible.

🔧 **Exemple** — Un compte de service au mot de passe faible voit son ticket récupéré, puis son secret deviné hors ligne, donnant à l'attaquant ses privilèges.

**Où la ranger.** Credential Access (ATT&CK T1558.003). Formes rencontrées : selon l'algorithme de chiffrement et la robustesse du mot de passe ciblé.

**Conséquences possibles :** compromission de comptes de service (souvent privilégiés), élévation, persistance.

**Signaux à surveiller :** demandes anormales de tickets de service (volume, comptes ciblés), chiffrement faible demandé, surveillance Kerberos.

🛡️ **Comment s'en protéger** — Mots de passe **longs et aléatoires** pour les comptes de service (idéalement **gMSA** à rotation automatique), moindre privilège, suppression des SPN inutiles, chiffrement fort, surveillance.

⚠️ **Erreur fréquente** — Comptes de service à mot de passe faible et privilèges élevés, jamais changés.

🎯 **À retenir** — Le kerberoasting transforme un compte de service à mot de passe faible en porte d'entrée silencieuse : gMSA et mots de passe forts le neutralisent.


## Chapitre 164 — AS-REP roasting

Technique exploitant les comptes dont la *pré-authentification Kerberos est désactivée* pour récupérer un élément cassable hors ligne. Quand la pré-authentification est désactivée pour un compte, on peut obtenir une réponse chiffrée avec une clé dérivée de son mot de passe, puis tenter de retrouver ce dernier hors ligne.

La pré-authentification oblige l'utilisateur à montrer qu'il connaît le mot de passe avant de recevoir quoi que ce soit. Sans elle, le contrôleur remet une enveloppe à un inconnu, et la clé de l'enveloppe dépend du mot de passe. L'option a souvent été décochée il y a quinze ans pour un logiciel disparu depuis. Un inventaire de ces comptes prend une minute et permet presque toujours de tous les corriger.

🔧 **Exemple** — Un compte sans pré-authentification permet de récupérer un matériel chiffré servant à deviner son mot de passe hors ligne.

**Où la ranger.** Credential Access (ATT&CK T1558.004). Formes rencontrées : selon la robustesse du mot de passe et le compte ciblé.

**Conséquences possibles :** compromission de comptes, élévation, persistance.

**Signaux à surveiller :** comptes sans pré-authentification (audit), demandes anormales, surveillance Kerberos.

🛡️ **Comment s'en protéger** — **Activer la pré-authentification** pour tous les comptes, mots de passe forts, audit régulier de cette propriété, surveillance.

⚠️ **Erreur fréquente** — Laisser des comptes hérités avec pré-authentification désactivée.

🎯 **À retenir** — Désactiver la pré-authentification crée une faiblesse cassable hors ligne : auditer et réactiver la pré-auth partout.


## Chapitre 165 — Password spraying

Tester *quelques* mots de passe courants contre *de nombreux* comptes, pour éviter les verrouillages. Au lieu d'essayer beaucoup de mots de passe sur un compte (brute force, qui verrouille), on essaie un mot de passe probable sur tous les comptes, puis on recommence lentement — discret et efficace contre les politiques faibles.

Imaginez un voleur qui essaie une seule clé sur chaque porte de la ville. Aucun habitant ne remarque plus d'un essai. C'est uniquement en regardant la ville entière que l'on comprend. Le SOC doit donc compter les échecs par origine et par période, et non par compte. Surveillez surtout la réussite isolée au milieu des échecs : c'est elle, l'incident.

![Trois nuages de points : force brute sur un compte, pulvérisation sur huit comptes, erreur humaine suivie d'une réussite](../../../assets/taxonomie-de-la-cybersecurite-force-brute-pulverisation.webp)

*La forme des échecs dit presque tout. Figure du cours, données simulées.*

🔧 **Exemple** — Un mot de passe saisonnier courant est testé une fois sur l'ensemble des comptes de l'organisation.

**Où la ranger.** Credential Access (ATT&CK T1110.003). Formes rencontrées : spraying lent/distribué, ciblé sur des services exposés (VPN, messagerie cloud, RDP).

**Conséquences possibles :** compromission de comptes faibles, accès initial, point de départ d'une intrusion.

**Signaux à surveiller :** nombreux comptes avec un échec quasi simultané, schémas distribués, pics d'authentification, surveillance.

🛡️ **Comment s'en protéger** — **MFA** (parade principale), mots de passe robustes/bannissement des mots de passe courants, détection de spraying, verrouillage intelligent, surveillance des services exposés.

⚠️ **Erreur fréquente** — Se fier au seul verrouillage de compte (contourné par le spraying) sans MFA ni détection.

🎯 **À retenir** — Le spraying contourne les verrouillages classiques ; le MFA et la détection des schémas distribués sont les vraies parades.


## Chapitre 166 — Brute force

Essayer systématiquement de nombreuses combinaisons pour deviner un secret (mot de passe, clé, PIN). Par essais répétés (en ligne ou hors ligne sur des condensats volés), on finit par trouver un secret faible. La robustesse du secret et la limitation des essais déterminent la faisabilité.

La force brute sur un service en ligne est lente et bruyante ; quelques limites l'arrêtent. Hors ligne, sur une base de mots de passe volée, rien ne la ralentit, sauf la manière dont ils ont été enregistrés. Voilà pourquoi la longueur d'une phrase de passe importe davantage que l'ajout d'un point d'exclamation, et pourquoi le stockage doit être volontairement lent à calculer.

🔧 **Exemple** — Un service sans limitation d'essais permet de tester un très grand nombre de mots de passe jusqu'à succès.

**Où la ranger.** Credential Access (ATT&CK T1110). Formes rencontrées : brute force en ligne (contre un service), hors ligne (sur des hash volés), par dictionnaire, ciblé.

**Conséquences possibles :** compromission de comptes, accès non autorisé.

**Signaux à surveiller :** pics d'échecs d'authentification, essais répétés, surveillance, alertes de verrouillage.

🛡️ **Comment s'en protéger** — **Limitation/verrouillage**, MFA, mots de passe forts, hachage lent et salé (contre le hors ligne), CAPTCHA ciblé, surveillance.

⚠️ **Erreur fréquente** — Hacher les mots de passe avec un algorithme rapide (facilite le brute force hors ligne) au lieu d'un algorithme lent dédié.

🎯 **À retenir** — Le brute force réussit contre les secrets faibles et les services non limités : robustesse + limitation + MFA + hachage lent.


## Chapitre 167 — Credential stuffing

Réutiliser des identifiants volés ailleurs (fuites) pour se connecter, en pariant sur la *réutilisation de mots de passe*. D'immenses listes d'identifiants issus de fuites sont testées automatiquement ; les utilisateurs réutilisant leurs mots de passe sont compromis sans aucun « cassage ».

L'attaquant ne devine rien : il connaît déjà la réponse, donnée un jour à un autre site. La victime peut donc avoir choisi un excellent mot de passe. Du côté du service, les connexions réussies ressemblent à celles de clients ordinaires, réparties sur de nombreuses adresses. Comparer les mots de passe choisis avec les listes de fuites connues bloque une grande partie des tentatives avant qu'elles n'aient lieu.

🔧 **Exemple** — Des couples identifiant/mot de passe d'une fuite tierce sont essayés massivement contre un service.

**Où la ranger.** Credential Access (ATT&CK T1110.004). Formes rencontrées : stuffing distribué, ciblé sur des services grand public, combiné à la rotation d'IP (contre la limitation).

**Conséquences possibles :** prise de comptes en masse, fraude, accès initial.

**Signaux à surveiller :** pics de connexions avec taux d'échec élevé, sources distribuées, identifiants connus comme compromis, surveillance.

🛡️ **Comment s'en protéger** — **MFA**, détection des identifiants compromis (bannissement), limitation, unicité des mots de passe (gestionnaires), surveillance comportementale.

⚠️ **Erreur fréquente** — Compter sur la « complexité » des mots de passe alors que le problème est leur *réutilisation*.

🎯 **À retenir** — Le stuffing exploite la réutilisation : MFA et détection des identifiants déjà fuités sont déterminants.


## Chapitre 168 — Pass-the-hash

S'authentifier en réutilisant le *condensat (hash)* du mot de passe, sans connaître le mot de passe en clair. Avec NTLM (chapitre 158), prouver qu'on détient le hash suffit. Un hash volé en mémoire sur une machine permet de s'authentifier ailleurs comme l'utilisateur, sans cassage.

Pour certains protocoles anciens, l'empreinte du mot de passe vaut le mot de passe. Le changer pour une phrase de quarante caractères n'y ferait rien, puisque l'attaquant n'a jamais eu besoin de le connaître. Il faut empêcher l'empreinte de se trouver sur la machine attaquée. D'où la règle, stricte en apparence, qui interdit à l'administrateur du domaine d'ouvrir une session sur un poste ordinaire, même « deux minutes pour dépanner ».

🔧 **Exemple** — Un hash récupéré sur un poste est réutilisé pour s'authentifier sur d'autres machines acceptant NTLM.

**Où la ranger.** Lateral Movement / Credential Access (ATT&CK T1550.002). Formes rencontrées : selon le compte et la portée (local vs domaine).

**Conséquences possibles :** mouvement latéral, élévation si le hash est privilégié, propagation.

**Signaux à surveiller :** authentifications NTLM anormales, usage d'un même compte sur de nombreuses machines, EDR, surveillance.

🛡️ **Comment s'en protéger** — **Tiering** (ne pas exposer de hash privilégiés sur des machines basses), **LAPS** (mots de passe locaux uniques), restriction de NTLM, protection des secrets (Credential Guard), moindre privilège, détection.

⚠️ **Erreur fréquente** — Mots de passe d'administrateur local identiques partout : un hash volé ouvre tout le parc.

🎯 **À retenir** — Pass-the-hash réutilise une preuve sans casser le secret : tiering, LAPS et protection mémoire des secrets sont les parades clés.


## Chapitre 169 — Pass-the-ticket

Réutiliser un *ticket Kerberos* volé pour accéder à des ressources sans connaître le mot de passe. Un ticket Kerberos (TGT ou TGS) extrait de la mémoire d'une machine peut être réinjecté pour se faire passer pour l'utilisateur jusqu'à son expiration.

Le ticket ressemble à un billet de concert déjà acheté. Celui qui le détient entre, et l'ouvreur ne demande pas la carte bancaire. Le billet expire au bout de quelques heures, ce qui limite l'attaque. Lors d'une réponse à incident, on ferme donc les sessions des comptes touchés, car renouveler le mot de passe ne retire pas les billets déjà imprimés.

🔧 **Exemple** — Un ticket récupéré en mémoire est réutilisé pour accéder aux ressources du titulaire.

**Où la ranger.** Lateral Movement / Credential Access (ATT&CK T1550.003). Formes rencontrées : réutilisation de TGT (accès large) ou de TGS (accès à un service précis).

**Conséquences possibles :** mouvement latéral, accès aux ressources, élévation selon le ticket.

**Signaux à surveiller :** usage de tickets depuis des emplacements anormaux, anomalies Kerberos, EDR.

🛡️ **Comment s'en protéger** — Protection des secrets en mémoire (Credential Guard), tiering, durée de vie des tickets maîtrisée, moindre privilège, détection comportementale.

⚠️ **Erreur fréquente** — Négliger la protection de la mémoire des contrôleurs/serveurs où des tickets précieux résident.

🎯 **À retenir** — Pass-the-ticket réutilise des tickets volés : protéger la mémoire et appliquer le tiering limite le vol et la portée.


## Chapitre 170 — Overpass-the-hash

Utiliser un hash NTLM pour obtenir un *ticket Kerberos* légitime, combinant les deux mondes (aussi appelé « pass-the-key »). À partir d'un hash volé, l'attaquant demande un TGT Kerberos valide, obtenant ainsi une authentification Kerberos « propre » sans le mot de passe en clair — plus discret que le NTLM pur.

La technique fait le pont entre l'ancien monde et le nouveau. L'attaquant part d'une empreinte, puis obtient un ticket parfaitement régulier. À partir de là, il se comporte comme un utilisateur moderne. Supprimer NTLM est un très bon projet, mais ne suffit donc pas à rendre les empreintes inoffensives. Le signal le plus utile est une demande de ticket partant d'une machine où cet utilisateur ne travaille jamais.

🔧 **Exemple** — Un hash sert à obtenir un ticket Kerberos, utilisé ensuite comme une authentification normale.

**Où la ranger.** Credential Access / Lateral Movement (ATT&CK T1550). Formes rencontrées : selon la clé utilisée et la portée obtenue.

**Conséquences possibles :** mouvement latéral plus furtif, accès aux ressources Kerberos.

**Signaux à surveiller :** incohérences entre type d'authentification et contexte, anomalies Kerberos, EDR.

🛡️ **Comment s'en protéger** — Identiques au pass-the-hash/ticket : tiering, protection mémoire (Credential Guard), LAPS, restriction NTLM, détection.

⚠️ **Erreur fréquente** — Croire que « passer à Kerberos » suffit si les hash restent volables en mémoire.

🎯 **À retenir** — Overpass-the-hash transforme un hash en ticket Kerberos : la protection des secrets en mémoire et le tiering restent les parades.


## Chapitre 171 — Golden ticket

Forge d'un *TGT arbitraire* à partir du secret du compte *krbtgt*, donnant un accès quasi total et persistant au domaine. Le compte krbtgt signe les TGT ; quiconque détient son secret peut forger des tickets pour n'importe quel utilisateur (y compris administrateur), valides et difficiles à révoquer sans réinitialiser krbtgt (deux fois).

Le domaine signe tous les tickets avec un secret unique. Celui qui le vole imprime ses propres billets, au nom de n'importe qui, sans passer par le guichet. Changer le mot de passe des administrateurs ne sert à rien. Il faut renouveler ce secret, et le faire deux fois, car le domaine accepte encore le précédent. Laissez un délai entre les deux opérations, sinon vous couperez des services légitimes.

🔧 **Exemple** — Avec le secret krbtgt, l'attaquant fabrique un ticket d'administrateur du domaine valide longtemps.

**Où la ranger.** Persistence / Privilege Escalation (ATT&CK T1558.001). Formes rencontrées : selon la portée et la durée forgées.

**Conséquences possibles :** contrôle total et persistant du domaine, persistance majeure, très difficile à éradiquer.

**Signaux à surveiller :** tickets aux propriétés anormales (durées, chiffrement), incohérences, surveillance avancée.

🛡️ **Comment s'en protéger** — **Protéger krbtgt absolument** (Tier 0), rotation (double) de krbtgt en cas de suspicion, durcissement et surveillance des contrôleurs, limiter l'accès au Tier 0.

⚠️ **Erreur fréquente** — Sous-estimer la criticité de krbtgt et ne jamais prévoir sa rotation après incident.

🎯 **À retenir** — Le golden ticket signifie un domaine entièrement compromis et persistant : la protection de krbtgt et sa rotation post-incident sont vitales.


## Chapitre 172 — Silver ticket

Forge d'un *ticket de service (TGS)* pour un service précis, à partir du secret de ce service, sans passer par le KDC. Plus ciblé que le golden ticket : avec le secret d'un compte de service, l'attaquant forge des accès à *ce* service, plus furtivement (le contrôleur n'est pas sollicité).

Le ticket d'or ouvre tout le domaine, le ticket d'argent une seule porte. Il est en revanche plus discret, puisque le contrôleur de domaine n'est jamais consulté et n'enregistre rien. Les traces se trouvent uniquement sur le serveur visité. Si vos journaux ne proviennent que des contrôleurs, cette attaque restera invisible ; il faut aussi collecter ceux des serveurs importants.

🔧 **Exemple** — Le secret d'un service permet de forger un accès direct à ce service, sans interaction avec le contrôleur de domaine.

**Où la ranger.** Persistence / Lateral Movement (ATT&CK T1558.002). Formes rencontrées : selon le service ciblé.

**Conséquences possibles :** accès persistant et furtif à un service, mouvement latéral ciblé.

**Signaux à surveiller :** plus difficile (pas de trace côté KDC) ; surveillance des accès de service incohérents, anomalies.

🛡️ **Comment s'en protéger** — Mots de passe forts/gMSA pour les comptes de service, rotation, moindre privilège, surveillance des services, durcissement.

⚠️ **Erreur fréquente** — Comptes de service à secret faible/statique, permettant la forge silencieuse de tickets.

🎯 **À retenir** — Le silver ticket forge des accès furtifs à un service : protéger et faire tourner les secrets de service (gMSA) est la parade.


## Chapitre 173 — DCSync

Abus consistant à se faire passer pour un contrôleur de domaine afin de *demander la réplication* des secrets de l'annuaire (dont les condensats des comptes). Un compte disposant de droits de réplication peut demander à un contrôleur de lui « répliquer » des secrets, comme le ferait un autre contrôleur — extrayant ainsi des hash sensibles (y compris krbtgt).

Les contrôleurs de domaine se recopient les uns les autres en permanence. L'attaquant se présente comme l'un d'eux et demande poliment la copie. Il n'a même pas besoin d'ouvrir une session sur le contrôleur. Votre réseau compte sans doute deux ou trois contrôleurs, dont vous connaissez les adresses. Une demande de réplication venant d'une autre machine est donc l'une des alertes les plus fiables qui soient.

🔧 **Exemple** — Un compte aux droits de réplication récupère les condensats de comptes privilégiés via le mécanisme de réplication.

**Où la ranger.** Credential Access (ATT&CK T1003.006). Formes rencontrées : selon les comptes/secrets ciblés.

**Conséquences possibles :** vol des secrets du domaine, préparation de golden ticket, compromission totale.

**Signaux à surveiller :** demandes de réplication provenant d'hôtes non-contrôleurs, surveillance des droits de réplication et des événements associés.

🛡️ **Comment s'en protéger** — **Restreindre strictement les droits de réplication** (Tier 0), surveiller leur attribution, durcissement des contrôleurs, détection des réplications anormales.

⚠️ **Erreur fréquente** — Droits de réplication accordés trop largement ou non surveillés.

🎯 **À retenir** — DCSync extrait les secrets du domaine en imitant un contrôleur : verrouiller et surveiller les droits de réplication est essentiel.


## Chapitre 174 — DCShadow

Abus enregistrant un *faux contrôleur de domaine* pour injecter des modifications dans l'annuaire de façon furtive. En se faisant passer pour un contrôleur légitime, l'attaquant pousse des modifications (ajout de droits, portes dérobées) via la réplication, contournant une partie de la journalisation classique.

DCSync lit l'annuaire, DCShadow y écrit. L'attaquant joue pendant quelques secondes le rôle d'un contrôleur, transmet une modification, puis disparaît. Le changement semble provenir du fonctionnement normal, sans passer par les journaux habituels. Il faut posséder déjà des droits très élevés : cette technique sert à se cacher et à rester, pas à entrer. Comparer régulièrement l'annuaire à un état de référence permet de la découvrir.

🔧 **Exemple** — Une modification malveillante de l'annuaire est introduite via un mécanisme de réplication, en imitant un contrôleur.

**Où la ranger.** persistance et dissimulation (ATT&CK T1207). Depuis la version 19, d'avril 2026, l'ancienne tactique « Defense Evasion » est séparée en deux : la furtivité et l'affaiblissement des défenses. Formes rencontrées : selon les modifications injectées (persistance, élévation).

**Conséquences possibles :** persistance furtive, élévation, altération de l'annuaire difficile à repérer.

**Signaux à surveiller :** apparition d'objets contrôleurs inattendus, réplications anormales, surveillance avancée d'AD.

🛡️ **Comment s'en protéger** — Restreindre qui peut enregistrer/agir comme contrôleur (Tier 0), surveillance fine de la réplication et du schéma, durcissement, détection spécialisée.

⚠️ **Erreur fréquente** — Ne surveiller que les journaux classiques, que DCShadow contourne partiellement.

🎯 **À retenir** — DCShadow injecte des changements en imitant un contrôleur : seule une surveillance avancée de la réplication le détecte.


## Chapitre 175 — Delegation abuse (délégation Kerberos)

Abus des mécanismes de *délégation Kerberos*, qui permettent à un service d'agir au nom d'un utilisateur. La délégation autorise un service à réutiliser l'identité d'un utilisateur pour accéder à d'autres ressources. Mal configurée (surtout la délégation *non contrainte*), elle permet à un attaquant contrôlant ce service d'usurper des utilisateurs privilégiés.

Un serveur web doit parfois consulter un autre serveur au nom du visiteur. On lui donne donc une procuration. Sans limite, cette procuration vaut partout et pour tout. Si un administrateur visite ce serveur, son pouvoir y reste déposé. Remplacez les procurations générales par des procurations nominatives, et placez les comptes sensibles dans le groupe qui interdit toute délégation.

🔧 **Exemple** — Un service avec délégation non contrainte capte des tickets d'utilisateurs privilégiés s'y connectant, permettant leur usurpation.

**Où la ranger.** Privilege Escalation / Lateral Movement. Formes rencontrées : délégation non contrainte (la plus dangereuse), contrainte, et RBCD (chapitre 176).

**Conséquences possibles :** usurpation d'identités privilégiées, élévation, mouvement latéral.

**Signaux à surveiller :** audit des configurations de délégation, comptes à délégation non contrainte, anomalies Kerberos.

🛡️ **Comment s'en protéger** — **Supprimer la délégation non contrainte**, préférer la délégation contrainte/RBCD maîtrisée, marquer les comptes sensibles comme non délégables, audit régulier, Tier 0.

⚠️ **Erreur fréquente** — Laisser des serveurs en délégation non contrainte (configuration historique très risquée).

🎯 **À retenir** — La délégation non contrainte est une bombe à retardement : l'éliminer et protéger les comptes sensibles de la délégation est prioritaire.


## Chapitre 176 — RBCD (Resource-Based Constrained Delegation abuse)

Abus de la *délégation contrainte basée sur les ressources*, où la configuration de délégation est portée par l'objet ressource. Si un attaquant peut modifier l'attribut de délégation d'un objet (via un droit d'écriture mal maîtrisé), il peut se configurer pour usurper des utilisateurs sur cette ressource, élevant ses privilèges.

D'ordinaire, l'administrateur décide qui peut agir au nom des autres. Ici, la décision est inscrite sur la ressource elle-même. Celui qui peut modifier l'objet d'un serveur choisit donc qui a le droit de s'y présenter. L'attaque commence par un droit d'écriture anodin en apparence. Limitez aussi le nombre de machines qu'un utilisateur ordinaire peut ajouter au domaine : la valeur d'usine est de dix, et presque personne n'en a besoin.

🔧 **Exemple** — Un droit d'écriture sur un objet machine est exploité pour configurer une délégation autorisant l'usurpation d'un compte privilégié sur cette machine.

**Où la ranger.** Privilege Escalation / Lateral Movement. Formes rencontrées : selon l'objet et les droits d'écriture exploités.

**Conséquences possibles :** élévation de privilèges, usurpation, prise de contrôle de ressources.

**Signaux à surveiller :** modifications anormales des attributs de délégation, surveillance des ACL et des écritures sur objets, anomalies Kerberos.

🛡️ **Comment s'en protéger** — Contrôler strictement les **droits d'écriture** sur les objets (ACL), surveiller les attributs de délégation, durcissement, moindre privilège, Tier 0.

⚠️ **Erreur fréquente** — Droits d'écriture sur des objets machine/compte accordés trop largement.

🎯 **À retenir** — RBCD transforme un droit d'écriture mal placé en élévation : la maîtrise des ACL et la surveillance des attributs de délégation sont clés.


## Chapitre 177 — GPO abuse

Abus des *stratégies de groupe* (GPO) pour déployer des configurations/actions malveillantes à grande échelle. Les GPO s'appliquent massivement aux objets liés. Un attaquant pouvant *modifier* une GPO (ou la lier à une OU) peut pousser des actions malveillantes (tâches, scripts, paramètres) sur de nombreuses machines/utilisateurs.

La stratégie de groupe est le haut-parleur du domaine : une phrase, et des milliers de machines obéissent. Un compte délégué pour gérer l'écran de veille d'un service peut suffire à parler dans ce haut-parleur. Plusieurs rançongiciels l'ont utilisé pour se déployer partout en quelques minutes. Toute modification d'une stratégie liée aux serveurs ou aux contrôleurs devrait produire un message lu par une personne.

🔧 **Exemple** — Une GPO modifiable est détournée pour déployer une configuration affaiblissant la sécurité sur tout un périmètre.

**Où la ranger.** Privilege Escalation / Lateral Movement / Persistence. Formes rencontrées : modification de GPO existante, liaison d'une GPO à une OU, abus de droits sur les GPO.

**Conséquences possibles :** compromission massive, élévation, persistance, désactivation de défenses.

**Signaux à surveiller :** modifications de GPO inattendues, changements de liaison, surveillance des droits sur les GPO et des journaux.

🛡️ **Comment s'en protéger** — Restreindre et **surveiller les droits de modification des GPO**, contrôle de version/validation des changements, moindre privilège, Tier 0, audit.

⚠️ **Erreur fréquente** — Droits de modification de GPO accordés trop largement, sans surveillance.

🎯 **À retenir** — Une GPO est un levier de déploiement de masse : qui peut la modifier peut compromettre largement. Restreindre et surveiller ces droits.


## Chapitre 178 — ACL abuse

Exploitation de *droits d'accès mal configurés* sur les objets de l'annuaire pour élever ses privilèges via des chaînes de permissions. AD est un graphe de permissions ; certains droits (réinitialiser un mot de passe, modifier l'appartenance d'un groupe, écrire un attribut) permettent de prendre le contrôle d'autres objets. En enchaînant ces droits, un attaquant trace un *chemin* d'un compte peu privilégié vers l'administration du domaine.

Alice peut modifier le groupe Support. Le groupe Support peut réinitialiser le mot de passe de Bruno. Bruno administre un serveur sur lequel se connecte un administrateur du domaine. Pris séparément, chaque droit paraît raisonnable. Ensemble, ils forment un escalier. Les outils qui dessinent ces chemins rendent service au défenseur autant qu'à l'attaquant : en retirant une seule marche bien choisie, on fait souvent disparaître des dizaines de chemins.

🔧 **Exemple** — Un compte a le droit de modifier l'appartenance d'un groupe qui, lui-même, mène par étapes à un groupe privilégié — l'attaquant remonte la chaîne.

**Où la ranger.** Privilege Escalation (cœur des « chemins d'attaque » AD). Formes rencontrées : droits de réinitialisation de mot de passe, d'écriture d'appartenance de groupe, de propriété d'objet, d'écriture d'attributs sensibles.

**Conséquences possibles :** élévation jusqu'au contrôle du domaine, souvent par des chemins invisibles à l'œil nu.

**Signaux à surveiller :** analyse des chemins d'attaque (graphes d'ACL), modifications anormales d'appartenance/d'attributs, surveillance.

🛡️ **Comment s'en protéger** — **Audit et nettoyage des ACL**, cartographie des chemins d'attaque (outils de graphe), moindre privilège, Tier 0, surveillance des modifications sensibles.

⚠️ **Erreur fréquente** — Délégations d'administration historiques jamais revues, créant des chemins d'élévation cachés.

🎯 **À retenir** — AD est un graphe de droits : l'abus d'ACL relie un compte banal à l'admin du domaine. Cartographier et nettoyer ces chemins est une défense majeure.


## Chapitre 179 — Shadow credentials

Technique ajoutant des *informations d'authentification alternatives* (par clé/certificat) à un compte pour s'authentifier comme lui. En écrivant sur un attribut d'authentification d'un compte (via un droit mal maîtrisé), l'attaquant y associe une clé qu'il contrôle, lui permettant ensuite de s'authentifier comme ce compte sans son mot de passe.

L'attaquant n'a pas changé la serrure, il a fait ajouter sa clé au trousseau autorisé. Le propriétaire continue d'utiliser la sienne et ne remarque rien. Renouveler le mot de passe laisse cette seconde clé en place. Lors de l'éradication, relisez donc les moyens d'authentification de chaque compte sensible, et pas seulement la date de son dernier changement de mot de passe.

🔧 **Exemple** — Une information d'authentification alternative est ajoutée à un compte privilégié, donnant un accès durable à l'attaquant.

**Où la ranger.** Credential Access / Persistence. Formes rencontrées : selon le droit d'écriture exploité et le compte ciblé.

**Conséquences possibles :** usurpation et persistance, élévation, contournement du changement de mot de passe.

**Signaux à surveiller :** modifications de l'attribut d'authentification, surveillance des écritures sensibles, anomalies.

🛡️ **Comment s'en protéger** — Restreindre les **droits d'écriture** sur les attributs d'authentification, surveiller ces modifications, durcissement de l'infrastructure de certificats, Tier 0.

⚠️ **Erreur fréquente** — Ne pas surveiller les écritures sur les attributs liés à l'authentification par clé.

🎯 **À retenir** — Les shadow credentials ajoutent une clé d'accès cachée à un compte : surveiller les écritures sur les attributs d'authentification est la parade.


## Chapitre 180 — AD CS abuse

Abus des *services de certificats d'Active Directory* (PKI interne) pour obtenir des certificats permettant l'usurpation ou l'élévation. Une autorité de certification interne mal configurée (modèles de certificats trop permissifs, droits d'inscription larges) peut être amenée à délivrer des certificats permettant de s'authentifier comme un autre utilisateur, y compris privilégié.

Le certificat est une pièce d'identité délivrée par l'entreprise. Si le guichet accepte que le demandeur écrive lui-même le nom qui figurera dessus, le système entier s'effondre, sans qu'aucune faille logicielle ne soit nécessaire. Un certificat reste en outre valable un an ou davantage, même après un changement de mot de passe. Le serveur qui les délivre mérite donc exactement la même protection qu'un contrôleur de domaine.

🔧 **Exemple** — Un modèle de certificat permissif permet d'obtenir un certificat au nom d'un compte privilégié, utilisé ensuite pour s'authentifier comme lui.

**Où la ranger.** Privilege Escalation / Persistence / Credential Access. Formes rencontrées : modèles de certificats vulnérables, droits d'inscription/gestion abusés, persistance via certificats à longue durée.

**Conséquences possibles :** élévation jusqu'au domaine, persistance durable (certificats peu révoqués), usurpation.

**Signaux à surveiller :** inscriptions de certificats anormales, audit des modèles et des droits, surveillance de la CA.

🛡️ **Comment s'en protéger** — **Durcir les modèles de certificats** et les droits d'inscription, traiter l'AD CS comme du **Tier 0**, audit régulier, surveillance, révocation/rotation.

⚠️ **Erreur fréquente** — Modèles de certificats permissifs et CA non considérée comme un actif Tier 0.

🎯 **À retenir** — L'AD CS mal configuré offre des chemins d'élévation et de persistance puissants : durcir les modèles et protéger la CA comme un joyau (Tier 0).


## Chapitre 181 — Credential dumping

Extraction d'identifiants (hash, tickets, mots de passe en mémoire, secrets stockés) depuis un système compromis. Sur une machine contrôlée, l'attaquant récupère les secrets présents en mémoire, dans les bases de comptes locales, ou dans des stockages applicatifs, pour alimenter pass-the-hash/ticket, lateral movement et élévation.

Pour éviter de redemander le mot de passe toutes les cinq minutes, Windows garde des secrets en mémoire. Le confort crée le butin. Les postes récents protègent mieux cette zone. Mais le plus efficace reste de se demander quels secrets n'auraient jamais dû passer par là : un serveur sur lequel aucun administrateur du domaine ne s'est connecté ne peut pas livrer son identité.

🔧 **Exemple** — Sur un poste compromis, des secrets résidant en mémoire sont récupérés pour rebondir vers d'autres systèmes.

**Où la ranger.** Credential Access (ATT&CK T1003) — alimente la plupart des techniques précédentes. Formes rencontrées : extraction mémoire de secrets, extraction de la base de comptes locale, vol de tickets, secrets d'applications/navigateurs.

**Conséquences possibles :** carburant du mouvement latéral et de l'élévation ; souvent l'étape pivot d'une intrusion.

**Signaux à surveiller :** accès anormaux aux processus/mémoire sensibles, alertes EDR, comportements de collecte d'identifiants.

🛡️ **Comment s'en protéger** — **Protection des secrets en mémoire** (Credential Guard), EDR, moindre privilège (pas d'admin local), tiering (limiter les secrets exposés), LAPS, durcissement, surveillance.

⚠️ **Erreur fréquente** — Laisser des secrets privilégiés résider sur des machines peu protégées (violation du tiering).

🎯 **À retenir** — Le credential dumping alimente presque toutes les attaques AD : protéger la mémoire, appliquer le tiering et l'EDR coupe le carburant.


## Chapitre 182 — Lateral movement en environnement Windows

Application concrète du mouvement latéral (chapitre 144) dans un parc Windows/AD, combinant les techniques précédentes. Après l'accès initial, l'attaquant enchaîne credential dumping → réutilisation (pass-the-hash/ticket) → abus de services d'administration (SMB/RDP/WinRM) → progression vers le Tier 0, jusqu'au contrôle du domaine.

Du premier poste au contrôleur, trois ou quatre sauts suffisent généralement. Chacun laisse une trace modeste : une connexion entre deux machines qui ne se parlaient pas, un service créé, un outil d'administration lancé à une heure étrange. Isolées, ces traces sont banales. Placées sur une même ligne de temps, elles dessinent une trajectoire. Voilà pourquoi l'analyste doit toujours demander « et juste avant ? ».

🔧 **Exemple** — Des identifiants récupérés sur un poste permettent d'atteindre un serveur, d'y récupérer d'autres secrets, puis de viser un contrôleur de domaine.

**Où la ranger.** Lateral Movement (ATT&CK). Formes rencontrées : via partages/SMB, via RDP, via exécution distante (WinRM/tâches), via outils d'administration légitimes (living-off-the-land).

**Conséquences possibles :** compromission progressive jusqu'au domaine, préalable au ransomware et à l'exfiltration.

**Signaux à surveiller :** connexions inter-machines anormales, usage atypique de comptes d'administration et d'outils légitimes, corrélation SIEM, EDR/NDR.

🛡️ **Comment s'en protéger** — **Tiering**, segmentation, LAPS, moindre privilège, MFA pour l'administration, bastion/PAM, durcissement, détection comportementale.

⚠️ **Erreur fréquente** — Réutilisation de comptes d'administration sur tous les tiers, mots de passe locaux identiques, absence de segmentation.

🎯 **À retenir** — Le lateral movement Windows est la « colonne vertébrale » des intrusions AD : tiering + LAPS + segmentation + détection le rendent lent et bruyant.


## Chapitre 183 — PAM, bastion et modèle tiering (synthèse défensive AD)

**Définition.** Récapitulatif des défenses structurantes de l'identité : gestion des accès privilégiés (PAM), bastion d'administration, et tiering.

**Principe.** Ces trois éléments, combinés, brisent les chemins d'attaque AD :

- le **tiering** empêche l'exposition de secrets privilégiés sur des machines peu fiables ;
- le **bastion** canalise et journalise tous les accès d'administration via un point durci ;
- le **PAM** supprime les secrets permanents (coffre-fort, accès just-in-time, rotation, enregistrement de session).

À cela s'ajoutent LAPS (mots de passe locaux uniques), MFA pour l'administration, Credential Guard (protection mémoire), audit des ACL/délégations/GPO, et surveillance comportementale.

Aucun de ces trois éléments ne suffit seul. Le bastion sans niveaux cloisonnés enregistre très proprement la fuite des secrets. Les niveaux sans bastion reposent sur la discipline de chacun. Le coffre sans les deux autres fabrique des mots de passe magnifiques, que l'on utilise ensuite sur une machine infectée. Si vous devez choisir un ordre, commencez par ce qui ne coûte rien : retirer des comptes des groupes puissants et empêcher les administrateurs du domaine d'ouvrir une session sur les postes. L'achat vient après.

🧭 **Taxonomie** — Ce chapitre relie toutes les attaques de la Partie 8 à leur antidote commun : casser la *réutilisation* et l'*exposition* des secrets privilégiés.

⚠️ **Erreur fréquente** — Déployer des outils PAM tout en laissant subsister des accès directs « de secours » non contrôlés qui contournent le dispositif.

🎯 **À retenir** — La défense de l'identité tient en une idée : *empêcher l'exposition et la réutilisation des secrets privilégiés*. Tiering + bastion + PAM + LAPS + MFA + surveillance forment le socle.

---

> Vous disposez d'une taxonomie des attaques d'identité (obtenir → réutiliser → forger → abuser des relations → atteindre le cœur → se déplacer) et de leur antidote commun (tiering, PAM/bastion, LAPS, protection mémoire, audit des ACL/délégations/GPO, surveillance).

---

> Partie 9 : Malware, phishing et attaques client-side
>
> Cette partie classe deux grandes familles : les **logiciels malveillants** (par fonction et par comportement) et l'**ingénierie sociale** (par canal et par cible). Le point commun : l'humain et le poste (chapitres 40, 59) sont les portes d'entrée.
>
> **Posture** : on décrit la *fonction*, les *impacts*, la *détection* et la *défense* — jamais comment créer un malware ni conduire une campagne offensive.

[^ntlm]: Microsoft, [Advancing Windows security: Disabling NTLM by default](https://techcommunity.microsoft.com/blog/windows-itpro-blog/advancing-windows-security-disabling-ntlm-by-default/4489526), 2026.
[^rc4]: Microsoft, [gestion de l'usage de RC4 par le KDC](https://support.microsoft.com/kb/5073381), KB5073381.

---
