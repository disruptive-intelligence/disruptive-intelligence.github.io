---
title: Partie 12 — Taxonomie des défenses
source: Cyber/11 Concepts/Cartes & familles/Taxonomie de la cybersécurité.md
note: Taxonomie de la cybersécurité
up:
- - Taxonomie de la cybersécurité
  - index.md
---

> Cette partie classe les contrôles défensifs et les *relie aux attaques* qu'ils contrent. C'est le pendant « D3FEND » du cours : à chaque famille d'attaque, une famille de défenses. On peut classer chaque défense par fonction (préventive/détective/corrective — chapitre 8) et par couche (hôte, réseau, identité, données, application, organisation).


## Chapitre 270 — Hardening

**Définition.** Durcissement : réduire la vulnérabilité d'un système par configuration (rappel du chapitre 21).

**Contre quoi.** Exploitation de services, mauvaise configuration, réduction de surface.

**Principe.** Appliquer des référentiels (CIS), désactiver l'inutile, sécuriser les réglages par défaut.

Le meilleur moment pour durcir une machine est avant sa mise en service. Une image de référence préparée une fois, puis utilisée partout, évite de reprendre chaque serveur à la main. Contrôlez ensuite l'écart avec cette référence. Une machine conforme à l'installation ne l'est souvent plus au bout de six mois, après quelques dépannages.

🎯 **À retenir** — Le durcissement ferme les portes ouvertes « par défaut » ; base de toute défense préventive.


## Chapitre 271 — Patch management

**Définition.** Processus d'application maîtrisée des correctifs de sécurité.

**Contre quoi.** Exploitation de vulnérabilités connues (services exposés, vers).

**Principe.** Prioriser selon gravité × exploitabilité × exposition (CVSS/EPSS/KEV — chapitre 32), tester, déployer vite ce qui est exposé.

Corriger vite suppose de pouvoir revenir en arrière. Un petit groupe pilote reçoit la mise à jour le premier jour, le reste suit deux ou trois jours plus tard. Pour une faille déjà exploitée sur un équipement exposé, on renonce à cette prudence : une heure d'interruption annoncée vaut mieux qu'une semaine d'arrêt subie.

