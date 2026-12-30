---
title: 'Chapitre 2 — Psychologie de la manipulation : les mécanismes profonds'
source: Cyber/02 OSINT/Facteur humain/HUMINT & social engineering.md
note: HUMINT & social engineering
up:
- - HUMINT & social engineering
  - ../index.md
- - Partie I — Fondations
  - index.md
---

## 2.1 Les principes de Cialdini approfondis

Robert Cialdini a identifié six principes fondamentaux de l'influence, documentés dans *Influence: The Psychology of Persuasion* (1984). Il en a ajouté un septième, l'unité, dans *Pre-Suasion* (2016), repris dans l'édition 2021 d'*Influence*. Ces principes ne sont pas des « astuces » : ce sont des régularités du comportement social, dont la force varie selon la personne, la culture et la situation. Comprendre ces mécanismes est la base de toute pratique de social engineering, qu'elle soit offensive (exploitation) ou défensive (détection).

**La réciprocité.** Quand quelqu'un fait quelque chose pour nous, nous ressentons une obligation de rendre la pareille. Ce mécanisme est si puissant qu'il fonctionne même lorsque le « cadeau » initial est non sollicité ou de faible valeur. En social engineering, la réciprocité est exploitée de multiples façons : le faux technicien IT qui « aide » un employé à résoudre un problème (réel ou fabriqué) avant de demander un accès ; le « recruteur » LinkedIn qui partage un article intéressant ou une opportunité professionnelle avant de poser des questions sur les projets internes ; l'attaquant qui fournit un mot de passe « pour vérification » afin d'obtenir le vrai mot de passe en retour (le partage réciproque). La défense repose sur la capacité à reconnaître les obligations artificiellement créées et à les refuser sans culpabilité.

**L'engagement et la cohérence.** Une fois qu'un individu s'est engagé dans une direction — même par un acte minime — il tend à rester cohérent avec cet engagement initial. C'est le fondement de la technique du « pied dans la porte » (détaillée au Ch.15) : obtenir un premier « oui » (une petite demande anodine) augmente considérablement la probabilité d'obtenir un « oui » à une demande plus importante. En vishing, l'attaquant commence par des questions de vérification simples (« pouvez-vous confirmer votre nom ? ») avant d'escalader vers des demandes sensibles (« et votre identifiant employé ? »). Chaque réponse renforce l'engagement de la cible dans la conversation et rend le refus psychologiquement plus coûteux.

**La preuve sociale.** En situation d'incertitude, les individus se tournent vers le comportement des autres pour guider le leur. Si « tout le monde le fait », cela doit être correct. L'attaquant exploite ce principe en invoquant des précédents (« vos collègues du 3e étage ont déjà fait la mise à jour »), en simulant une activité normale (se comporter comme si l'on appartenait à l'environnement) ou en créant de faux consensus (« la direction a validé cette procédure »). La preuve sociale est particulièrement efficace dans les grandes organisations où les employés ne connaissent pas personnellement tous leurs collègues et où le comportement des autres sert de boussole sociale.

**L'autorité.** La tendance à obéir aux figures d'autorité est l'un des mécanismes les plus documentés en psychologie sociale, depuis les expériences de Stanley Milgram (1963). Le chiffre de 65 % d'obéissance souvent cité ne vaut que pour une version de l'expérience ; sur 21 variantes réanalysées, la moyenne est de 43,6 %, et elle dépend surtout de la proximité de l'autorité et de celle de la victime.[^milgram] En social engineering, l'autorité n'a pas besoin d'être réelle — elle doit être perçue. Un titre (« directeur technique »), un uniforme (gilet haute visibilité, costume), un jargon technique maîtrisé, un ton assuré suffisent à activer le mécanisme de déférence. La fraude au président exploite directement ce principe : l'employé reçoit un ordre de virement d'une personne qu'il perçoit comme son supérieur hiérarchique, et la chaîne de commandement fait le reste.

![Schéma vu de dessus : l’expérimentateur et le sujet dans une pièce, le faux élève dans une autre](../../../../assets/humint-social-engineering-experience-milgram.webp)

*L’expérience de Milgram : sur ordre de l’expérimentateur (E), le sujet (T) croit envoyer des décharges à un élève (L), qui est en réalité un complice. Image : Fred the Oyster, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Milgram_experiment_v2.svg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr).*

