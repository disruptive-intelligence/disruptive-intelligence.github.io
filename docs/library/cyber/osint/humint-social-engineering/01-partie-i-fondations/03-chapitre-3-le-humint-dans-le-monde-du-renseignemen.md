---
title: Chapitre 3 — Le HUMINT dans le monde du renseignement
source: Cyber/02 OSINT/Facteur humain/HUMINT & social engineering.md
note: HUMINT & social engineering
up:
- - HUMINT & social engineering
  - ../index.md
- - Partie I — Fondations
  - index.md
---

## 3.1 Définition et cadre

HUMINT (Human Intelligence) désigne la collecte de renseignement par l'intermédiaire de sources humaines. C'est le plus ancien des « INTs » — bien avant l'existence de SIGINT (interception de communications), IMINT (imagerie satellite) ou OSINT (sources ouvertes), les espions recueillaient de l'information par la conversation, l'observation et la relation interpersonnelle. Le HUMINT reste irremplaçable pour certains types d'information : les intentions d'un décideur, les projets non encore documentés, les arbitrages internes d'une organisation, les vulnérabilités d'un processus qui n'apparaissent dans aucun système.

Le HUMINT ne se confond pas avec le social engineering, même si les deux disciplines partagent des techniques communes (élicitation, pretexting, rapport building). Le social engineering vise généralement un objectif tactique précis (obtenir un mot de passe, un accès, une action) dans un temps court. Le HUMINT s'inscrit dans une logique stratégique, souvent sur des mois ou des années, avec un objectif de collecte continue. Le social engineering peut être le premier acte d'une opération HUMINT, mais le HUMINT est un processus structuré qui va bien au-delà.

## 3.2 Le cycle HUMINT

Le cycle HUMINT suit une progression méthodique en cinq phases, plus une sixième souvent oubliée : la fin de la relation. Chaque phase a ses techniques, ses risques et ses contre-mesures.

**Le repérage (spotting).** C'est l'identification de cibles potentielles — des individus qui ont accès à l'information recherchée et qui présentent des facteurs de vulnérabilité exploitables. Le repérage repose massivement sur l'OSINT : profils LinkedIn, publications professionnelles, présence en conférence, réseau social. Un ingénieur R&D qui publie régulièrement sur ses projets, participe à des conférences internationales et affiche un réseau LinkedIn ouvert est une cible de repérage évidente. Le repérage évalue aussi les facteurs de motivation : insatisfaction professionnelle, ambition bloquée, difficultés financières, ego surdimensionné.

**Le développement (development).** C'est l'établissement du contact et la construction progressive de la relation. Le « developmental contact » est conçu pour paraître naturel : rencontre en conférence, connexion LinkedIn via un intérêt commun, invitation à un séminaire, proposition de collaboration académique. L'objectif n'est pas d'obtenir de l'information immédiatement — c'est de créer un lien de confiance qui sera exploité ultérieurement. La patience est l'arme fondamentale du HUMINT : des semaines ou des mois de contacts apparemment anodins avant la première demande significative.

**Le recrutement (recruitment).** C'est la transformation du contact en source active. Le recrutement peut être explicite (la source sait qu'elle collabore avec un service de renseignement) ou implicite (la source livre de l'information sans réaliser la nature réelle de son interlocuteur). Le recrutement exploite les leviers classiques du modèle MICE : Money (rémunération), Ideology (adhésion à une cause), Coercion (chantage, compromission), Ego (reconnaissance, flatterie). Dans la pratique contemporaine, le recrutement par l'ego et la rémunération est bien plus courant que le recrutement par la coercition — cette dernière étant plus risquée et moins stable.

**L'exploitation.** C'est la phase de collecte structurée. La source fournit de l'information selon un cadre défini par le traitant : questions ciblées, documents, accès à des réunions, identification d'autres cibles potentielles. L'exploitation est gérée avec soin pour ne pas « brûler » la source (ne pas la mettre en danger en demandant trop ou trop vite).

**La gestion (handling).** C'est la maintenance de la relation et de la sécurité opérationnelle : canaux de communication sécurisés, rendez-vous discrets, rémunération, soutien psychologique, gestion des crises (si la source est soupçonnée). La gestion est souvent la phase la plus longue et la plus délicate du cycle HUMINT.

![Passerelle dans un parc boisé en hiver](../../../../assets/humint-social-engineering-ellis-boite-morte.webp)

*La gestion évite souvent le contact direct. Sous cette passerelle de Virginie, le site « Ellis », Robert Hanssen (FBI) déposait des documents pour les Russes. Il y a été arrêté en février 2001. Image : FBI, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Ellis_dead_drop.jpg), domaine public.*

**La fin de la relation (termination).** Toute source finit par perdre son accès, son utilité ou sa fiabilité. Le service interrompt alors le contact en réduisant le risque pour elle et pour lui. Une rupture mal gérée produit une source aigrie qui parle.

