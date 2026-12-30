---
title: 'Chapitre 7 — Vishing : l''arme de la voix'
source: Cyber/02 OSINT/Facteur humain/HUMINT & social engineering.md
note: HUMINT & social engineering
up:
- - HUMINT & social engineering
  - ../index.md
- - Partie II — Social engineering numérique
  - index.md
---

## 7.1 Pourquoi le vishing est plus dangereux que le phishing

Le vishing (*voice phishing*) est passé en deux ans du statut de technique secondaire à celui de vecteur majeur. Dans les enquêtes de Mandiant en 2025, il est le deuxième vecteur initial (11 %), et le premier dans les compromissions d'environnements cloud (23 %).[^mtrends-2]

Il est souvent le point de départ d'une extorsion : l'appel ne vise pas l'argent directement, mais un accès SSO qui ouvre toutes les applications. Et il trouve des équipes peu entraînées, puisque la plupart des programmes de sensibilisation ne simulent que l'email.

Plusieurs facteurs expliquent son efficacité.

La voix crée un lien personnel et immédiat. Un email est un objet passif que le destinataire peut analyser à son rythme, comparer avec des exemples connus, transférer à un collègue pour avis. Un appel téléphonique est une interaction en temps réel qui engage émotionnellement le destinataire et ne lui laisse pas le temps de la réflexion distanciée.

La pression est exercée en temps réel. L'attaquant ajuste son discours en fonction des réponses de la cible : s'il perçoit une hésitation, il renforce l'urgence ; s'il perçoit de la méfiance, il change d'angle ; s'il perçoit de la coopération, il escalade. Cette adaptabilité en temps réel est impossible par email.

L'autorité vocale est puissante. Un ton assuré, un vocabulaire technique maîtrisé, un rythme de parole contrôlé projettent une autorité que le texte reproduit difficilement. Une nuance tirée de Milgram est utile en défense : quand l'expérimentateur donnait ses consignes par téléphone au lieu d'être dans la pièce, l'obéissance tombait de 65 % à environ 20 %.[^milgram-2] La distance rend le refus plus facile. Il suffit souvent d'une phrase prête d'avance : « Je raccroche et je vous rappelle par le standard. »

La documentation est plus difficile. Un email suspect peut être transféré au SOC pour analyse (headers, URLs, pièces jointes). Un appel laisse peu de traces : numéro affiché, heure, durée, journaux de la téléphonie d'entreprise. S'il arrive sur le téléphone personnel, l'entreprise n'a rien. Le signalement repose sur le récit de l'employé : noter tout de suite l'heure, le numéro, le prénom donné, les questions posées et les pages ouvertes pendant l'appel.

## 7.2 Les prétextes classiques du vishing

Les prétextes de vishing les plus efficaces exploitent des situations où un appel téléphonique est attendu ou normal.

**Le support IT.** « Bonjour, je suis Paul de l'équipe support informatique. Nous avons détecté une activité suspecte sur votre compte — je dois vérifier quelques informations avec vous pour sécuriser votre accès. » Ce prétexte est redoutablement efficace parce qu'il combine autorité (IT), urgence (activité suspecte) et bienveillance (sécuriser votre compte). En 2026, la version la plus observée est la « mise à jour obligatoire de votre MFA » ou « l'enregistrement de votre passkey » (7.6).

**Le prestataire ou fournisseur.** Après avoir identifié le prestataire IT par OSINT, l'attaquant se présente comme un technicien de ce prestataire pour une intervention planifiée ou d'urgence. La crédibilité est renforcée par la connaissance du nom du prestataire, du contrat en cours, des interlocuteurs habituels.

**La direction.** « Bonjour, je suis l'assistante de Marc Tessier. Il est en déplacement et il a besoin que vous fassiez un virement urgent — je vous envoie les coordonnées par email. » La combinaison appel + email (social engineering multi-canal, détaillé au Ch.8) renforce la crédibilité.

