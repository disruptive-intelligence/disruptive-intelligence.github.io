---
title: Chapitre 9 — BEC (Business Email Compromise) et fraude au président
source: Cyber/02 OSINT/Facteur humain/HUMINT & social engineering.md
note: HUMINT & social engineering
up:
- - HUMINT & social engineering
  - ../index.md
- - Partie II — Social engineering numérique
  - index.md
---

## 9.1 Le BEC, deuxième poste de pertes

Le Business Email Compromise est l'une des formes de cybercriminalité les plus coûteuses en pertes directes.

Aux **États-Unis**, environ 3 milliards de dollars ont été déclarés à l'IC3 en 2025, ce qui place le BEC au deuxième rang, derrière la fraude à l'investissement.[^ic3-2]

En **France**, la police judiciaire a suivi en 2025 640 affaires de faux ordres de virement visant des entreprises ou des administrations, pour 43 millions d'euros, contre 680 affaires et 36 millions en 2024. Le nombre baisse, le montant moyen monte. Vue des banques, la fraude par détournement de virement augmente de 62 % en valeur. Toutes victimes confondues, la fraude par manipulation atteint 516 millions d'euros (+34 %), soit 41,6 % de la fraude aux moyens de paiement.[^osmp-2]

Les sondages donnent une troisième image. En 2026, 85 % des ETI et grandes entreprises et 60 % des PME disent avoir subi au moins une tentative de fraude en un an, et 40 % des entreprises ciblées en ont vu aboutir une.[^allianz]

![Barres : investissement 8,6 milliards, BEC 3 milliards, faux support 2,1 milliards de dollars](../../../../assets/humint-social-engineering-ic3-top5-pertes.webp)

*Les cinq fraudes les plus coûteuses déclarées au FBI en 2025. Le BEC est deuxième. Graphique : FBI, [rapport IC3 2025](https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf), page 9 (recadré).*

Les chiffres de police sous-estiment le phénomène (beaucoup d'entreprises ne portent pas plainte), les sondages le mesurent plus largement (toutes fraudes confondues).

Le BEC est redoutable parce qu'il ne repose sur aucun composant technique sophistiqué : pas de malware, pas de vulnérabilité logicielle, pas de zero-day. C'est une attaque de pure manipulation humaine — un email suffisamment crédible pour déclencher un virement vers un compte contrôlé par l'attaquant. La détection technique est donc intrinsèquement limitée : l'email ne contient ni lien malveillant ni pièce jointe piégée — seulement du texte convaincant.

## 9.2 Les variantes du BEC

**La fraude au président (CEO fraud).** L'attaquant usurpe l'identité du dirigeant de l'entreprise et ordonne un virement urgent et confidentiel au responsable financier ou au comptable. Les éléments clés sont : l'urgence (« c'est pour une acquisition confidentielle, il faut agir avant 17h »), la confidentialité (« n'en parlez à personne d'autre — c'est stratégique et sensible »), l'autorité (le DG qui s'adresse directement à un subordonné en court-circuitant la hiérarchie normale) et la pression émotionnelle (« je compte sur vous personnellement »).

**La fraude au fournisseur (vendor email compromise).** L'attaquant se fait passer pour un fournisseur existant et envoie une facture avec des coordonnées bancaires modifiées. La technique est souvent précédée par la compromission de la boîte mail du fournisseur réel (reply-chain) ou par l'enregistrement d'un domaine lookalike. La détection est rendue difficile par le fait que la relation commerciale est réelle — seul l'IBAN a changé.

**La compromission de boîte mail (reply-chain BEC).** L'attaquant compromet une boîte mail interne ou celle d'un partenaire et s'insère dans des fils de conversation existants pour demander des virements ou des modifications de coordonnées bancaires. Cette variante est la plus difficile à détecter parce que l'email provient d'une adresse légitime avec un historique de conversation réel.