⚠️ **Erreur fréquente** — Retarder les patchs des actifs exposés (porte d'entrée n°1).

🎯 **À retenir** — Patcher *vite et bien* ce qui est exposé est l'un des contrôles les plus rentables.


## Chapitre 272 — Antivirus / EDR

**Définition.** Protection des hôtes par signatures (antivirus) et par comportement/réponse (EDR — chapitre 250).

**Contre quoi.** Malwares, fileless, LOLBins, TTP sur l'hôte.

**Principe.** L'EDR ajoute la détection comportementale et la réponse (isolation, télémétrie) que l'antivirus seul n'offre pas.

Lors d'une intrusion, l'une des premières actions de l'attaquant consiste à éteindre cette protection. Activez donc le verrou qui empêche un administrateur local de la désinstaller. Traitez aussi son arrêt comme une alerte majeure, et non comme un incident technique que l'on transmettra au support le lendemain.

🎯 **À retenir** — L'EDR voit le comportement, pas seulement les fichiers : indispensable face aux menaces modernes.


## Chapitre 273 — Firewall

**Définition.** Filtrage du trafic réseau selon des règles (et, pour les NGFW, selon applications/identités/contenus).

**Contre quoi.** Accès non autorisés, réduction de surface réseau, contrôle des flux.

**Principe.** Filtrer entrant *et sortant* (le sortant limite C2/exfiltration), par défaut en deny.

On surveille volontiers ce qui entre, et l'on oublie ce qui sort. Un serveur de fichiers n'a aucune raison de contacter un site inconnu. Interdire la sortie par défaut, puis ouvrir ce qui est nécessaire, gêne considérablement l'intrus qui doit télécharger ses outils et emporter les données. La mise au point demande quelques semaines de patience.

🎯 **À retenir** — Le firewall contrôle les flux ; ne pas négliger le filtrage *sortant*.


## Chapitre 274 — WAF

**Définition.** *Web Application Firewall* : filtrage spécialisé du trafic web applicatif.

**Contre quoi.** Attaques web (injection, XSS, etc. — Partie 6), en *défense en profondeur*.

**Principe.** Détecte/bloque des motifs d'attaque web ; utile mais *ne remplace pas* un code sûr (contournable).

Le pare-feu applicatif offre du temps. Lorsqu'une faille est annoncée le matin et que le correctif demande trois jours, une règle peut bloquer les attaques connues dans l'intervalle. Il ne comprend cependant ni vos règles métier ni les droits de vos clients. Placé en simple observation depuis l'installation, il ne bloque rien du tout, et l'on s'en aperçoit trop souvent pendant l'incident.

⚠️ **Erreur fréquente** — Compter sur le WAF au lieu de corriger le code (le WAF se contourne).

🎯 **À retenir** — Le WAF est une couche supplémentaire, pas un substitut au développement sécurisé.


## Chapitre 275 — Reverse proxy

**Définition.** Intermédiaire en façade des services, masquant et filtrant l'accès aux serveurs.

**Contre quoi.** Exposition directe, réduction de surface, point de contrôle (TLS, filtrage).

**Principe.** Centralise terminaison TLS, filtrage, journalisation, et cache la topologie interne.

Le visiteur ne parle qu'à la réception, jamais directement au bureau. Cette position permet de gérer les certificats à un seul endroit et de retirer les serveurs de la vue du public. Elle fait aussi de la réception une cible. Conservez ses journaux ailleurs, et vérifiez que les serveurs situés derrière refusent toute personne qui prétendrait passer sans elle.

🎯 **À retenir** — Le reverse proxy concentre contrôle et discrétion en façade des services.


## Chapitre 276 — Bastion

**Définition.** Point d'accès unique et durci pour l'administration (rappel du chapitre 20).

**Contre quoi.** Vol/réutilisation d'identifiants d'administration, lateral movement vers le Tier 0.

**Principe.** Tous les accès privilégiés transitent par le bastion, journalisés/enregistrés.

Un bastion que l'on peut contourner n'est qu'une option. Vérifiez-le par l'essai : depuis un poste ordinaire, tentez d'ouvrir une session d'administration directement sur un serveur. Si cela fonctionne, l'attaquant prendra le même raccourci. Prévoyez aussi l'accès de secours, sous surveillance, pour le jour où le bastion lui-même tombe en panne.

🎯 **À retenir** — Le bastion canalise et trace l'administration : pilier du tiering et du PAM.


## Chapitre 277 — Segmentation réseau

**Définition.** Découpage du réseau en zones filtrées (rappel du chapitre 15).

**Contre quoi.** Lateral movement, pivoting, propagation (vers/ransomware).

**Principe.** Contenir un incident dans une zone ; limiter les flux est-ouest.

Le premier découpage utile est très simple : les postes d'un côté, les serveurs de l'autre, les sauvegardes et l'administration à part. Quatre zones correctement filtrées valent mieux que quarante réseaux entre lesquels tout circule. Contrôlez surtout les règles « tout autoriser », ajoutées lors d'une panne et jamais retirées.

🎯 **À retenir** — La segmentation compartimente le naufrage : un incident local ne devient pas global.


## Chapitre 278 — Microsegmentation

**Définition.** Segmentation fine au niveau de la charge de travail (rappel du chapitre 16).

**Contre quoi.** Lateral movement est-ouest, dans datacenter/cloud.

**Principe.** Autoriser uniquement les flux applicatifs explicitement nécessaires.

Elle convient d'abord aux applications qui comptent le plus et que l'on connaît le mieux. Demandez à l'équipe concernée de dessiner les échanges nécessaires, puis comparez avec ce que l'on observe réellement. L'écart surprend presque toujours. Il révèle des dépendances oubliées, dont certaines auraient provoqué une panne au prochain changement de serveur.

🎯 **À retenir** — La microsegmentation passe du « cloisonner par zones » au « cloisonner par flux » : socle du Zero Trust.


## Chapitre 279 — VPN

**Définition.** Tunnel chiffré d'accès distant (rappel du chapitre 55).

**Contre quoi.** Interception sur réseaux non fiables, accès distant non sécurisé.

**Principe.** Chiffrer l'accès distant ; mais exposé et donnant un accès large — d'où MFA, patch, moindre privilège.

Trois gestes améliorent un VPN existant. Exiger une clé d'accès ou un certificat, et non un simple mot de passe. Refuser les appareils inconnus. Donner à chaque groupe les seules applications nécessaires. Ajoutez un quatrième geste, toujours reporté : supprimer les comptes qui ne se sont pas connectés depuis trois mois.

⚠️ **Erreur fréquente** — VPN sans MFA donnant un accès réseau plat.

🎯 **À retenir** — Le VPN protège le transport mais reste une cible : MFA + patch + moindre privilège, et envisager le ZTNA.


## Chapitre 280 — ZTNA

**Définition.** *Zero Trust Network Access* : accès *par application* (et non par réseau), vérifié en continu selon l'identité et le contexte.

**Contre quoi.** Accès réseau trop large (défaut du VPN), lateral movement.

**Principe.** Pas de confiance par localisation ; chaque accès applicatif est réévalué (identité, posture, contexte).

L'utilisateur ne rejoint plus un réseau, il ouvre une application. Celle qu'il n'a pas le droit d'utiliser n'apparaît même pas. Le gain est réel, mais le fournisseur du service devient un passage obligé : s'il est en panne ou compromis, tout s'arrête. Prévoyez un accès de secours pour les administrateurs et lisez attentivement les engagements de disponibilité.

🎯 **À retenir** — Le ZTNA remplace l'accès réseau large du VPN par un accès applicatif minimal et contextuel : mise en œuvre concrète du Zero Trust.


## Chapitre 281 — IAM

**Définition.** Gestion des identités et des accès (rappel des chapitres 57, 219).

**Contre quoi.** Accès non autorisés, élévation, comptes orphelins.

**Principe.** Cycle de vie des identités, moindre privilège, revue d'accès, SSO, gouvernance (IGA).

La partie la plus rentable est aussi la moins technique : relier la gestion des comptes aux ressources humaines. L'arrivée crée les accès, le changement de poste les remplace, le départ les ferme le soir même. Sans ce lien, l'informatique apprend les départs par hasard. Comptez les comptes actifs de personnes parties, et vous aurez une bonne mesure de la situation.

🎯 **À retenir** — L'IAM gouverne le « nouveau périmètre » : moindre privilège et revue d'accès en sont le cœur.


## Chapitre 282 — MFA

**Définition.** Authentification multi-facteur (rappel du chapitre 6).

**Contre quoi.** Vol/devinette d'identifiants (phishing, spraying, stuffing, brute force).

**Principe.** Exiger ≥2 familles de facteurs ; privilégier le **MFA résistant au phishing** (FIDO2/passkeys, number matching) contre le phishing et la MFA fatigue.

Commencez par les administrateurs et la messagerie, puis étendez. Donnez deux clés à chaque personne importante, l'une restant dans un tiroir fermé, afin que la perte de la première ne conduise pas à un dépannage improvisé. Désactivez enfin les anciennes méthodes : tant que le SMS reste accepté en secours, l'attaquant le choisira.

⚠️ **Erreur fréquente** — MFA par simple push (vulnérable à la fatigue) ; pas de protection contre le vol de jeton de session.

🎯 **À retenir** — Le MFA est la parade reine au vol d'identifiants ; la version résistante au phishing est désormais la cible.


## Chapitre 283 — PAM

**Définition.** Gestion des accès privilégiés (rappel du chapitre 20).

**Contre quoi.** Abus/vol de comptes privilégiés, lateral movement vers le Tier 0.

**Principe.** Coffre-fort de secrets, accès just-in-time, rotation, enregistrement de session.

L'enregistrement des sessions rassure et mérite de la transparence. Dites aux administrateurs ce qui est conservé, combien de temps et qui peut le regarder. Ils y gagnent également : lors d'un incident, l'enregistrement prouve ce qu'ils n'ont *pas* fait. Consacrez les premières semaines aux comptes de service, dont les mots de passe n'ont parfois pas changé depuis dix ans.

🎯 **À retenir** — Le PAM supprime les secrets privilégiés permanents : antidote central des attaques d'identité.


## Chapitre 284 — Chiffrement

**Définition.** Protection cryptographique des données au repos, en transit, en usage (rappel du chapitre 68).

**Contre quoi.** Interception (sniffing/MITM), vol de données/supports.

**Principe.** Algorithmes éprouvés, gestion de clés rigoureuse ; protège la donnée même volée.

Demandez toujours : contre qui ? Le chiffrement du disque protège du vol de l'ordinateur éteint. Il ne protège pas d'un programme lancé pendant que la session est ouverte. Le chiffrement du réseau protège du voisin, pas du serveur qui reçoit. Aucun de ces usages n'est inutile, mais chacun répond à un seul danger, et une case « données chiffrées : oui » n'indique pas lequel.

🎯 **À retenir** — Le chiffrement rend la donnée volée inexploitable — si la *gestion des clés* est sérieuse.


## Chapitre 285 — DLP

**Définition.** *Data Loss Prevention* : prévention de la fuite de données sensibles (détection/blocage des exfiltrations).

**Contre quoi.** Exfiltration, fuite involontaire ou malveillante de données.

**Principe.** Identifier les données sensibles (classification — chapitre 34) et contrôler leurs mouvements (mail, web, supports).

Ces outils arrêtent surtout les erreurs, ce qui représente déjà un service considérable. Un message « ce fichier contient 400 numéros de sécurité sociale, voulez-vous vraiment l'envoyer ? » évite un incident sans humilier personne. Un voleur déterminé photographiera l'écran. Commencez donc par avertir, observez pendant un mois, et ne bloquez que ce qui ne fait plus débat.

⚠️ **Erreur fréquente** — DLP sans classification fiable (faux positifs massifs, contournements).

🎯 **À retenir** — Le DLP surveille les mouvements de données sensibles : il dépend d'une bonne classification.


## Chapitre 286 — Sauvegardes

**Définition.** Copies de récupération des données (rappel du chapitre 28).

**Contre quoi.** Ransomware, wiper, panne, erreur, corruption.

**Principe.** Règle 3-2-1, tester la restauration.

Notez trois choses à côté de chaque sauvegarde : la date du dernier essai de restauration, la durée réelle de cet essai et le nom de la personne qui sait le refaire. Si la troisième case contient un seul nom, vous dépendez de ses vacances. Vérifiez également que les services en ligne sont couverts, car l'éditeur protège sa plateforme et non vos erreurs.

🎯 **À retenir** — La sauvegarde testée est la dernière ligne de défense ; non testée, c'est un pari.


## Chapitre 287 — Sauvegardes immuables

**Définition.** Sauvegardes non modifiables/supprimables pendant une période définie (WORM, hors-ligne, air-gap).

**Contre quoi.** Ransomware/wiper qui ciblent justement les sauvegardes.

**Principe.** Garantir qu'au moins une copie résiste au chiffrement/à la suppression par l'attaquant.

« Immuable » doit s'entendre au sens strict : même l'administrateur ne peut pas effacer avant la date prévue. Une option que l'on désactive avec le même compte n'offre aucune protection, puisque l'attaquant possédera ce compte. Séparez les identifiants, idéalement les systèmes, et conservez une copie débranchée. Un vieux support posé dans une armoire a sauvé plus d'une entreprise.

🎯 **À retenir** — L'immutabilité (ou l'air-gap) est ce qui sauve réellement face au ransomware moderne.