**Le recruteur.** Approche LinkedIn suivie d'un appel : « Suite à votre profil que j'ai trouvé très intéressant, j'ai une opportunité confidentielle à vous présenter. » Ce prétexte est le vecteur préféré des groupes APT comme Lazarus (opération « Dream Job ») et des services de renseignement pour l'élicitation (voir Ch.3 et Ch.17).

## 7.3 Techniques vocales

La voix est un outil qui se travaille. Les red teamers expérimentés maîtrisent plusieurs techniques vocales qui augmentent l'efficacité du vishing.

**Le matching de ton.** Adapter son registre au profil de la cible : formel et technique avec un ingénieur, chaleureux et empathique avec une réceptionniste, directif et pressé avec un cadre. Le ton doit être cohérent avec le prétexte — un technicien IT qui parle comme un commercial ou un DG qui parle comme un stagiaire crée une dissonance cognitive qui active la vigilance.

**Le name-dropping.** Mentionner des noms de personnes réelles de l'organisation (collectés par OSINT) est l'un des marqueurs de crédibilité les plus puissants. « Frédéric Morin m'a demandé de vous appeler » ou « j'ai vu avec Lucie Ferraro hier » crée un lien implicite avec l'organisation qui désarme la méfiance.

**Le « oui building ».** Commencer par des questions auxquelles la réponse est évidemment « oui » (« c'est bien le poste de [nom] ? », « vous êtes bien dans le service [service] ? ») avant d'escalader vers la demande réelle. Chaque « oui » renforce l'engagement de la cible dans la conversation (principe d'engagement et de cohérence, Ch.2).

**Le silence stratégique.** Après avoir posé une question sensible, ne pas combler le silence. La plupart des gens sont mal à l'aise avec le silence dans une conversation téléphonique et le comblent en parlant — souvent en fournissant plus d'information que ce qui leur était demandé. Le silence est l'une des techniques d'élicitation les plus sous-estimées.

## 7.4 Caller ID spoofing

Le caller ID spoofing permet à l'attaquant d'afficher un numéro de téléphone arbitraire sur l'écran de la cible. Des services en ligne (SpoofCard, SpoofTel — attention, l'usage est réglementé dans de nombreuses juridictions et interdit pour fraude) et des services VoIP configurables ont longtemps permis de simuler le numéro du standard, du prestataire ou d'un supérieur. C'est devenu plus difficile en France, sans disparaître.

**L'authentification des numéros.** Aux **États-Unis**, le protocole STIR/SHAKEN (*Secure Telephony Identity Revisited / Signature-based Handling of Asserted information using toKENs*) est déployé depuis 2021. L'opérateur d'origine signe l'appel, l'opérateur d'arrivée vérifie la signature.

En **France**, le mécanisme d'authentification des numéros (MAN), issu de la loi du 24 juillet 2020, repose sur le même principe : un appel mal signé doit être coupé. Généralisé depuis octobre 2024, il ne couvrait au départ que les numéros fixes en pratique. Depuis le 1er janvier 2026, un appel venant de l'étranger avec un 06 ou 07 non authentifié s'affiche en numéro masqué.

Le dispositif reste imparfait. Les signalements d'usurpation reçus par l'Arcep sont passés de 531 en 2023 à plus de 19 000 en 2025, et l'autorité a ouvert en janvier 2026 une enquête visant l'ensemble des opérateurs.[^man] Une mesure complémentaire concerne les numéros qui n'appellent jamais : depuis juin 2026, les banques testent avec les opérateurs le blocage des appels émis depuis des numéros réservés à la réception, comme ceux d'opposition.[^osmp]

**Ce que cela ne règle pas** : un appel depuis un vrai numéro loué par l'attaquant, un appel par messagerie (WhatsApp, Teams), un opérateur peu rigoureux. La règle reste de ne jamais agir sur la base d'un appel entrant, et de rappeler sur un numéro de référence connu (annuaire interne, site officiel).

## 7.5 Le vishing AI-enabled : deepfake vocal

