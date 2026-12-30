---
title: Chapitre 22 — Contre-élicitation et protection des informations
source: Cyber/02 OSINT/Facteur humain/HUMINT & social engineering.md
note: HUMINT & social engineering
up:
- - HUMINT & social engineering
  - ../index.md
- - Partie V — Défense et contre-ingénierie sociale
  - index.md
---

## 22.1 Reconnaître une tentative d'élicitation

La détection d'une élicitation en cours est difficile précisément parce que l'élicitation est conçue pour ressembler à une conversation normale. Les signaux d'alerte sont subtils et contextuels.

**Questions inhabituellement spécifiques.** Une conversation de salon professionnel qui passe de « dans quel secteur travaillez-vous ? » à « quels algorithmes utilisez-vous pour la compensation inertielle ? » en quelques minutes présente une escalade de spécificité anormale.

**Flatterie excessive.** « Vous êtes vraiment la personne la plus compétente que j'ai rencontrée sur ce sujet » — en provenance d'un inconnu rencontré il y a 10 minutes — doit activer un signal d'alerte.

**Réciprocité forcée.** L'interlocuteur partage ostensiblement des informations (réelles ou fabriquées) sur son propre travail et attend visiblement un échange réciproque.

**Demande de confidentialité.** « Je préférerais qu'on continue cette discussion en dehors du cadre officiel » ou « pourrait-on en discuter par WhatsApp plutôt que par email professionnel ? » — la transition vers un canal non contrôlé est un signal fort.

**Intérêt disproportionné pour le réseau.** « Est-ce que vous connaissez le responsable du programme X ? » ou « pourriez-vous me mettre en contact avec votre collègue qui travaille sur Y ? » — l'utilisation de la cible comme vecteur vers d'autres cibles.

## 22.2 Les techniques de contre-élicitation

**Le pont.** Répondre à une question par une question. « Et vous, dans quel domaine travaillez-vous exactement ? » Cette relance renverse la dynamique de l'élicitation et permet d'évaluer l'interlocuteur.

**La déviation.** Changer de sujet naturellement. « C'est intéressant. Au fait, vous avez vu la keynote de ce matin ? » La déviation n'éveille pas de soupçon si elle est exécutée avec fluidité.

**La réponse vague.** Donner l'impression de répondre sans rien dire d'exploitable. « On travaille sur des sujets similaires à ce qui se fait dans le secteur, avec les contraintes que vous pouvez imaginer. » La conversation reste courtoise, et l'éliciteur n'a rien obtenu de spécifique.

**Les autres réponses conseillées par le FBI**[^fbielic-2] : renvoyer vers une source publique (« tout est sur notre site »), demander « pourquoi cette question ? », dire que l'on ne sait pas, ou qu'il faut l'accord du service sécurité, ou simplement que l'on ne peut pas en parler. Un refus poli est normal dans un milieu professionnel, et l'interlocuteur honnête ne s'en offusque pas.

**Ne pas corriger.** Le réflexe le plus difficile : laisser passer une affirmation fausse sur son entreprise, sans confirmer ni rectifier.

