---
title: Partie 11 — Détection, SOC et réponse à incident
source: Cyber/11 Concepts/Cartes & familles/Taxonomie de la cybersécurité.md
note: Taxonomie de la cybersécurité
up:
- - Taxonomie de la cybersécurité
  - index.md
---

> Le SOC (Security Operations Center) et la réponse à incident incarnent la posture *assume breach* : puisque la prévention échouera un jour, il faut *voir* (détection) et *agir* (réponse). On suit ici le cycle de vie d'un incident, du signal brut au retour d'expérience. Cadre de référence : NIST CSF *Detect / Respond / Recover*, et le cycle de réponse à incident (préparation, détection/analyse, confinement/éradication/rétablissement, post-incident).


## Chapitre 245 — Événement, alerte, incident

**Définition.** Trois niveaux d'objets du SOC, à ne pas confondre.

- **Événement** : tout fait journalisé (une connexion, une requête). Neutre, massif.
- **Alerte** : un événement (ou une corrélation) jugé *suspect* par une règle, un modèle ou une personne, qui mérite examen.
- **Incident** : une atteinte à la sécurité *confirmée*, ou assez probable pour déclencher la réponse. Une alerte la révèle souvent ; un utilisateur ou un tiers peuvent aussi la signaler.

**Principe.** Le SOC filtre un déluge d'événements → quelques alertes → encore moins d'incidents réels. La qualité du filtrage (réduire le bruit sans rater le signal) est l'enjeu central.

Un aéroport enregistre chaque passage de porte, sans exception : ce sont les événements. Une porte de service ouverte à 4 heures déclenche une alerte. Le gardien va voir et trouve l'équipe de nettoyage : l'alerte se ferme. Une autre fois, il découvre un cadenas coupé, et c'est un incident. Le gardien a fait le même trajet dans les deux cas. Son travail n'était donc pas inutile la première fois ; il a transformé un doute en certitude.

🧭 **Taxonomie** — Pipeline : événements (logs) → alertes (détection) → incidents (qualification) → réponse.

🎯 **À retenir** — Tout incident est un événement, mais l'immense majorité des événements ne sont pas des incidents. Le travail du SOC est ce tri.


## Chapitre 246 — Faux positif, vrai positif, faux négatif

**Définition.** Vocabulaire de la qualité de détection.

- **Vrai positif** : une alerte correspondant à une vraie menace (bonne détection).
- **Faux positif** : une alerte déclenchée à tort (bruit) — coûte du temps d'analyse.
- **Faux négatif** : une menace réelle *non* détectée (le plus dangereux) — angle mort.
- **Vrai négatif** : absence d'alerte sur une activité légitime (normal).

**Principe.** Il y a un arbitrage : durcir la détection réduit les faux négatifs mais augmente les faux positifs (et la fatigue d'alerte), et inversement. L'objectif est de maximiser les vrais positifs tout en maîtrisant le bruit.

Une détection qui se trompe neuf fois sur dix peut être excellente si elle ne sonne qu'une fois par mois et surveille le contrôleur de domaine. La même proportion devient insupportable avec deux cents alertes par jour. Regardez donc aussi le temps nécessaire pour trancher. Une fausse alerte écartée en trente secondes ne coûte presque rien ; celle qui demande une heure d'enquête use l'équipe.

⚠️ **Erreur fréquente** — Trop d'alertes (faux positifs) noient les analystes et masquent les vraies menaces (fatigue d'alerte). Le réglage fin (tuning) est continu.

🎯 **À retenir** — Le faux négatif est le plus dangereux (menace ratée) ; le faux positif use les équipes. Le réglage des détections arbitre constamment entre les deux.


## Chapitre 247 — IOC, IOA, TTP

**Définition.** Trois niveaux d'indicateurs de menace, par ordre de valeur croissante.