**La sympathie (liking).** Nous sommes plus enclins à accéder aux demandes de personnes que nous trouvons sympathiques. La sympathie est activée par la similarité perçue (mêmes intérêts, même parcours, même langage), la flatterie, la familiarité et l'attractivité physique. En élicitation, l'attaquant construit un rapport rapide en identifiant des points communs (« vous aussi vous avez fait l'INSA ? »), en validant les opinions de la cible et en adoptant un langage corporel ouvert et accueillant. La sympathie désarme la vigilance parce qu'elle active un mode de traitement cognitif coopératif plutôt que critique.

**La rareté.** Ce qui est rare est perçu comme plus précieux. L'urgence temporelle (« cette offre expire dans 2 heures ») et la disponibilité limitée (« il ne reste que 3 places ») sont les leviers les plus courants. En phishing, l'urgence artificielle est le levier le plus fréquemment utilisé : « votre compte sera désactivé dans 24h », « validation requise avant 17h ». En vishing, le temps réel amplifie l'effet : la cible n'a pas le temps de réfléchir, de vérifier, de consulter un collègue. La rareté fonctionne parce qu'elle active le système de pensée rapide (System 1 de Kahneman) au détriment du système analytique (System 2).

**L'unité.** Le sentiment d'appartenir au même groupe (« entre anciens de la même école », « entre collègues de la production », « entre réservistes »). Il va plus loin que la sympathie : on n'aide pas quelqu'un qu'on apprécie, on aide l'un des siens. C'est le ressort des approches fondées sur une origine, un métier ou une cause partagés. La parade est de vérifier l'appartenance avant d'en tenir compte : elle s'affirme en une phrase et se contrôle en une minute.

## 2.2 Au-delà de Cialdini : les leviers complémentaires

Les sept principes de Cialdini constituent le socle, mais le praticien de social engineering dispose de leviers complémentaires tout aussi opérationnels.

**La curiosité.** L'être humain est câblé pour résoudre les lacunes informationnelles. Un email dont l'objet est « Vos résultats d'évaluation annuelle » ou « Photos de la soirée d'entreprise » exploite la curiosité — le clic n'est pas un acte de négligence, c'est une réponse cognitive automatique. Les clés USB déposées dans un parking (baiting) exploitent en partie le même mécanisme. Dans une expérience menée avec 297 clés déposées sur un campus américain, entre 45 et 98 % ont été branchées, la première en moins de six minutes. La plupart des personnes disaient vouloir retrouver le propriétaire : l'altruisme jouait donc plus que la curiosité.[^usb]

**La peur.** La peur court-circuite l'analyse rationnelle. Les scareware (« votre ordinateur est infecté ! ») et les emails menaçant une désactivation de compte exploitent la peur de perdre l'accès, de subir une sanction, d'être exposé. La peur est un levier particulièrement efficace lorsqu'elle est combinée avec l'urgence : la cible doit agir vite pour éviter une conséquence négative, ce qui laisse peu de place à la vérification.

**La fatigue et la charge de travail.** Une personne pressée, interrompue ou en fin de journée vérifie moins. L'observation est solide, mais deux idées reçues l'accompagnent souvent. La première est la théorie de la « volonté qui s'épuise » à force de décisions. Elle ne s'est pas confirmée : un test mené par 36 laboratoires sur plus de 3 500 personnes n'a pas retrouvé l'effet.[^ego]

La seconde voudrait qu'il existe un « bon moment » universel pour le phishing, le lundi matin ou le vendredi après-midi. Rien ne le démontre. L'attaquant choisit surtout l'heure où la demande paraît normale et où la vérification est difficile : absence du dirigeant, veille de pont, clôture comptable.

**L'ego et la flatterie.** Être reconnu comme expert, comme la personne indispensable, comme le seul à comprendre un système — cette flatterie est un puissant désinhibiteur. En élicitation, affirmer « vous êtes la seule personne qui comprenne vraiment ce système » transforme la cible en source volontaire. La flatterie fonctionne même lorsqu'elle est perçue comme telle, parce que l'ego apprécie la reconnaissance indépendamment de son authenticité.

**Le sentiment d'obligation professionnelle.** Les cultures d'entreprise qui valorisent la réactivité, le service client ou la disponibilité créent un terreau fertile pour le social engineering. Un helpdesk formé à « résoudre le problème du client le plus vite possible » est structurellement vulnérable au pretexting : le technicien qui refuse d'aider un « collègue bloqué » viole la norme professionnelle qu'on lui a inculquée.

## 2.3 Les biais cognitifs en profondeur

Au-delà des principes d'influence, plusieurs biais cognitifs rendent les individus particulièrement vulnérables au social engineering.

**Le biais d'optimisme** (« ça n'arrive qu'aux autres ») est le plus destructeur en matière de sensibilisation. Les employés qui ont suivi une formation reconnaissent le phishing en théorie, mais croient sincèrement qu'ils ne se feront pas piéger en pratique. Ce biais contribue à l'impact limité des campagnes de sensibilisation par quiz : réussir un quiz ne modifie pas la perception du risque personnel.

**Le biais de confirmation** amène les individus à interpréter les informations de manière cohérente avec leurs croyances préexistantes. Si un employé s'attend à recevoir un email de la RH sur les congés, il sera moins vigilant face à un phishing qui utilise ce prétexte. L'attaquant ne crée pas la crédibilité ex nihilo — il s'appuie sur les attentes existantes de la cible.

**L'effet de halo** fait qu'une impression positive sur un attribut (apparence soignée, titre prestigieux, langage professionnel) se généralise à l'ensemble de la personne. Le red teamer en costume qui arrive avec un clipboard et un badge d'entreprise bénéficie de l'effet de halo : son apparence professionnelle le rend crédible avant même qu'il n'ouvre la bouche.

**Le biais de normalité** (« ce comportement est normal dans notre entreprise ») explique pourquoi le tailgating fonctionne si bien. Dans une entreprise où « on tient la porte » est la norme sociale, refuser de tenir la porte à un inconnu est un acte de déviance sociale. L'attaquant ne pirate pas un système — il s'insère dans un système de normes sociales existant.

## 2.4 La charge cognitive comme vulnérabilité

La vigilance n'est pas un état permanent. L'attention se partage mal : stress, manque de sommeil, multitâche et surcharge d'informations la réduisent. Un employé qui gère simultanément une deadline projet, 200 emails non lus et un appel téléphonique inattendu n'a tout simplement pas les ressources cognitives nécessaires pour analyser critiquement une demande suspecte.

Les attaquants créent artificiellement la surcharge cognitive. Le visher qui appelle avec une urgence fabriquée (« votre compte a été compromis, il faut agir maintenant ») ne transmet pas seulement une fausse information — il active le mode de traitement d'urgence du cerveau, qui privilégie la rapidité d'action au détriment de l'analyse. L'email de phishing qui arrive pendant une réunion importante sera traité en mode « multi-tâche » avec une attention réduite. Le prétexte qui combine autorité et urgence (« le DG a besoin de ce virement avant 17h ») crée une double pression qui réduit drastiquement la capacité de jugement.

Cette réalité a une implication directe pour la défense : les processus de sécurité qui reposent sur la vigilance individuelle sont structurellement fragiles. Un processus robuste est un processus qui fonctionne même quand l'individu est fatigué, stressé ou distrait — c'est-à-dire un processus qui impose des vérifications automatiques (callback, double validation) plutôt que de compter sur l'analyse critique de chaque demande.

## 2.5 Persuasion et manipulation : le continuum éthique

La distinction entre persuasion et manipulation n'est pas binaire — c'est un continuum. À une extrémité, la persuasion légitime : un commercial qui argumente sur les mérites de son produit, un manager qui motive son équipe, un médecin qui convainc un patient de suivre un traitement. À l'autre extrémité, la coercition : menaces, chantage, violence. Entre les deux, un spectre de pratiques dont la légitimité dépend du contexte, de l'intention et du consentement.

L'influence se situe au milieu de ce spectre : elle oriente le comportement de l'autre en utilisant des leviers psychologiques, sans que l'autre soit nécessairement conscient de ces leviers. La manipulation va plus loin : elle oriente le comportement de l'autre contre ses propres intérêts, en exploitant des vulnérabilités cognitives ou émotionnelles, souvent avec un élément de tromperie.

Pour le praticien de social engineering, cette distinction a des implications concrètes. Le red teamer utilise la manipulation dans un cadre autorisé et borné : les mêmes techniques, utilisées par un attaquant réel, constituent des délits. Le formateur en sensibilisation utilise la compréhension de la manipulation pour enseigner la détection. L'analyste en contre-ingénierie sociale utilise la connaissance des leviers pour identifier les tentatives en cours. Dans tous les cas, la compréhension profonde des mécanismes est un prérequis — mais la façon dont cette compréhension est utilisée détermine si le praticien est du côté de la défense ou de l'attaque.

[^milgram]: S. A. Haslam, S. Loughnan et G. Perry, [Meta-Milgram: An Empirical Synthesis of the Obedience Experiments](https://pmc.ncbi.nlm.nih.gov/articles/PMC3976349), PLOS ONE, 2014.
[^usb]: M. Tischer et al., [Users Really Do Plug in USB Drives They Find](https://research.google/pubs/users-really-do-plug-in-usb-drives-they-find/), IEEE Symposium on Security and Privacy, 2016.
[^ego]: K. D. Vohs et al., [A Multisite Preregistered Paradigmatic Test of the Ego-Depletion Effect](https://pubmed.ncbi.nlm.nih.gov/34520296/), Psychological Science, 2021.

---