## Chapitre 288 — Supervision

**Définition.** Surveillance continue de l'état de sécurité (rappel du chapitre 27).

**Contre quoi.** Détection tardive, angles morts.

**Principe.** Sources + SIEM/EDR/NDR + cas d'usage ; réduire le temps de détection (MTTD).

Un tableau de bord très complet n'intéresse que celui qui l'a construit. Trois indicateurs suffisent pour le quotidien : que protège-t-on réellement, combien de temps faut-il pour réagir, qu'est-ce qui a cessé d'envoyer des journaux ? Le dernier est le plus important. Il détecte la panne de la surveillance elle-même, situation que l'attaquant apprécie particulièrement.

🎯 **À retenir** — On maintient la sécurité par la surveillance continue, pas par des contrôles ponctuels.


## Chapitre 289 — Threat hunting

**Définition.** Recherche *proactive* de menaces non détectées par les alertes automatiques.

**Contre quoi.** Attaquants furtifs (APT, fileless, LotL) passés sous les radars.

**Principe.** Formuler des hypothèses (souvent basées sur des TTP ATT&CK) et chercher activement leurs traces dans la télémétrie.

Le chasseur part d'une hypothèse, pas d'une alerte : « Si quelqu'un utilisait un outil de prise en main à distance non autorisé, où le verrais-je ? » Une demi-journée par mois suffit pour commencer. Ne rien trouver n'est pas un échec, à condition d'en tirer une règle automatique ou de découvrir une source manquante. La chasse suivante partira ainsi un peu plus loin.