Le clonage vocal est devenu banal : quelques secondes à quelques minutes d'enregistrement suffisent à des services commerciaux ou à des modèles libres. L'oreille n'est plus un contrôle. Dans deux petites études de 2026, les participants ont fait moins bien que le hasard : 37,5 % de bonnes réponses en situation de vishing pour la première, et une parole entièrement synthétique prise le plus souvent pour une vraie voix dans la seconde.[^voix]

Plusieurs affaires publiques permettent de voir comment ces trucages sont réellement employés.

**Arup, Hong Kong, janvier 2024.** Un employé du bureau de Hong Kong exécute 15 virements, pour 200 millions de dollars de Hong Kong (environ 25 millions de dollars), après une visioconférence où apparaissaient le directeur financier et des collègues. D'après la police locale, il s'agissait pour l'essentiel de vidéos préparées à partir d'images publiques, avec très peu d'échanges, et non d'un trucage en temps réel de tous les participants.[^arup]

**Un groupe industriel français, 2025.** Un responsable de site reçoit une visioconférence avec le visage et la voix de son dirigeant, puis une demande de virement pour une acquisition. La demande lui paraît anormale : il raccroche et vérifie par la voie habituelle.[^dgsi117-2]

**New York, novembre 2026.** Trois personnes sont inculpées pour avoir imité la voix, parfois l'image, de PDG, puis celle d'avocats chargés de guider les virements. Le montant avancé par l'accusation est de 129 millions de dollars.[^sdny]

**Ce que ces cas ont en commun** : le trucage ne sert qu'à l'entrée en matière. Ce qui trahit l'attaque est la demande elle-même (virement inhabituel, secret, urgence, canal inhabituel), pas un défaut de l'image.

Les défenses sont encore immatures. Les détecteurs de deepfake existent, mais leurs performances chutent hors du laboratoire (bruit, compression téléphonique, outils de synthèse plus récents que ceux de l'entraînement).[^detecteurs] La défense la plus efficace reste procédurale : pour toute demande sensible (virement, reset de credentials, communication d'informations confidentielles), imposer une vérification out-of-band (callback sur numéro connu, confirmation par un second canal, validation hiérarchique). La technologie seule ne suffit pas — le processus est la dernière ligne de défense.

## 7.6 Le faux support informatique, version 2026

C'est aujourd'hui le scénario le plus coûteux pour une entreprise équipée d'un portail SSO. Google a documenté plusieurs groupes d'extorsion qui le pratiquent, avec des appelants recrutés pour cela.[^blackfile][^shsaas]

**Déroulement observé :**

1. Appel au salarié, souvent sur son **téléphone personnel**, par quelqu'un qui se dit du support interne.
2. Motif : mise à jour obligatoire du MFA ou passage aux passkeys.
3. Le salarié est guidé vers une page au nom de l'entreprise, qui relaie en direct ce qu'il saisit vers le vrai portail.
4. L'attaquant obtient une session et **enregistre aussitôt son propre appareil** comme second facteur.
5. Il supprime les emails d'alerte (« nouvelle méthode de sécurité ajoutée ») et copie les données des applications reliées au SSO.
6. L'extorsion arrive par message, parfois depuis un compte interne détourné.

Cette suite se coupe à plusieurs endroits, et les mesures n'ont pas toutes la même force.

La plus efficace est une **authentification liée au domaine** (clé FIDO2, passkey), car la page relais ne reçoit alors rien d'utilisable. Il faut aussi retirer SMS, appel et simple notification des méthodes de secours, sinon l'attaquant demande de passer par là. Vient ensuite l'**ajout d'un second facteur limité aux appareils gérés**, avec une vérification renforcée, qui bloque l'étape 4.

Une **règle connue de tous** fait le reste : le support n'appelle jamais pour faire saisir un mot de passe, un code ou enregistrer une clé. En cas d'appel, on raccroche et l'on ouvre un ticket.