Tout au long du cycle, le renseignement recueilli est évalué sur deux axes séparés : la fiabilité de la source et la crédibilité de l'information (code de l'Amirauté, A à F et 1 à 6, détaillé dans le cours CTI). Une source sûre peut se tromper, et une source douteuse dire vrai.

## 3.3 Les services de renseignement et l'élicitation d'entreprise

Les services de renseignement étrangers ciblent activement les employés des entreprises stratégiques et des administrations. Ce n'est pas une menace théorique : la DGSI publie régulièrement des alertes sur les tentatives d'ingérence économique visant les entreprises françaises dans les secteurs de la défense, de l'aéronautique, de l'énergie, des télécommunications et de la recherche.

![Pièce d’un dollar ouverte en deux, creuse à l’intérieur](../../../../assets/humint-social-engineering-dollar-creux.webp)

*Une fausse pièce d’un dollar, creuse, pour cacher un message ou un film (musée de la CIA). Image : CIA, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Hollow_dollar.jpg), domaine public.*

Les vecteurs de contact les plus fréquents sont les salons professionnels internationaux (où les cibles sont accessibles, ouvertes au networking et éloignées de leur cadre de sécurité habituel), les plateformes professionnelles en ligne (LinkedIn est devenu le terrain de chasse principal pour le repérage et le contact initial), les invitations à des séminaires académiques ou professionnels dans certains pays, et les approches par des « journalistes », « consultants » ou « recruteurs » dont l'identité est difficile à vérifier.

Trois cas publiés par la DGSI montrent la forme concrète de ces approches.

**Le faux cabinet d'investissement.** Le dirigeant d'une start-up en difficulté est contacté sur un réseau professionnel par un cabinet qui dit représenter un fonds. L'échange paraît sérieux, et le dirigeant présente un produit en cours de conception. La vérification juridique révèle ensuite que ni le cabinet ni le fonds n'existent.[^dgsi116]

**Le faux collègue.** Un profil se fait passer pour un salarié d'une société sensible et écrit à ses « collègues ». Un nouvel arrivant, qui ne connaît pas encore tout le monde, livre le calendrier de développement et l'état d'avancement technique.[^dgsi116]

**L'invitation académique.** Un chercheur est invité par un ancien doctorant devenu enseignant à l'étranger. Sur place, on lui impose des réunions avec cinq « experts » dont il n'obtient ni le nom ni la fonction, puis on lui propose de l'argent en espèces. Au retour, son ordinateur a disparu de son bagage à main.[^dgsi118]

En juin 2026, les services des Five Eyes ont décrit ensemble un mode opératoire attribué au renseignement militaire chinois : faux cabinets de conseil ou de recrutement avec un site crédible, annonces et contacts sur LinkedIn ou des sites d'emploi, commande de petits rapports payés quelques centaines de dollars, passage sur une messagerie privée, puis demandes de plus en plus proches de l'information protégée. Une information non classifiée les intéresse aussi : elle se recoupe.[^fiveeyes]

Les signaux d'alerte d'une tentative d'élicitation par un service de renseignement incluent : des questions inhabituellement spécifiques sur des projets ou des technologies internes, une insistance à déplacer la conversation vers un canal privé (WhatsApp, Signal), une progression relationnelle rapide (invitation à dîner dès le premier contact), des propositions de rémunération pour des « consultations » ou des « expertises » vagues, un intérêt disproportionné pour le réseau professionnel de la cible, et un profil difficile à vérifier (entreprise opaque, parcours incohérent, photos de profil douteuses). Les techniques de contre-élicitation sont détaillées au Ch.22.

**Un modèle à part : l'agent jetable.** Depuis 2022, les services russes recrutent en Europe des exécutants sans formation, par Telegram ou d'autres messageries, pour une tâche payée : photographier un site, taguer, incendier, poser un objet. Une étude de l'université de Leyde a recensé 145 personnes impliquées entre 2022 et 2025.[^jetables] Le cycle HUMINT est ici réduit à presque rien : pas de relation, pas de confiance, un commanditaire souvent inconnu de l'exécutant. Pour l'entreprise, le signal est différent : curiosité pour un bâtiment, une clôture ou un horaire plutôt que pour un ingénieur.

## 3.4 HUMINT d'entreprise vs HUMINT de renseignement

L'HUMINT d'entreprise — collecte d'information concurrentielle par des moyens humains légaux — partage des techniques avec l'HUMINT de renseignement (élicitation, observation, debriefing) mais opère dans un cadre juridique et éthique radicalement différent.