🎯 **À retenir** — Le threat hunting cherche ce que les alertes ratent : posture *assume breach* en action.


## Chapitre 290 — Deception et honeypot

**Définition.** Leurres (honeypots, comptes/données pièges) destinés à attirer et détecter les attaquants.

**Contre quoi.** Intrusions furtives, reconnaissance interne, lateral movement.

**Principe.** Un leurre n'a aucune raison légitime d'être touché : toute interaction est un signal *à très faible faux positif*.

Un faux compte « svc_sauvegarde_old », un document « mots de passe 2024 » qui n'ouvre rien, une fausse clé dans un dépôt : ces leurres coûtent une heure et ne produisent presque jamais de fausse alerte. Peu de mesures offrent un tel rapport entre l'effort et le résultat. Prévenez au moins deux personnes de leur existence, sinon un collègue bien intentionné les supprimera.

🎯 **À retenir** — La déception transforme la curiosité de l'attaquant en alerte fiable : peu de bruit, fort signal.


## Chapitre 291 — Sandbox

**Définition.** Environnement isolé pour exécuter/analyser un contenu suspect sans risque pour le système réel.

**Contre quoi.** Malwares, pièces jointes/fichiers piégés.

**Principe.** Détoner le suspect en isolation pour observer son comportement (détection dynamique).