- **IOC (Indicator of Compromise)** : trace technique d'une compromission (adresse, condensat de fichier, domaine malveillant). Concret mais *éphémère* (l'attaquant change facilement).
- **IOA (Indicator of Attack)** : signe d'un *comportement* d'attaque en cours (séquence d'actions), indépendant des artefacts précis.
- **TTP (Tactics, Techniques, Procedures)** : les *méthodes* de l'attaquant (le « comment » durable), formalisées par MITRE ATT&CK. Le plus stable et le plus précieux.

**Principe : la « pyramide de la douleur ».** Bloquer un IOC gêne peu l'attaquant (il le change) ; détecter ses TTP l'oblige à changer ses méthodes — bien plus coûteux pour lui.

Un voleur change de veste entre deux magasins : la veste est l'IOC. Il change moins facilement sa manière d'attendre que la vendeuse tourne le dos. Les indicateurs techniques gardent toutefois une grande utilité pour regarder en arrière. Quand on apprend une adresse malveillante, on cherche si elle apparaît dans les journaux des six derniers mois. La réponse prend quelques minutes et peut révéler une intrusion oubliée.

🧭 **Taxonomie** — IOC (artefact) < IOA (comportement) < TTP (méthode). La détection mûre vise les TTP (ATT&CK).

🎯 **À retenir** — Détecter au niveau TTP (comportements/méthodes) fait bien plus mal à l'attaquant que bloquer des IOC volatils.


## Chapitre 248 — Log source

**Définition.** Toute origine de journaux alimentant la détection (postes, serveurs, réseau, applications, cloud, identité, EDR).

**Principe.** La détection ne vaut que par ses *sources* : sans les bons journaux (authentification, processus, réseau, cloud), des pans entiers d'attaque restent invisibles. Le choix et la couverture des sources déterminent ce que le SOC peut voir. Notions : complétude, fiabilité, horodatage synchronisé, centralisation.

Toutes les sources n'ont pas la même valeur. Si vous devez n'en choisir que quatre, prenez les connexions, les postes et serveurs, la résolution de noms et le journal d'audit du cloud. Vérifiez chaque semaine qu'elles arrivent encore : une source qui se tait ne provoque aucune alerte par défaut, et ce silence ressemble à s'y méprendre à une période calme.

🧭 **Taxonomie** — Matière première de la Partie 11 ; relie journalisation (chapitre 26) et logging insuffisant (chapitre 78).

🎯 **À retenir** — Pas de bonne source, pas de détection : la couverture des log sources est le socle du SOC.


## Chapitre 249 — SIEM

**Définition.** *Security Information and Event Management* : plateforme centralisant les journaux, les corrélant et générant des alertes.

**Principe.** Le SIEM agrège les sources, normalise, corrèle (relier des événements épars en un scénario), applique des règles de détection, et sert de base à l'investigation et au reporting. C'est le « cerveau » de corrélation du SOC.

La corrélation donne sa valeur à l'outil. Une connexion réussie à l'étranger est banale en été. Une règle de transfert créée dans une boîte aux lettres l'est aussi. Les deux dans la même demi-heure, pour la même personne, racontent une histoire. Écrivez dix règles de cette sorte, adaptées à votre maison, avant de brancher la cinquantième source de données.

🧭 **Taxonomie** — Cœur de la détection centralisée ; consomme les log sources, alimente le triage et l'investigation.

⚠️ **Erreur fréquente** — Déployer un SIEM sans sources pertinentes ni règles ajustées : un coûteux entrepôt de logs qui ne détecte rien.

🎯 **À retenir** — Le SIEM corrèle les sources pour transformer des événements épars en alertes exploitables — à condition d'être bien alimenté et réglé.


## Chapitre 250 — EDR

**Définition.** *Endpoint Detection and Response* : agent sur les postes/serveurs qui détecte les comportements malveillants et permet d'y répondre (isolation, investigation).

**Principe.** Au-delà de l'antivirus (signatures), l'EDR observe le *comportement* (processus, mémoire, actions) — clé contre le fileless, les LOLBins et les TTP. Il permet aussi des actions de réponse (isoler une machine, tuer un processus) et fournit la télémétrie pour l'investigation.

L'EDR ne remplace pas une personne qui le regarde. Les attaquants agissent volontiers la nuit et le week-end, parce que l'alerte attendra lundi. Si vous n'avez pas d'équipe, achetez le service de surveillance avec l'outil. Vérifiez aussi où il n'est *pas* installé : le serveur ancien, l'appareil de mesure et le poste du prestataire forment la liste des endroits où l'intrus sera tranquille.

🧭 **Taxonomie** — Détection/réponse au niveau hôte ; complément du SIEM (vue centrale) et du NDR (vue réseau). Brique du XDR (corrélation multi-domaines).

🎯 **À retenir** — L'EDR voit le comportement sur l'hôte (pas seulement les fichiers) : indispensable contre les attaques furtives modernes.


## Chapitre 251 — NDR

**Définition.** *Network Detection and Response* : détection des menaces par l'analyse du *trafic réseau*.

**Principe.** Le NDR observe les flux (y compris est-ouest, internes) pour repérer scans, mouvement latéral, C2, exfiltration, tunneling — souvent invisibles côté hôte. Il complète l'EDR (qui peut être absent de certains équipements : IoT, OT).

Le chiffrement empêche de lire le contenu, mais pas de voir la conversation. Qui parle à qui, combien de temps, à quel rythme et dans quel sens va le volume : ces éléments suffisent souvent. Un serveur qui reçoit d'habitude et se met à envoyer mérite une question. L'observation du réseau est aussi la seule possible pour un automate ou une imprimante, sur lesquels rien ne peut être installé.

🧭 **Taxonomie** — Détection au niveau réseau ; complément de l'EDR (hôte) et du SIEM (central). Particulièrement utile contre la Partie 7.

🎯 **À retenir** — Le NDR voit ce qui circule, y compris là où il n'y a pas d'agent (IoT/OT) : essentiel pour repérer mouvement latéral et exfiltration.


## Chapitre 252 — SOAR

**Définition.** *Security Orchestration, Automation and Response* : plateforme automatisant et orchestrant les tâches de réponse (playbooks).

**Principe.** Le SOAR enchaîne automatiquement des actions répétitives (enrichir une alerte, isoler une machine, bloquer un indicateur) selon des playbooks, réduisant le temps de réponse et la charge des analystes. Il orchestre les outils entre eux.

Automatisez d'abord la collecte d'informations, pas la décision. Lorsque l'analyste ouvre l'alerte, le propriétaire de la machine, ses connexions récentes et la réputation de l'adresse sont déjà affichés. On gagne dix minutes par alerte sans prendre aucun risque. Les actions automatiques viennent ensuite, en commençant par celles qui se défont d'un clic, comme isoler un poste ordinaire.

🧭 **Taxonomie** — Couche d'automatisation au-dessus du SIEM/EDR/NDR ; accélère le cycle détection→réponse.

⚠️ **Erreur fréquente** — Automatiser des réponses agressives sans garde-fous (risque d'auto-déni de service).

🎯 **À retenir** — Le SOAR automatise et orchestre la réponse : il démultiplie les analystes, à condition de playbooks sûrs et testés.


## Chapitre 253 — Cas d'usage SOC

**Définition.** Un *use case* est un scénario de menace concret que le SOC s'organise pour détecter (par ex. « tentative de password spraying », « exfiltration via DNS »).

**Principe.** On ne détecte pas « tout » : on définit des cas d'usage prioritaires (selon les menaces et les actifs), pour lesquels on identifie les sources, écrit les règles, et prépare la réponse. Les cas d'usage relient menace → détection → réaction. On les cartographie souvent sur ATT&CK pour mesurer la couverture.

Un cas d'usage commence par une phrase que la direction comprend : « Nous voulons savoir dans l'heure si quelqu'un copie le fichier des clients. » Le reste en découle : où est ce fichier, qui l'ouvre normalement, quelle trace laisse une copie, qui appelle-t-on ? S'il manque une réponse, on a trouvé une lacune avant l'attaquant. Dix cas de cette qualité constituent déjà un bon programme.

🧭 **Taxonomie** — Unité de pilotage de la détection ; relie CTI (menaces), log sources, règles et playbooks.

🎯 **À retenir** — Le cas d'usage structure la détection autour de menaces concrètes : il évite le « tout détecter » illusoire et mesure la couverture.


## Chapitre 254 — Règle de détection

**Définition.** Logique (signature, corrélation, modèle) qui transforme des événements en alerte lorsqu'un schéma suspect apparaît.

**Principe.** Les règles vont de la signature simple (un indicateur connu) à la corrélation comportementale (séquence d'actions) et à l'analyse statistique/ML (anomalies). Elles doivent être *ajustées* (réduire faux positifs/négatifs) et *maintenues* (les menaces évoluent). Des formats partagés (par ex. règles ouvertes type Sigma/Yara) facilitent la mutualisation.

Testez vos règles comme on teste une alarme incendie, en appuyant sur le bouton. Reproduisez l'action, dans un environnement prévu pour cela, et chronométrez l'arrivée de l'alerte. Une règle peut cesser de fonctionner après une simple mise à jour du format des journaux, et rien ne l'indique. Inscrivez donc la date du dernier essai réussi à côté de chacune.

🧭 **Taxonomie** — Brique opérationnelle du cas d'usage ; vise idéalement le niveau TTP (chapitre 247).

🎯 **À retenir** — Une bonne règle détecte le comportement, pas seulement l'artefact, et se règle/maintient en continu.


## Chapitre 255 — Triage

**Définition.** Première étape de traitement d'une alerte : évaluer rapidement sa gravité et sa probabilité pour décider de la suite.

**Principe.** Face au volume d'alertes, le triage priorise : écarter le bruit évident, escalader le sérieux, enrichir (contexte, IOC, actif concerné). C'est le filtre d'entrée du processus de réponse.

Aux urgences, l'infirmière d'accueil ne soigne pas ; elle décide qui passe d'abord. Trois questions l'aident ici aussi : la machine est-elle importante, le compte est-il puissant, l'action est-elle encore en cours ? Une alerte modeste sur un contrôleur de domaine passe avant une alerte rouge sur un poste de démonstration. Fixez une durée maximale : au bout de quinze minutes sans réponse, on transmet.

🧭 **Taxonomie** — Première étape du cycle de réponse ; précède la qualification (chapitre 256).

🎯 **À retenir** — Le triage trie vite pour concentrer l'effort sur ce qui compte : il protège les analystes de la noyade.


## Chapitre 256 — Qualification

**Définition.** Analyse approfondie d'une alerte triée pour confirmer (ou infirmer) qu'il s'agit d'un incident, et en déterminer la nature/portée.

**Principe.** On rassemble le contexte (sources, télémétrie, IOC/IOA), on reconstitue ce qui se passe, et on décide : faux positif (clôture) ou incident (escalade et réponse). La qualification détermine la gravité et le périmètre initial.

La tentation est de prouver son intuition. Faites plutôt l'effort inverse, et cherchez ce qui la contredirait. Si cette connexion était normale, que devrais-je voir ? Un voyage annoncé, le même appareil, une journée de travail habituelle. L'appel à la personne concernée règle souvent la question en une minute ; il doit passer par le téléphone, puisque sa messagerie est peut-être lue par quelqu'un d'autre.

🧭 **Taxonomie** — Transforme une alerte en incident qualifié ; précède l'escalade et le confinement.

🎯 **À retenir** — La qualification confirme la réalité et la portée de la menace : c'est la bascule alerte → incident.


## Chapitre 257 — Escalade

**Définition.** Transmission d'un incident qualifié au niveau/équipe approprié (analystes seniors, réponse à incident, gestion de crise) selon sa gravité.

**Principe.** Tout incident n'exige pas la même réponse ; l'escalade aiguille vers les bonnes compétences et déclenche, si besoin, la cellule de crise (chapitre 39). Des critères clairs (gravité, périmètre, impact) évitent les hésitations sous pression.

Une bonne transmission tient en cinq lignes : ce que l'on a vu, depuis quand, ce que l'on a déjà fait, ce que l'on ignore et ce que l'on demande. Elle évite au collègue de recommencer l'enquête. Et mieux vaut réveiller quelqu'un pour rien. Si la personne d'astreinte soupire à chaque appel, plus personne n'appellera la nuit où il le faudra.

![Salle de supervision avec plusieurs postes à deux écrans et un mur d'images](../../../assets/taxonomie-de-la-cybersecurite-salle-supervision.webp)

*Une salle de supervision réseau, à l'université d'Indianapolis. Un SOC lui ressemble : le mur d'images impressionne les visiteurs, le travail se fait sur les écrans de bureau. Photo : Alan Levine, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:NOC-IUPUI.jpg), CC BY 2.0, recadrée.*

🧭 **Taxonomie** — Charnière entre détection (niveaux SOC) et réponse/gestion de crise.

🎯 **À retenir** — L'escalade met le bon niveau d'expertise sur le bon incident, au bon moment : des critères définis à froid l'objectivent.


## Chapitre 258 — Investigation

**Définition.** Analyse détaillée d'un incident pour comprendre *ce qui s'est passé* : vecteur d'entrée, actions, portée, persistance, données touchées.

**Principe.** L'investigation reconstitue le scénario d'attaque (souvent via ATT&CK), identifie tous les systèmes/compte touchés et les mécanismes de persistance — préalable indispensable à un confinement et une éradication *complets*. Elle s'appuie sur la télémétrie (EDR/NDR/SIEM) et le forensic (chapitre 263).

Tenez un carnet dès la première minute : l'heure, l'action, la raison. Dans deux semaines, on ne se souviendra plus de l'ordre. Séparez les faits des suppositions, par exemple avec deux colonnes. Et devant chaque découverte, posez les deux mêmes questions : qu'est-ce qui l'a rendue possible, et qu'a-t-elle permis ensuite ? Elles font avancer l'enquête dans les deux directions.

⚠️ **Erreur fréquente** — Réagir avant d'avoir compris la portée : on confine un symptôme en laissant des accès cachés.

🧭 **Taxonomie** — Sous-tend confinement, éradication et rétablissement ; alimente le post-mortem.

🎯 **À retenir** — Comprendre toute la portée *avant* d'agir évite une éradication incomplète et un retour de l'attaquant.


## Chapitre 259 — Containment (confinement)

**Définition.** Mesures pour *limiter la propagation* et l'impact d'un incident, sans nécessairement tout éradiquer immédiatement.

**Principe.** On isole les systèmes/comptes compromis (déconnexion réseau, désactivation de comptes, blocage de flux) pour stopper l'hémorragie. Confinement *court terme* (urgence) puis *long terme* (stabilisation). À équilibrer avec la préservation des preuves (forensic) et la continuité d'activité.

Le dilemme est réel. Couper tout de suite limite les dégâts et prévient l'intrus. Attendre permet de comprendre et laisse du temps au voleur. Un critère aide à choisir : la destruction ou la fuite est-elle en cours ? Si oui, on coupe sans discuter. Sinon, quelques heures d'observation préparée permettent de fermer toutes les portes en même temps.

```mermaid
flowchart TB
    A["Intrusion confirmée"] --> B{"Destruction ou fuite<br/>en cours ?"}
    B -->|oui| C["Couper immédiatement<br/>puis préserver les preuves"]
    B -->|non| D["Observer quelques heures<br/>dresser la liste des accès de l'intrus"]
    D --> E["Fermer tous les accès<br/>en même temps"]
    C --> F["Chercher ce que la coupure<br/>n'a pas arrêté"]
    E --> F
```


⚠️ **Erreur fréquente** — Confiner brutalement en détruisant les preuves, ou alerter l'attaquant trop tôt (qui accélère/détruit).

🧭 **Taxonomie** — Étape *Respond* ; précède l'éradication.

🎯 **À retenir** — Le confinement arrête la propagation ; il s'équilibre avec la préservation des preuves et la continuité.


## Chapitre 260 — Eradication

**Définition.** Suppression *complète* de la présence de l'attaquant : malwares, comptes/portes dérobées, mécanismes de persistance.

**Principe.** Sur la base d'une investigation complète, on élimine *tout* (pas seulement la charge visible) : backdoors, comptes créés, tâches, implants, secrets compromis (rotation, dont krbtgt si AD). Une éradication partielle = retour de l'attaquant.

Fermez tout le même jour, dans un ordre écrit. Si l'on supprime la porte dérobée le lundi et le compte volé le jeudi, l'intrus aura trois jours pour en créer une autre. Reconstruire une machine est presque toujours plus rapide que de prouver qu'elle est propre. L'argument « nous n'avons rien trouvé » mesure l'effort de recherche, pas l'état de la machine.

⚠️ **Erreur fréquente** — Nettoyer le malware visible en laissant des accès de persistance (backdoor, shadow credentials, golden ticket).

🧭 **Taxonomie** — Étape *Respond* ; suit le confinement, précède le rétablissement.

🎯 **À retenir** — L'éradication doit être *exhaustive* (toute la persistance) sous peine de réinfection : d'où l'importance de l'investigation préalable.


## Chapitre 261 — Recovery (rétablissement)

**Définition.** Remise en service sécurisée des systèmes et données après éradication.

**Principe.** On restaure (sauvegardes saines), on durcit (corriger ce qui a permis l'intrusion), on surveille étroitement (l'attaquant peut tenter de revenir), et on rétablit progressivement l'activité. La restauration s'appuie sur des sauvegardes *vérifiées* (chapitre 28).

Tout le monde veut redémarrer, et l'ordre fait l'objet d'une négociation. Il faut l'avoir décidé avant : l'annuaire, puis les sauvegardes, puis les services dont dépendent les autres, et enfin les applications. La messagerie, réclamée la première, n'est pas toujours la plus urgente. Pendant les semaines suivantes, gardez une surveillance renforcée : les attaquants reviennent volontiers dans une maison qu'ils connaissent.

⚠️ **Erreur fréquente** — Restaurer à partir d'une sauvegarde elle-même compromise, ou rétablir sans corriger la faille initiale (réintrusion immédiate).

🧭 **Taxonomie** — Étape *Recover* ; relie sauvegarde/PRA (chapitres 28, 267).

🎯 **À retenir** — Le rétablissement remet en service *sainement* : sauvegardes vérifiées, correction de la cause, surveillance renforcée.


## Chapitre 262 — Lessons learned

**Définition.** Analyse rétrospective d'un incident pour en tirer des améliorations durables (techniques, processus, organisation).

**Principe.** Sans retour d'expérience, les mêmes incidents se répètent. On documente ce qui s'est passé, ce qui a bien/mal fonctionné, et on en tire des actions concrètes (nouvelles détections, correctifs, procédures, formation). C'est le moteur d'amélioration continue du SOC.

Trois actions réalisées valent mieux que vingt recommandations. Donnez à chacune un responsable et une date, puis reparlez-en un mois plus tard. Demandez également ce qui a bien fonctionné, car on oublie de le protéger : si l'enquête a réussi grâce à un journal conservé par hasard, il faut décider de le conserver désormais volontairement.

🧭 **Taxonomie** — Étape post-incident ; relie au post-mortem (chapitre 269) et boucle vers la préparation.

🎯 **À retenir** — Un incident non analysé est un incident à moitié subi : les lessons learned transforment la douleur en progrès.


## Chapitre 263 — Forensic

**Définition.** *Investigation numérique légale* : collecte, préservation et analyse rigoureuses de preuves numériques, exploitables y compris en justice.

**Principe.** Le forensic reconstitue les faits à partir d'artefacts (disques, mémoire, journaux) en garantissant l'*intégrité* et la *traçabilité* des preuves (chaîne de conservation — chapitre 265). Il sert l'investigation, l'attribution, et d'éventuelles suites légales/réglementaires.

L'intervention la plus fréquente est malheureusement celle qui efface les preuves : redémarrer, nettoyer, réinstaller. Personne ne le fait par malveillance. Affichez donc une consigne unique près des équipes de support : débrancher le réseau, laisser allumé, appeler. Même sans intention de porter plainte, ces éléments serviront à répondre à l'assureur, aux clients et à l'autorité.

🧭 **Taxonomie** — Appui de l'investigation (chapitre 258) ; exige rigueur de preuve (chapitres 264–265).

🎯 **À retenir** — Le forensic produit des preuves fiables et défendables : il impose rigueur et préservation de l'intégrité.


## Chapitre 264 — Timeline

**Définition.** Reconstitution chronologique des événements d'un incident (qui, quoi, quand, dans quel ordre).

**Principe.** La timeline relie les artefacts épars en un *récit* cohérent de l'attaque, du point d'entrée à l'impact. Elle exige des horodatages fiables et synchronisés (sinon les corrélations sont fausses). C'est l'épine dorsale de l'investigation et du forensic.

Les fuseaux horaires sont le piège classique. Le serveur parle en temps universel, le poste en heure de Paris, et le service cloud en heure américaine. Convertissez tout dans un seul format dès l'import, et notez-le en tête du document. Une chronologie juste montre souvent que la « première alerte » était en réalité la quinzième étape, et que l'histoire a commencé un mois plus tôt.

⚠️ **Erreur fréquente** — Horloges non synchronisées entre sources, rendant la chronologie incohérente.

🧭 **Taxonomie** — Outil central de l'investigation/forensic ; dépend de la qualité des log sources (horodatage).

🎯 **À retenir** — La timeline raconte l'attaque dans l'ordre : sans horodatage fiable et synchronisé, elle s'effondre.


## Chapitre 265 — Chaîne de conservation (chain of custody)

**Définition.** Traçabilité documentée de chaque preuve numérique : qui l'a collectée, manipulée, transférée, quand et comment.

**Principe.** Pour qu'une preuve soit recevable et crédible, on doit prouver qu'elle n'a pas été altérée depuis sa collecte. La chaîne de conservation documente chaque manipulation et garantit l'intégrité (empreintes, copies de travail, originaux préservés).

Une feuille simple suffit : numéro, description, empreinte du fichier, date, nom et signature à chaque changement de mains. L'empreinte joue le rôle d'un sceau, puisqu'un seul bit modifié la rend différente. Travaillez toujours sur une copie. Même si l'affaire n'ira jamais devant un juge, cette habitude vous permettra d'affirmer sans trembler que le fichier n'a pas changé.

🧭 **Taxonomie** — Exigence du forensic (chapitre 263) ; condition de la valeur probante.

🎯 **À retenir** — Sans chaîne de conservation, une preuve perd sa valeur : documenter chaque manipulation est impératif.


## Chapitre 266 — Gestion de crise

**Définition.** Pilotage organisationnel d'un incident majeur (rappel du chapitre 39, côté opérationnel du SOC/IR).

**Principe.** Quand l'incident dépasse le SOC, la cellule de crise coordonne décisions, communication, continuité et aspects juridiques/réglementaires, sous pression. Elle s'appuie sur des rôles, des procédures et des canaux *préparés à froid* (et hors du SI potentiellement compromis).

Pendant une crise, les techniciens savent des choses qu'ils n'ont pas le temps de dire, et la direction pose des questions auxquelles personne ne peut encore répondre. Un point toutes les quatre heures, à horaire fixe, apaise les deux. Entre-temps, une seule personne reçoit les questions. Les équipes qui réparent ne devraient jamais tenir elles-mêmes le téléphone.

🧭 **Taxonomie** — Niveau de pilotage au-dessus de la réponse technique ; relie PRA/PCA (chapitre 267) et communication (chapitre 268).

🎯 **À retenir** — La gestion de crise coordonne au-delà de la technique : préparée à l'avance, elle évite l'improvisation sous pression.


## Chapitre 267 — PRA / PCA

**Définition.**

- **PCA (Plan de Continuité d'Activité)** : maintenir les activités essentielles *pendant* la crise (avec des moyens dégradés/alternatifs).
- **PRA (Plan de Reprise d'Activité)** : *rétablir* les systèmes après le sinistre, dans des délais et avec des pertes de données maîtrisés.

**Notions clés.** **RTO** (durée de reprise visée) et **RPO** (perte de données acceptable) dimensionnent le dispositif. Le PRA repose sur des sauvegardes vérifiées (chapitre 28) et doit être *testé* régulièrement.

Demandez à un métier combien de temps il peut s'arrêter, et il répondra « pas du tout ». Demandez-lui ce qu'il ferait lundi matin sans ordinateur, et la conversation devient sérieuse. Certains retrouveront un carnet et tiendront trois jours. D'autres découvriront qu'ils ne connaissent même pas la liste de leurs clients. Le plan de continuité se construit avec ces réponses, et il se teste une fois par an avec les vrais utilisateurs.

⚠️ **Erreur fréquente** — PRA jamais testé, RTO/RPO théoriques irréalistes le jour J.

🧭 **Taxonomie** — Résilience (chapitre 28) au niveau organisationnel ; pilier de la fonction *Recover*.

🎯 **À retenir** — PCA = tenir pendant ; PRA = se relever après. Tous deux doivent être chiffrés (RTO/RPO) et *testés*.


## Chapitre 268 — Communication de crise

**Définition.** Gestion des messages (internes, clients, partenaires, autorités, public) pendant et après un incident majeur.

**Principe.** Une mauvaise communication aggrave une crise (panique, perte de confiance, sanctions). Il faut des messages préparés, des porte-parole désignés, le respect des obligations de notification (réglementaires : violations de données, etc.), et une coordination avec le juridique. La transparence maîtrisée préserve la confiance.

Le premier message part souvent avant que l'on sache grand-chose. Il peut l'admettre : « Nous avons constaté un incident ce matin. Le service est arrêté par précaution. Nous ne savons pas encore si des données sont concernées. Prochaine information à 17 heures. » Le respect de cette heure compte plus que l'élégance du texte. Prévenez vos salariés avant la presse, car ce sont eux que les clients appelleront.

Le calendrier légal impose lui aussi son rythme. Une violation de données personnelles susceptible de présenter un risque se notifie à la CNIL dans les 72 heures. Pour les entités soumises à la directive NIS 2, l'incident important appelle une alerte précoce dans les 24 heures, une notification dans les 72 heures, puis un rapport final au bout d'un mois. La France a transposé cette directive par la loi du 23 décembre 2026.[^c9-loi] Préparez dès maintenant la réponse à une question simple : qui, dans l'entreprise, a le droit d'envoyer cette première alerte un dimanche ?

⚠️ **Erreur fréquente** — Communiquer trop tôt/faux, ou via des canaux compromis ; ignorer les obligations légales de notification.

🧭 **Taxonomie** — Volet de la gestion de crise (chapitres 39, 266) ; à préparer à froid.

🎯 **À retenir** — La communication de crise se prépare à l'avance : messages, porte-parole, obligations de notification et canaux sûrs.


## Chapitre 269 — REX et amélioration continue

**Définition.** Le *retour d'expérience* (REX) et le post-mortem institutionnalisent l'apprentissage tiré des incidents (et des exercices).

**Principe.** Au-delà des « lessons learned » d'un incident, le REX nourrit un cycle d'amélioration continue : mise à jour des détections, des procédures, de l'architecture, de la formation. Idéalement *sans blâme* (blameless), pour favoriser l'honnêteté et l'apprentissage réel.

« Qui a cliqué ? » termine la conversation. « Pourquoi un clic suffisait-il ? » la commence. La seconde question conduit à une protection absente, une procédure impossible à suivre ou une alerte non lue. Partagez ensuite le récit, sans les noms, avec des organisations voisines : leur prochain incident ressemblera au vôtre, et elles vous rendront la pareille.

🧭 **Taxonomie** — Boucle de rétroaction reliant *Respond/Recover* à la préparation (*Govern/Identify/Protect/Detect*).

🎯 **À retenir** — La sécurité progresse par boucles d'apprentissage : un REX sans blâme transforme chaque incident en amélioration durable.

[^c9-loi]: [Loi n° 2026-1234 du 23 décembre 2026](https://www.senat.fr/dossier-legislatif/pjl24-033.html) relative à la résilience des infrastructures critiques et au renforcement de la cybersécurité, JO du 24 décembre 2026 (dossier du Sénat).

---