**Le signalement discret.** Si l'interlocuteur est identifié comme une menace potentielle (signaux forts d'élicitation, profil incohérent, insistance), le signalement doit être fait au retour : briefing au RSSI ou au responsable sécurité, avec autant de détails que possible (nom, entreprise, carte de visite, sujets abordés, questions posées, et ce que l'interlocuteur semblait déjà savoir).

**Sur un réseau professionnel**, la DGSI recommande de vérifier l'ancienneté du profil, ses relations, la cohérence du parcours, et l'image par recherche inversée. On contrôle aussi auprès de l'employeur annoncé, ou dans l'annuaire interne pour un « collègue », et l'on n'ouvre aucun fichier tant que l'identité n'est pas confirmée.[^dgsi116-2]

Une invitation douteuse s'**ignore** plutôt qu'elle ne se refuse : cela empêche une nouvelle demande depuis le même profil. On la signale ensuite au responsable sûreté, qui pourra alerter les autres salariés visés, et à securite-economique@interieur.gouv.fr si le secteur est sensible.

## 22.3 Protection en salon et en conférence

La protection des informations en contexte de salon professionnel repose sur un dispositif en trois temps : brief avant départ (quelles informations sont communicables, quelles informations sont interdites, quels sont les pays et les interlocuteurs à risque), comportement sur place (messages autorisés, gestion des sollicitations, utilisation des dispositifs numériques), et debriefing au retour (avec qui avez-vous échangé ? quelles questions vous ont été posées ? avez-vous observé quelque chose d'inhabituel ?). Ce dispositif est détaillé dans le cours Intelligence Économique (Ch.8) — il est repris ici dans sa dimension spécifique à la contre-ingénierie sociale.

## 22.4 Protection en voyage professionnel

Certains pays présentent des risques d'ingérence particulièrement élevés, mais le risque dépend aussi du poste occupé. La liste des destinations sensibles évolue : on la demande au service sûreté avant chaque départ. Les risques incluent la surveillance des communications (chambres d'hôtel, réseaux WiFi), les approches physiques (contacts « spontanés » dans les hôtels, les bars, les événements), et le ciblage des dispositifs numériques (inspection aux frontières, clonage de téléphone).

La DGSI a décrit en février 2026 deux cas récents qui se répondent.[^dgsi118-2] Dans le premier, un chercheur doit laisser à l'aéroport son **téléphone déverrouillé** hors de la pièce où on l'interroge. À son retour, la double authentification est désactivée, des appareils Bluetooth inconnus sont associés et un téléphone inconnu est relié à l'une de ses messageries.

Dans le second, un dirigeant de start-up voit sa chambre et ses valises fouillées et son téléphone manipulé lors d'une soirée. Rien n'est perdu : prévenu avant le départ, il voyageait avec un téléphone vierge et sans document.

**Avant le départ**, on prépare donc un matériel dédié, avec les données strictement nécessaires, une sauvegarde faite, et sans messagerie personnelle sur l'appareil.

**Pendant le séjour**, les appareils restent avec soi (le coffre de l'hôtel n'est pas une protection), éteints aux contrôles et avant de les laisser. On ne prête pas son téléphone et l'on n'aborde aucun sujet sensible en public.

**Au retour**, l'appareil n'est pas reconnecté au réseau avant contrôle. On change les mots de passe utilisés, on vérifie les appareils liés aux messageries et les facteurs d'authentification, et l'on raconte toute approche, même anodine. Le cours OPSEC détaille le passage de frontière.

## 22.5 Protection des VIP et des cibles à haute valeur

Les dirigeants, les responsables R&D, les cadres travaillant sur des programmes sensibles, et les personnels ayant des habilitations de sécurité ont besoin d'un dispositif adapté et vivable. Le dispositif inclut : une évaluation de la surface d'exposition personnelle (OSINT sur eux-mêmes — que trouverait un attaquant ?), des recommandations de sécurité des réseaux sociaux (paramètres de confidentialité, gestion du contenu professionnel et personnel), un protocole de communication sécurisé pour les sujets sensibles, une sensibilisation aux techniques qui visent leur profil, et l'extension des protections à leur entourage : téléphone personnel, assistant, famille.

[^fbielic-2]: FBI, [Elicitation Techniques](https://www.fbi.gov/file-repository/elicitation-brochure.pdf) ; [copie consultable](https://blog.cyberwar.nl/2015/06/fbi-web-page-on-elicitation-techniques-copied-from-fbi-gov/) de la page d'origine.
[^dgsi116-2]: DGSI, [Flash ingérence n° 116, Approches malveillantes sur les réseaux sociaux professionnels](https://iccf.uca.fr/medias/fichier/flash-ingerence-116-3_1765188591816-pdf), novembre 2025.
[^dgsi118-2]: DGSI, [Flash ingérence n° 118, Les séjours à l'étranger, propices aux manœuvres de captation étrangères](https://communication.centralelille.fr/wp-content/uploads/sites/8/Flash_118-sejours-a-letranger-et-captation.pdf), février 2026.

---