Certains programmes reconnaissent le laboratoire et se tiennent tranquilles. Un verdict « rien d'anormal » signifie donc « rien observé pendant trois minutes, dans ces conditions ». Attention aussi à la confidentialité : un fichier envoyé à un service public d'analyse peut être consulté par d'autres. Un contrat ou un dossier médical ne s'y dépose jamais.

⚠️ **Erreur fréquente** — Oublier que certains malwares détectent la sandbox et restent inertes.

🎯 **À retenir** — La sandbox révèle le comportement d'un fichier en isolation, en complément des signatures.


## Chapitre 292 — Filtrage DNS

**Définition.** Contrôle des résolutions DNS pour bloquer domaines malveillants et détecter abus.

**Contre quoi.** C2, phishing, DNS tunneling, malvertising/SEO poisoning.

**Principe.** Bloquer/journaliser les résolutions vers des domaines malveillants ou anormaux.

La mesure protège tous les appareils à la fois, y compris ceux sur lesquels on ne peut rien installer. Elle s'active souvent en quelques minutes, ce qui la rend précieuse pour une petite structure. Elle devient aveugle lorsque l'appareil interroge un autre service en passant par un canal chiffré. Imposez donc votre propre résolveur et surveillez les machines qui essaient d'en utiliser un autre.

🎯 **À retenir** — Le filtrage DNS coupe de nombreux canaux (C2, phishing) à peu de frais et révèle les abus.