L'HUMINT d'entreprise légal se limite à la collecte d'informations disponibles ou accessibles par des moyens licites : conversations en salon professionnel (sans faux prétexte), debriefing de collaborateurs après un événement, analyse des déclarations publiques de concurrents, observation du marché. Il ne recourt ni à la tromperie, ni à l'usurpation d'identité, ni au recrutement de sources internes chez un concurrent. Le cadre est celui de la veille concurrentielle et de l'intelligence économique (voir le chapitre 29 du cours [Intelligence économique](../../../cti/intelligence-economique-tome-ii-savoir-et-anticiper/index.md)).

La ligne de démarcation est claire dans le principe, plus floue en pratique. Un concurrent qui parle librement, lors d'une conférence, à quelqu'un qui s'est présenté honnêtement relève de l'intelligence économique légitime.

La même conversation obtenue en se faisant passer pour un journaliste ou un universitaire change de nature. Il n'existe pas en droit français de délit général de « faux prétexte », mais la démarche devient déloyale. Elle peut engager la responsabilité civile, pour concurrence déloyale ou obtention illicite d'un secret des affaires (art. L.151-1 et L.151-4 du Code de commerce).

Le délit apparaît selon ce qui est fait. C'est une escroquerie si la tromperie obtient un bien, un service ou un acte préjudiciable (art. 313-1), une usurpation d'identité si l'on prend celle d'une personne réelle pour nuire (art. 226-4-1), une corruption si l'on paie un salarié du concurrent.

## 3.5 Le rôle de l'OSINT dans le HUMINT

La reconnaissance en sources ouvertes est la phase préparatoire obligatoire de toute opération HUMINT. Aucun professionnel sérieux — qu'il soit red teamer, analyste en contre-ingérence ou agent de renseignement — n'aborde une cible sans avoir préalablement collecté et analysé toute l'information disponible en source ouverte.

L'OSINT alimente le HUMINT à chaque étape du cycle. En phase de repérage, elle identifie les cibles potentielles et évalue leur accessibilité (profil LinkedIn ouvert vs fermé, présence en conférence, publications). En phase de développement, elle fournit les éléments de personnalisation du contact (intérêts communs, parcours partagé, sujets de conversation). En phase d'exploitation, elle permet de formuler des questions d'élicitation pertinentes et de valider les réponses obtenues.

La qualité de la reconnaissance OSINT détermine directement la crédibilité du prétexte et donc le taux de succès de l'opération de social engineering. Ordres de grandeur mesurés : le taux de clic médian des campagnes de simulation est de 1,4 % par email et d'environ 2 % par téléphone ou SMS.[^dbir-2] Mais il dépend surtout du leurre : dans une même organisation, dix campagnes sont allées de 1,8 % à 30,8 %, la plus efficace imitant une note sur les congés.[^ucsd] Dans une expérience sur 101 volontaires, un message personnalisé à partir de sources ouvertes a obtenu 54 % de clics, contre 12 % pour un message générique.[^heiding] Les méthodes de reconnaissance OSINT sont détaillées au Ch.5 (renvoi vers le cours OSINT Mastery pour la profondeur méthodologique).

[^dgsi116]: DGSI, [Flash ingérence n° 116, Approches malveillantes sur les réseaux sociaux professionnels](https://iccf.uca.fr/medias/fichier/flash-ingerence-116-3_1765188591816-pdf), novembre 2025.
[^dgsi118]: DGSI, [Flash ingérence n° 118, Les séjours à l'étranger, propices aux manœuvres de captation étrangères](https://communication.centralelille.fr/wp-content/uploads/sites/8/Flash_118-sejours-a-letranger-et-captation.pdf), février 2026.
[^fiveeyes]: Alerte commune des Five Eyes « Safeguarding Our Secrets », juin 2026, d'après [TechCrunch](https://techcrunch.com/2026/06/04/chinese-spies-are-using-linkedin-to-lure-westerners-into-sharing-sensitive-information/) et l'[ICIJ](https://www.icij.org/investigations/china-targets/chinese-spies-are-posing-as-recruiters-to-target-officials-and-journalists/).
[^jetables]: Université de Leyde, [étude sur les agents « jetables » recrutés pour la Russie en Europe](https://scholarlypublications.universiteitleiden.nl/access/item%3A4307887/view), 145 personnes, 2022-2025.
[^dbir-2]: Verizon, [2026 Data Breach Investigations Report](https://www.verizon.com/business/resources/reports/dbir/), sections « Social Engineering » et « Results and analysis », mai 2026.
[^ucsd]: G. Ho et al., [Understanding the Efficacy of Phishing Training in Practice](https://sysnet.ucsd.edu/~voelker/pubs/phishtrain-oakland25.pdf), IEEE Symposium on Security and Privacy, 2025 ; [présentation de l'université](https://today.ucsd.edu/story/cybersecurity-training-programs-dont-prevent-employees-from-falling-for-phishing-scams).
[^heiding]: F. Heiding et al., [Evaluating Large Language Models' Capability to Launch Fully Automated Spear Phishing Campaigns](https://arxiv.org/abs/2412.00586), 2024.

---