La **détection** arrive en dernier recours. Les signaux à surveiller sont l'ajout d'un facteur précédé d'échecs ou d'abandons, une même adresse IP qui enregistre plusieurs utilisateurs, la suppression des alertes de sécurité dans la boîte et la lecture massive de fichiers par un script.

[^mtrends-2]: Mandiant, [M-Trends 2026](https://cloud.google.com/security/resources/m-trends), rapport sur les enquêtes de 2025.
[^milgram-2]: S. A. Haslam, S. Loughnan et G. Perry, [Meta-Milgram: An Empirical Synthesis of the Obedience Experiments](https://pmc.ncbi.nlm.nih.gov/articles/PMC3976349), PLOS ONE, 2014.
[^man]: Arcep, [Protection des consommateurs, 29 janvier 2026](https://www.arcep.fr/actualites/actualites-et-communiques/detail/n/protection-des-consommateurs-290126.html) et [Plan de numérotation, 2 décembre 2025](https://www.arcep.fr/actualites/actualites-et-communiques/detail/n/plan-de-numerotation-021225.html).
[^osmp]: Observatoire de la sécurité des moyens de paiement, [Rapport annuel 2025](https://www.banque-france.fr/system/files/2026-09/Rapport_2025_de_l_OSMP.pdf), septembre 2026, p. 24 à 35 ; [communiqué](https://www.banque-france.fr/system/files/2026-09/Communique_de_presse_du_rapport_2025.pdf).
[^voix]: [Étude de 2026 sur des voix synthétiques en situation de vishing](https://arxiv.org/abs/2602.20061) (22 participants) et [étude de 2026 sur la détection de la parole synthétique](https://arxiv.org/abs/2605.28064) (47 participants). Petits échantillons : ordre de grandeur, pas statistique générale.
[^arup]: CFO Dive, [Scammers siphon $25M from engineering firm Arup via AI deepfake "CFO"](https://www.cfodive.com/news/scammers-siphon-25m-engineering-firm-arup-via-ai-deepfake-cfo/716501/), mai 2024 ; South China Morning Post, [Arup confirmed as victim of HK$200 million deepfake scam](https://scmp.com/news/hong-kong/law-and-crime/article/3263151/uk-multinational-arup-confirmed-victim-hk200-million-deepfake-scam-used-digital-version-cfo-dupe).
[^dgsi117-2]: DGSI, [Flash ingérence n° 117, Risques associés à l'usage de l'intelligence artificielle dans le monde professionnel](https://www.dgsi.interieur.gouv.fr/sites/dgsi/files/medias/documents/2025-12/Flash_117_0.pdf), décembre 2025.
[^sdny]: South China Morning Post, [US accuses trio of using AI to impersonate CEOs and lawyers to steal US$129 million](https://www.scmp.com/news/world/united-states-canada/article/3373511/us-accuses-trio-using-ai-impersonate-ceos-and-lawyers-steal-us129-million), novembre 2026 ; [ITV News](https://www.itv.com/news/2026-11-06/3-charged-in-scheme-to-use-ai-to-mimic-ceos-to-steal-129-million). Les personnes poursuivies sont présumées innocentes.
[^detecteurs]: [Étude sur la robustesse des détecteurs de deepfakes hors laboratoire](https://arxiv.org/abs/2507.21905), 2025.
[^blackfile]: Google Threat Intelligence, [BlackFile vishing extortion operation](https://cloud.google.com/blog/topics/threat-intelligence/blackfile-vishing-extortion-operation), 15 mai 2026, et [UNC6671 targets financial services and enterprise cloud environments](https://cloud.google.com/blog/topics/threat-intelligence/unc6671-targets-financial-services-and-enterprise-cloud-environments), 6 août 2026.
[^shsaas]: Mandiant, [Expansion of ShinyHunters-branded SaaS data theft](https://cloud.google.com/blog/topics/threat-intelligence/expansion-shinyhunters-saas-data-theft) et [guide de défense associé](https://cloud.google.com/blog/topics/threat-intelligence/defense-against-shinyhunters-cybercrime-saas), 30 janvier 2026.

---