## Chapitre 293 — Sécurité mail

**Définition.** Ensemble des protections de la messagerie (filtrage, sandbox, analyse de liens).

**Contre quoi.** Phishing, malspam, BEC, pièces jointes/liens piégés (Partie 9).

**Principe.** Filtrer, analyser, authentifier l'expéditeur, réécrire/inspecter les liens, bloquer les charges dangereuses.

Offrez un bouton « signaler » et répondez toujours, même par une phrase automatique : « Merci, c'était un message dangereux, nous l'avons retiré chez 32 personnes. » L'employé comprend que son geste a servi et recommencera. Une boîte de signalement qui ne répond jamais se vide en trois mois. Le filtre arrête le nombre, les personnes attrapent l'exception.

🎯 **À retenir** — La messagerie étant le vecteur n°1, sa protection (filtrage + authentification + sensibilisation) est prioritaire.


## Chapitre 294 — SPF, DKIM, DMARC

**Définition.** Mécanismes d'*authentification de l'expéditeur* d'e-mail.

- **SPF** : déclare quels serveurs peuvent envoyer pour un domaine.
- **DKIM** : signe les messages (intégrité + origine).
- **DMARC** : politique combinant SPF/DKIM et reporting (que faire des messages non authentifiés).

**Contre quoi.** Usurpation de domaine (spoofing), phishing/BEC par usurpation directe.

SPF ressemble à une liste de facteurs autorisés, DKIM à un sceau sur l'enveloppe, et DMARC à la consigne donnée au destinataire : que faire d'une lettre sans sceau ? On progresse par étapes, d'abord l'observation, puis la mise en quarantaine, enfin le rejet, en vérifiant à chaque fois que la facturation et la lettre d'information passent encore. Ces trois mesures n'arrêtent pas un domaine qui *ressemble* au vôtre, ni une vraie boîte piratée.

⚠️ **Erreur fréquente** — DMARC en mode permissif (« none ») jamais durci, donc sans effet.

🎯 **À retenir** — SPF+DKIM+DMARC (en mode actif) empêchent l'usurpation directe du domaine : socle anti-phishing/BEC.


## Chapitre 295 — CSP

**Définition.** *Content Security Policy* : politique côté navigateur restreignant les sources de contenu/scripts d'une page web.

**Contre quoi.** XSS (défense en profondeur), injection de contenu (Partie 6).

**Principe.** Limiter ce que le navigateur exécute/charge ; couplée à Trusted Types contre le DOM-XSS.

Cette politique dit au navigateur : « N'exécute que ce qui vient de ces adresses. » Si une instruction étrangère se glisse dans la page, elle reste lettre morte. Un site ancien exige souvent un long nettoyage avant de pouvoir l'appliquer. Le mode « rapport » permet de voir ce qui serait bloqué sans rien casser, et de corriger tranquillement une page après l'autre.

⚠️ **Erreur fréquente** — CSP trop permissive (annule son intérêt).

🎯 **À retenir** — La CSP est une couche anti-XSS côté navigateur, en complément de l'encodage de sortie.


## Chapitre 296 — SAST