**Le faux avocat.** L'attaquant se présente comme un avocat ou un conseiller juridique intervenant dans le cadre d'une transaction confidentielle (acquisition, règlement de litige). La confidentialité est utilisée comme arme : « en raison de la sensibilité juridique de cette opération, je vous demande de ne pas en discuter avec vos collègues ». Cette tactique isole la cible et neutralise le réflexe de vérification.

## 9.3 La construction de l'arnaque

Le BEC réussi repose sur une reconnaissance approfondie. L'attaquant identifie : l'organigramme (qui a le pouvoir de valider un virement, qui est le supérieur hiérarchique direct), les processus de validation financière (seuils, doubles signatures, circuits de validation), les habitudes de communication du dirigeant usurpé (ton, style, formules de politesse, horaires d'envoi), et les fenêtres d'opportunité (déplacement du DG — vérifiable par LinkedIn, agenda public, conférences ; absence du DAF ; périodes de clôture comptable).

Le timing est choisi pour gêner la vérification : déplacement ou vol du dirigeant, absence du DAF, veille de week-end ou de pont, clôture comptable. Avec le virement instantané, proposé par toutes les banques de la zone euro depuis octobre 2025, l'argent peut partir en dix secondes, jour férié compris : la fenêtre pour bloquer se réduit d'autant.

## 9.4 Deepfake et BEC

Les trucages vocaux et vidéo s'ajoutent désormais au BEC. L'affaire Arup (7.5) reste la plus documentée : un faux directeur financier en visioconférence, 15 virements, environ 25 millions de dollars.[^arup-2] L'employé avait d'abord douté de l'email reçu ; c'est la visioconférence qui l'a rassuré. Le trucage a servi à **lever un doute**, pas à formuler la demande.

**Ce que cela change pour la vérification.** Un appel ou une visioconférence **entrants** ne prouvent plus rien, quelle que soit la ressemblance. **Le rappel reste valable**, à condition d'être émis par l'employé, vers un numéro déjà connu et pris dans l'annuaire. L'attaquant peut imiter une voix, pas répondre à la place du vrai numéro, sauf ligne détournée par SIM swap : d'où l'intérêt d'un second contact.

Pour les demandes urgentes du dirigeant, un **mot de passe convenu à l'avance** suffit, s'il est changé régulièrement et jamais envoyé par email. La question personnelle est en revanche à éviter, car la réponse se trouve souvent en ligne.

Le dernier point relève de la direction plus que de la technique. Le dirigeant **s'engage par écrit** : « Je ne demanderai jamais un virement hors procédure, et je ne reprocherai jamais une vérification. » Sans cet engagement, l'employé hésitera toujours à raccrocher.

## 9.5 Défense contre le BEC

La défense contre le BEC est fondamentalement procédurale, pas technologique. Les solutions techniques (détection d'anomalies dans les emails, alerte sur les changements de comportement d'expéditeur) sont utiles mais insuffisantes face à des attaques qui n'utilisent aucun indicateur technique malveillant.

**P0 — Processus de double validation pour tout virement inhabituel.** Aucun virement supérieur à un seuil défini ne peut être exécuté sans validation par deux personnes distinctes, dont au moins une par callback sur un numéro de référence connu (annuaire interne, pas le numéro indiqué dans l'email).

**P0 — Procédure de vérification des changements de coordonnées bancaires.** Tout changement d'IBAN (fournisseur, prestataire, client) fait l'objet d'un callback au fournisseur sur un numéro de référence connu, indépendamment du canal par lequel le changement a été demandé.

**P0 — Utiliser les protections bancaires récentes.** Depuis le 9 octobre 2025, la **vérification du bénéficiaire** oblige la banque à comparer le nom saisi et le titulaire de l'IBAN avant un virement en euros. Un avertissement « ne correspond pas » suspend le paiement et déclenche un rappel. Il faut vérifier si le service couvre les virements envoyés par fichier, où l'entreprise peut y renoncer.

Ce contrôle a ses limites : il ne couvre pas les virements internationaux ou en devises, et un compte ouvert au nom d'une société presque homonyme peut passer. Deux protections le complètent. Le **fichier national des comptes signalés**, opérationnel depuis mai 2026, permet aux banques de partager les IBAN suspects.[^osmp-2] Et l'entreprise peut fixer elle-même un **plafond** bas pour le virement instantané, avec une liste de bénéficiaires approuvés.

**P1 — Formation ciblée.** Les profils à risque (DAF, comptabilité, assistantes de direction, service achats) reçoivent une formation spécifique sur les scénarios de BEC avec des simulations réalistes.

**P1 — Alertes techniques.** Règles email signalant les emails d'expéditeurs externes utilisant des display names identiques à ceux de dirigeants internes, bannières « email externe » clairement visibles, alertes sur les domaines lookalike.

**P2 — Culture de la vérification.** Créer un environnement où vérifier une demande — même du DG — est perçu comme professionnel, pas comme de l'insubordination.

## 9.6 Qui paie, et que faire dans l'heure

**La responsabilité de la banque n'est pas automatique**, et deux situations sont à distinguer.

Dans la fraude au **faux conseiller bancaire**, un particulier est poussé à valider des opérations par quelqu'un qui affiche le numéro de sa banque. La Cour de cassation a jugé en 2024 que tomber dans ce piège n'est pas en soi une négligence grave. La preuve de la négligence revient à la banque.[^cassconseiller]

Dans la **fraude au président**, le salarié a voulu le virement, qui est donc une opération autorisée. Le remboursement de droit ne joue pas. La banque peut être condamnée si elle a laissé passer une anomalie apparente (montant, pays, fréquence, bénéficiaire inhabituel) sans la vérifier ; les arrêts de juin et novembre 2025 précisent cette appréciation, au cas par cas.[^casspresident]

Le droit va encore évoluer. Le règlement européen sur les services de paiement, signé en décembre 2026 et applicable environ 21 mois après son entrée en vigueur, impose le remboursement quand le fraudeur s'est fait passer pour la banque. L'usurpation d'un dirigeant ou d'un fournisseur n'est pas couverte par cette règle.[^psr]

**Dans l'heure**, l'ordre des actions compte, car les fonds repartent vite vers d'autres comptes :

1. Appeler sa banque pour demander le rappel des fonds (*recall*) et le blocage des virements en attente. Confirmer par écrit.
2. Conserver les emails avec leurs en-têtes, les numéros, les heures d'appel, les ordres de virement. Ne rien supprimer.
3. Vérifier la boîte mail concernée : règles de transfert, sessions ouvertes, applications autorisées.
4. Prévenir le fournisseur ou le dirigeant usurpé, par un canal sûr.
5. Déposer plainte au commissariat ou à la gendarmerie : pour les faux ordres de virement, le dépôt se fait sur place.[^osmp-2] Si une assurance cyber doit jouer, la plainte est à déposer dans les 72 heures après la connaissance de l'attaque (art. L.12-10-1 du Code des assurances).
6. Appeler 17Cyber ou un prestataire labellisé si un système est compromis, et, pour une organisation, la CNIL dans les 72 heures si une fuite de données personnelles présente un risque pour les personnes.

---

> **🔴 FIL ROUGE — Opération CONFIANCE — Épisode 3**
>
> **Campagne de phishing.** Yasmine lance la campagne de phishing ciblé depuis l'infrastructure de test (domaine enregistré : helios-rh.com, proche du vrai portail helios-aero.fr). Deux prétextes sont utilisés :
>
> **Prétexte 1** — « Mise à jour obligatoire du portail RH — Entretien annuel 2026 ». Email reproduisant le template visuel d'Helios (couleurs et logo récupérés sur le site web), renvoyant vers une page de connexion Microsoft 365 factice. Envoyé à 80 employés du siège et de Bordeaux le lundi matin à 8h15. La page de test note qu'une saisie a eu lieu, sans garder le mot de passe.
>
> **Prétexte 2** — « Invitation conférence Aéronautique & Défense — Lyon, juin 2026 ». Email ciblé sur 40 ingénieurs R&D et cadres, exploitant l'intérêt professionnel et la curiosité.
>
> **Résultats après 72h** : sur 120 emails envoyés, 34 clics (28,3 %), 18 identifiants collectés (15 %), dont 2 comptes avec des privilèges administrateurs IT (un admin Exchange et un admin Entra ID). Taux de signalement au SOC : 3 emails signalés (2,5 %) — tous dans les 4 premières heures, puis plus rien.
>
> Lucie Ferraro, la RSSI, est surprise par les résultats : « On fait des campagnes de sensibilisation e-learning chaque trimestre depuis deux ans. Les scores au quiz sont bons. » Nathan explique : « Le quiz mesure la reconnaissance théorique des signaux de phishing dans un contexte d'examen. Notre campagne mesure le comportement réel face à un leurre crédible, en conditions de stress et de multitâche. Ce sont deux choses différentes. »

[^ic3-2]: FBI, IC3 : [synthèse de l'American Bankers Association](https://bankingjournal.aba.com/2026/04/fbi-cybercrime-losses-increased-26-in-2025/) et [The Register](https://www.theregister.com/2026/04/07/cybercrime_losses_reach_alltime_high/), avril 2026, sur le rapport annuel 2025.
[^osmp-2]: Observatoire de la sécurité des moyens de paiement, [Rapport annuel 2025](https://www.banque-france.fr/system/files/2026-09/Rapport_2025_de_l_OSMP.pdf), septembre 2026, p. 24 à 35 ; [communiqué](https://www.banque-france.fr/system/files/2026-09/Communique_de_presse_du_rapport_2025.pdf).
[^allianz]: Allianz Trade et Odoxa, [étude 2026 sur la fraude en entreprise](https://mesinfos.fr/92400-courbevoie/fraude-85-percent-des-eti-et-grandes-entreprises-ont-ete-ciblees-en-un-an-342113.html), 315 entreprises françaises interrogées en avril et mai 2026.
[^arup-2]: CFO Dive, [Scammers siphon $25M from engineering firm Arup via AI deepfake "CFO"](https://www.cfodive.com/news/scammers-siphon-25m-engineering-firm-arup-via-ai-deepfake-cfo/716501/), mai 2024 ; South China Morning Post, [Arup confirmed as victim of HK$200 million deepfake scam](https://scmp.com/news/hong-kong/law-and-crime/article/3263151/uk-multinational-arup-confirmed-victim-hk200-million-deepfake-scam-used-digital-version-cfo-dupe).
[^cassconseiller]: Cass. com., 23 octobre 2024, n° 23-16.267, commenté par [Le Club des juristes](https://www.leclubdesjuristes.com/justice/fraude-au-faux-conseiller-avec-numero-de-telephone-usurpe-la-cour-de-cassation-clarifie-7546) et la [DAJ de Bercy](https://www.economie.gouv.fr/daj/lettre-de-la-daj-les-victimes-dune-arnaque-au-faux-conseiller-bancaire-ne-peuvent-se-voir).
[^casspresident]: Cass. com., 12 juin 2025, [n° 24-13.697](https://www.dalloz-actualite.fr/document/com-12-juin-2025-f-b-n-24-13697), et 19 novembre 2025, [n° 24-19.776](https://www.dalloz-actualite.fr/document/com-19-nov-2025-fs-b-n-24-19776) ; commentaire du [Monde du droit](https://www.lemondedudroit.fr/banque-finance/303-banque/101774-fraude-au-president-l-anomalie-apparente-n-en-etait-pas-une.html).
[^psr]: Biometric Update, [EU strengthens payment fraud protections and customer authentication rules](https://www.biometricupdate.com/202612/eu-strengthens-payment-fraud-protections-and-customer-authentication-rules), décembre 2026 ; analyse de [Crowell](https://www.crowell.com/en/insights/client-alerts/eu-payments-reform-brings-tougher-anti-fraud-rules-stronger-customer-protections-and-more-open-competition).

---