**Définition.** *Static Application Security Testing* : analyse du *code source* (sans l'exécuter) à la recherche de vulnérabilités.

**Contre quoi.** Vulnérabilités de code (injection, secrets en dur, etc.) — au plus tôt.

**Principe.** Intégré au développement/CI (« shift left ») ; détecte tôt mais génère des faux positifs.

L'outil lit le code comme un correcteur d'orthographe : vite, sans comprendre l'histoire. Il signale beaucoup, et une équipe découragée finit par tout ignorer. Activez peu de règles, choisies pour leur fiabilité, et n'exigez de corriger que le code nouveau. La dette ancienne se traite à part, à un rythme supportable.

🎯 **À retenir** — Le SAST trouve les failles dans le code, tôt : à intégrer en CI, avec tri des faux positifs.


## Chapitre 297 — DAST

**Définition.** *Dynamic Application Security Testing* : test de l'application *en exécution* (boîte noire), comme un attaquant.

**Contre quoi.** Vulnérabilités observables au runtime (injection, configuration, auth).

**Principe.** Complète le SAST en testant le comportement réel ; ne voit pas le code mais les effets.

L'outil frappe à la porte de l'application en marche et observe ses réactions. Il découvre ainsi des erreurs de configuration invisibles dans le code. Il ne sait pas ce qu'il devrait trouver interdit : une facture lue par le mauvais client lui paraît parfaite. Fournissez-lui des comptes de test et lancez-le dans un environnement séparé, car il remplit les formulaires avec beaucoup d'enthousiasme.

🎯 **À retenir** — Le DAST teste l'application qui tourne : complémentaire du SAST (code) pour une couverture large.


## Chapitre 298 — IAST

**Définition.** *Interactive Application Security Testing* : analyse depuis *l'intérieur* de l'application en cours d'exécution (instrumentation).

**Contre quoi.** Vulnérabilités runtime, avec plus de précision (moins de faux positifs).

**Principe.** Combine vision interne (comme SAST) et exécution réelle (comme DAST), pendant les tests.

Un observateur est placé à l'intérieur de l'application pendant que d'autres la testent. Il voit à la fois la demande et la ligne de code qui y répond, ce qui réduit les fausses alertes. Sa valeur dépend entièrement des essais : une fonction que personne n'exécute reste invisible. Il convient donc aux équipes qui disposent déjà de bons tests automatiques.

🎯 **À retenir** — L'IAST marie code et runtime pour une détection précise pendant les tests.


## Chapitre 299 — SCA

**Définition.** *Software Composition Analysis* : analyse des *dépendances tierces* (rappel des chapitres 71, 240).

**Contre quoi.** Dépendances vulnérables, paquets malveillants, problèmes de licence.

**Principe.** Inventorier (SBOM) et confronter les dépendances aux vulnérabilités connues ; surveiller les mises à jour.

Une alerte sur un composant ne signifie pas que votre application est vulnérable. Elle peut contenir la bibliothèque sans jamais appeler la fonction en cause. Traitez d'abord ce qui est exposé et exploité, et regroupez le reste dans une mise à jour régulière. Une petite mise à jour chaque semaine fatigue moins qu'un grand rattrapage tous les deux ans.

🎯 **À retenir** — Le SCA surveille ce qu'on importe : indispensable, le code moderne étant surtout fait de dépendances.


## Chapitre 300 — Secrets scanning

**Définition.** Détection automatisée de secrets exposés (dans le code, l'historique, les images, les journaux).

**Contre quoi.** Exposition de secrets (chapitres 77, 221, 222).

**Principe.** Scanner en continu (pré-commit, CI, dépôts) pour détecter et révoquer/roter rapidement.

Le contrôle le plus utile intervient avant l'enregistrement, sur l'ordinateur du développeur, parce que le secret n'est alors encore parti nulle part. Un second contrôle sur le serveur rattrape les oublis. Prévoyez enfin la procédure : lorsqu'une clé est trouvée, qui la révoque, en combien de temps, et comment sait-on si elle a servi ?

🎯 **À retenir** — Le secrets scanning attrape les fuites de secrets avant (ou dès) qu'elles surviennent : à coupler au coffre-fort.


## Chapitre 301 — Pentest

**Définition.** *Test d'intrusion* : évaluation offensive *autorisée et encadrée*, simulant un attaquant pour révéler des failles exploitables.

**Contre quoi.** Failles réelles, validation de l'efficacité défensive.

**Principe.** Périmètre et règles définis ; produit un rapport de vulnérabilités priorisées. Photographie à un instant T.

Un test d'intrusion répond à la question qu'on lui pose. « Testez notre site » produit une liste de failles. « Pouvez-vous atteindre la paie depuis la salle de réunion ? » produit une histoire que la direction n'oubliera pas. Dans les deux cas, l'autorisation écrite, le périmètre et les contacts d'urgence se signent avant. Réservez du temps pour la vérification des corrections, trop souvent oubliée dans le devis.

⚠️ **Erreur fréquente** — Confondre pentest (exploitation manuelle ciblée) et scan de vulnérabilités (automatisé, large).

🎯 **À retenir** — Le pentest révèle l'exploitable réel à un instant T, dans un cadre autorisé strict.


## Chapitre 302 — Bug bounty

**Définition.** Programme rémunérant des chercheurs externes qui signalent des vulnérabilités, dans un cadre défini.

**Contre quoi.** Failles non détectées en interne, en continu et à grande échelle.

**Principe.** Mobiliser une communauté de chercheurs (vs un test ponctuel) avec des règles (scope, divulgation responsable) et des récompenses.

Des dizaines de regards différents trouvent ce qu'une équipe habituée ne voit plus. Mais il faut pouvoir répondre et corriger ; un chercheur sans nouvelles pendant trois mois finira par publier. Avant de promettre de l'argent, ouvrez simplement une adresse de contact et publiez vos règles. Vous découvrirez ainsi, à peu de frais, si votre organisation sait traiter dix signalements.

🎯 **À retenir** — Le bug bounty étend la recherche de failles dans le temps et en diversité, en complément du pentest.


## Chapitre 303 — Purple teaming

**Définition.** Collaboration entre équipe offensive (red) et défensive (blue) pour *améliorer la détection/réponse*.

**Contre quoi.** Angles morts de détection, lacunes de réponse.

**Principe.** Le red rejoue des TTP (ATT&CK) pendant que le blue mesure ce qu'il détecte et améliore en boucle.

L'attaquant annonce ce qu'il fait, le défenseur regarde ce qu'il voit, et tous deux corrigent aussitôt. Ce travail commun remplace avantageusement un rapport lu six semaines plus tard. Une demi-journée sur une seule technique permet souvent de créer deux détections, de réparer une source muette et de rapprocher deux équipes qui se parlaient peu.

🎯 **À retenir** — Le purple teaming transforme l'attaque simulée en amélioration mesurable de la défense.


## Chapitre 304 — Tabletop exercise

**Définition.** Exercice de crise *sur table* (simulation discutée d'un scénario), sans impact réel sur les systèmes.

**Contre quoi.** Impréparation organisationnelle à la crise (chapitre 39).

**Principe.** Faire répéter décisions, rôles, communication et coordination à froid, pour révéler les lacunes avant le jour J.

L'exercice ne demande ni logiciel ni budget. Un animateur lit un scénario, et ajoute une mauvaise nouvelle toutes les vingt minutes. Choisissez une situation plausible, un vendredi à 17 heures, avec le responsable en congé. Arrêtez-vous dès que quelqu'un dit « normalement, on devrait » : cet adverbe annonce une procédure que personne n'a jamais essayée.

🎯 **À retenir** — Le tabletop entraîne l'organisation à la crise sans risque : la crise se répète avant d'arriver.


## Chapitre 305 — Sensibilisation

**Définition.** Programme d'élévation de la vigilance humaine (rappel du chapitre 37).

**Contre quoi.** Ingénierie sociale, phishing, erreurs humaines (Partie 9).

**Principe.** Formations, simulations, culture du signalement *sans punition* ; transformer l'humain en capteur.

Adaptez le contenu à la personne. La comptable a besoin d'une règle sur les changements de compte bancaire, le développeur d'une habitude pour ses clés, l'accueil d'une phrase pour les visiteurs. Un même diaporama pour tous n'aide véritablement personne. Et montrez aussi comment se protéger chez soi : c'est la partie que l'on écoute le plus volontiers, et dont l'entreprise profite également.

🎯 **À retenir** — La sensibilisation est un contrôle de sécurité à part entière, au rendement élevé : l'humain formé devient une ligne de détection.

---

> Parties 13 et 14 · Synthèse transversale et cas d’investigation · Annexes A à J
>
> Après avoir *compris, classé, relié, défendu et répondu*, la partie 13 apprend à **raisonner** : transformer la taxonomie en méthode de pensée. Les annexes sont des outils de référence à garder sous la main.

---
