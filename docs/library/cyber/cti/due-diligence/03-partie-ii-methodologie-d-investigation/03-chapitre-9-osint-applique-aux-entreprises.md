---
title: Chapitre 9 — OSINT appliqué aux entreprises
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Due diligence.md
note: Due diligence
up:
- - Due diligence
  - ../index.md
- - Partie II — Méthodologie d'investigation
  - index.md
---

**Objectifs.** Comprendre les principes du renseignement en sources ouvertes ; maîtriser les techniques de recherche avancée ; exploiter les documents publics, les sites web et leurs archives, les données techniques des noms de domaine, les offres d'emploi, les réseaux professionnels et l'imagerie ; reconstituer une chronologie et repérer des signaux faibles ; protéger ses propres recherches ; rester dans les limites légales.

**Prérequis.** Chapitres 0.6, 6 et 8.

> ➜ **Pour aller plus loin.** Ce chapitre présente l'OSINT dans la perspective de la due diligence d'entreprise. Le cours **OSINT Mastery** approfondit les techniques, les outils et la sécurité opérationnelle.

> 🎯 **Livrable du chapitre.** Une **fiche OSINT** sur une entreprise : présence en ligne, historique du site, implantations vérifiées, signaux tirés des offres d'emploi et des réseaux professionnels, chronologie des événements clés, avec la source et la date de chaque élément.

## 9.1 Principes et cycle de l'OSINT

**L'OSINT** (*Open Source Intelligence*) consiste à produire du renseignement à partir d'informations **légalement accessibles au public** : sites web, registres, presse, réseaux sociaux publics, imagerie, données techniques. Il se distingue de l'obtention d'informations confidentielles, qui suppose l'accès à des documents ou à des personnes en dehors de tout cadre public.

**Le cycle du renseignement** structure le travail :

1. **Orientation** : quelles questions (la matrice du chapitre 8) ;
2. **Collecte** : recherche et capture des informations ;
3. **Traitement** : tri, traduction, normalisation, élimination des doublons ;
4. **Analyse** : évaluation, recoupement, interprétation ;
5. **Diffusion** : restitution sous une forme utile au décideur ;
6. **Retour** : les résultats modifient les questions, et le cycle recommence.

> ⚠️ **Piège.** Confondre « accessible » et « public ». Une information accessible grâce à une erreur de configuration (un dossier partagé non protégé, un espace client sans mot de passe) n'est pas une source ouverte : y accéder peut constituer un accès frauduleux (chapitre 6).

## 9.2 Moteurs de recherche et opérateurs avancés

Les moteurs de recherche indexent une partie seulement du web, classent les résultats selon des critères qui leur sont propres, et personnalisent les réponses selon l'utilisateur. Une recherche professionnelle exige donc **plusieurs moteurs**, des **opérateurs** et une **session neutre** (non connectée, sans historique).

**Les opérateurs les plus utiles** (leur disponibilité varie selon les moteurs et évolue dans le temps) :

| Opérateur | Effet | Exemple |
|---|---|---|
| `"..."` | Expression exacte | `"Caspian Gate Trading"` |
| `site:` | Limiter à un site ou un domaine | `site:gov.pt "Tejo Fluidos"` |
| `filetype:` | Limiter à un type de fichier | `"Tejo Fluidos" filetype:pdf` |
| `intitle:` | Mot dans le titre de la page | `intitle:"relatório e contas" Tejo` |
| `inurl:` | Mot dans l'adresse | `inurl:concurso Tejo` |
| `-` | Exclure un mot | `"Seitkali" -football` |
| `OR` | L'un ou l'autre | `"Seitkali" OR "Сейткали"` |
| `before:` / `after:` | Limiter dans le temps (selon le moteur) | `"Tejo Fluidos" after:2021-01-01` |

**Combiner les langues et les écritures.** Une personne russe, kazakhe ou chinoise peut apparaître sous plusieurs graphies latines et dans son écriture d'origine. Un nom portugais composé peut être abrégé de plusieurs façons. Les recherches doivent couvrir ces variantes (chapitre 11).

**Utiliser plusieurs moteurs.** Les moteurs n'indexent pas les mêmes contenus. Pour certaines zones, les moteurs locaux sont incontournables : moteurs russes pour l'espace russophone, moteurs chinois pour la Chine.

> 🗓 **Vérifié le 08/10/2026** — Google a supprimé en 2024 l'accès aux pages en cache via l'opérateur `cache:`. Pour consulter une version antérieure d'une page, il faut recourir aux services d'archivage (9.4).

## 9.3 Les documents publics

Les entreprises et les administrations publient de nombreux documents : rapports annuels, présentations aux investisseurs, plaquettes commerciales, réponses à des appels d'offres, rapports d'impact, études d'impact environnemental, décisions d'autorisation. Une recherche par type de fichier (`filetype:pdf`, `filetype:xlsx`) fait souvent apparaître des documents peu visibles.

**Les métadonnées** d'un document (auteur, organisation, logiciel, dates de création et de modification) peuvent révéler des informations utiles : un document « de Tejo » créé par un employé d'un cabinet de conseil, ou une date de création postérieure à la date affichée. Elles doivent être interprétées avec prudence : elles sont facilement modifiables et souvent incomplètes.

## 9.4 Les sites web, leurs archives et leurs traces techniques

**Le site de l'entreprise** est une source primaire déclarative : activité revendiquée, implantations, références clients, équipe dirigeante, mentions légales (qui doivent indiquer en France la dénomination, la forme, le capital, le siège, le numéro d'immatriculation). Une incohérence entre les mentions légales et le registre est un signal.

**Les archives web.** Des services d'archivage (Internet Archive et sa *Wayback Machine*, archive.today) conservent des versions antérieures de nombreux sites. Ils permettent de voir comment une entreprise se présentait il y a cinq ans, quels dirigeants elle affichait, quelles références elle revendiquait, et de récupérer une page supprimée. Ces services ne capturent pas tout, et ils peuvent connaître des interruptions ; une page absente des archives ne prouve rien.

**Les données techniques des noms de domaine :**

| Donnée | Ce qu'elle peut révéler | Limite |
|---|---|---|
| Informations d'enregistrement du domaine (WHOIS, désormais complété par le protocole RDAP) | Date de création du domaine, registraire, parfois titulaire | Depuis le RGPD, les données personnelles des titulaires sont généralement masquées |
| Historique des enregistrements DNS | Changements d'hébergement, liens avec d'autres sites | Accessible surtout via des services spécialisés |
| Registres publics de certificats de sécurité (*certificate transparency*) | Sous-domaines et services associés à un domaine | Données techniques, à interpréter |

> 🚩 **Signal d'alerte.** Une entreprise qui se présente comme « fondée en 2005 » avec « des centaines de références internationales », mais dont le nom de domaine a été créé il y a six mois et dont le site n'apparaît dans aucune archive avant cette date.

## 9.5 Offres d'emploi et réseaux professionnels

**Les offres d'emploi** sont l'une des sources les plus riches et les plus sous-estimées. Elles révèlent :

- **les projets** : ouverture d'un site, lancement d'un produit, entrée sur un marché (« responsable de production pour notre nouvelle usine de … ») ;
- **les difficultés** : recrutement d'un responsable du recouvrement, d'un directeur de la restructuration, rotation élevée sur certains postes ;
- **les technologies** utilisées, les certifications visées, les outils de conformité.

**Les réseaux professionnels** permettent de reconstituer les équipes, les parcours des dirigeants, les départs récents de personnes clés, les liens entre entreprises. Leur usage obéit à trois règles :

1. **Respecter les conditions d'utilisation** de la plateforme et le RGPD : pas de collecte automatisée massive, pas de faux profil (chapitre 6).
2. **Ne pas alerter la cible** : certaines plateformes signalent les consultations de profil ; on consulte sans être connecté ou en mode privé.
3. **Traiter les profils comme des déclarations** : les titres, dates et diplômes sont saisis par la personne elle-même et doivent être vérifiés (chapitre 22).

**Estimer un effectif.** Le nombre de profils déclarant travailler pour une entreprise donne un ordre de grandeur, souvent biaisé (cadres et fonctions commerciales surreprésentés, ouvriers sous-représentés, anciens salariés qui n'ont pas mis à jour leur profil). Il sert à repérer une incohérence majeure, pas à fixer un chiffre.

## 9.6 Implantations, imagerie et publications techniques

**Vérifier l'existence physique d'un site.** Les services d'imagerie satellitaire grand public (et leurs historiques) et les vues au niveau de la rue permettent de vérifier qu'une usine, un entrepôt ou un bureau existe à l'adresse déclarée, d'en estimer la taille et l'activité apparente. Les images du programme européen Copernicus (satellites Sentinel) sont librement accessibles, avec une résolution suffisante pour suivre l'évolution de grandes installations.

> 💡 **Exemple.** Une société déclare exploiter « un entrepôt de 10 000 m² » à une adresse qui, sur l'imagerie, correspond à un immeuble de bureaux partagés. Ce n'est pas une preuve de fraude (l'entrepôt peut être ailleurs), mais c'est une question obligatoire.

**Les dates des images** doivent toujours être relevées : une image peut avoir plusieurs années.

**Les publications techniques** (brevets, articles, communications à des salons, normes, certifications) confirment ou infirment les compétences revendiquées.

## 9.7 Reconstituer une chronologie et repérer les signaux faibles

**La chronologie** est l'un des outils d'analyse les plus puissants. On place sur une même ligne de temps les événements issus de toutes les sources : immatriculations, changements de dirigeants ou d'actionnaires, déménagements, contrats, procédures, articles de presse, créations de domaines, recrutements. Les **coïncidences** apparaissent : un changement d'actionnaire juste avant un contrat public, une démission du directeur financier juste avant un retard de dépôt des comptes.

**Un signal faible** est une information isolée, ambiguë, qui ne signifie rien seule mais qui, combinée à d'autres, annonce un changement ou révèle un risque. La difficulté est de les **remarquer** sans leur accorder trop d'importance : un signal faible est toujours une piste (○), jamais une conclusion.

## 9.8 Protéger ses propres recherches

La sécurité opérationnelle (OPSEC) protège la mission, le client et l'analyste.

- **Séparer les environnements** : un profil de navigateur ou une machine virtuelle dédiés aux recherches, sans connexion aux comptes personnels ou professionnels habituels.
- **Ne pas laisser de traces exploitables** : pas de consultation connectée de profils qui signalent les visites ; pas de clic sur des liens envoyés par la cible ; prudence avec les liens raccourcis et les documents qui peuvent contenir des éléments de suivi.
- **Capturer immédiatement** ce qui est trouvé : une page peut disparaître (chapitre 11).
- **Protéger les données collectées** : stockage chiffré, accès restreint.

## 9.9 Les limites légales et éthiques

Tout ce qui précède s'inscrit dans le cadre du chapitre 6 : finalité et minimisation des données personnelles, respect des conditions d'utilisation, interdiction des faux profils, de l'intrusion et du recel. L'OSINT n'autorise pas à tout faire au motif que l'information est « en ligne ».

## Le fil rouge

> 🧵 **Fil rouge — lundi 9 novembre 2026.** Deux recherches OSINT occupent Léa.
>
> **Hydrolis GmbH.** Karim lui demande de comprendre ce que prépare le concurrent allemand. Léa repère sur des sites d'emploi polonais six offres publiées par Hydrolis en octobre, pour un « directeur d'usine », des « techniciens d'usinage » et un « responsable qualité », toutes basées près de Wrocław, où Hydrolis n'a aucun site connu. Un article de la presse économique locale mentionne l'achat d'un terrain dans une zone industrielle par une société dont l'adresse est celle du cabinet d'avocats habituel d'Hydrolis. Léa note : « ◐ Hydrolis prépare probablement l'ouverture d'une usine en Pologne. ○ Lien entre l'acquéreur du terrain et Hydrolis : à confirmer. »
>
> **Caspian Gate.** L'adresse déclarée dans la zone franche correspond, sur l'imagerie, à un grand immeuble de bureaux. Le site internet de Caspian Gate montre la photo d'un entrepôt ; une recherche d'image inversée retrouve la même photo sur le site d'un logisticien turc. Le nom de domaine a été créé quatorze mois plus tôt, alors que le site revendique « dix ans d'expérience en Asie centrale ». Karim commente : « Rien de tout cela ne prouve une fraude. Une jeune société peut utiliser une photo d'illustration. Mais trois incohérences sur la présentation, ça s'additionne. Tu les mets dans le tableau des questions à poser. »

## Erreurs fréquentes et faux sentiments de sécurité

| Erreur | Correction |
|---|---|
| Se limiter à un seul moteur et à une seule langue | Plusieurs moteurs, plusieurs langues, plusieurs graphies |
| Faire des recherches connecté à ses comptes habituels | Utiliser un environnement dédié et neutre |
| Croire qu'une page absente des archives n'a jamais existé | Les archives sont incomplètes |
| Prendre un profil professionnel pour une preuve | Le traiter comme une déclaration à vérifier |
| Ne pas noter la date d'une image satellitaire | Toujours relever la date de prise de vue |
| Surinterpréter un signal faible | Le classer comme piste et chercher à le corroborer |

## Bonnes pratiques

- ✅ **P0** — Travailler dans un environnement de recherche dédié, non connecté aux comptes personnels.
- ✅ **P0** — Capturer et dater immédiatement chaque élément trouvé.
- ✅ **P1** — Rechercher systématiquement dans plusieurs langues et graphies.
- ✅ **P1** — Vérifier l'existence physique des sites déclarés et dater les images.
- ✅ **P1** — Exploiter les offres d'emploi et les archives web dans toute recherche sur une entreprise.
- ✅ **P2** — Construire une chronologie unique rassemblant toutes les sources.

## Limites

L'OSINT ne voit que ce qui est publié. Les entreprises qui communiquent peu, les pays où l'information publique est rare et les activités volontairement dissimulées laissent peu de traces. Une recherche OSINT négative est une information sur la **visibilité** de la cible, pas sur son **innocence**.

## Exercice guidé

> 📝 **Exercice.** Une société de conseil se présente comme « cabinet international implanté à Londres, Dubaï et Singapour depuis 2010 ». Vous disposez de son site internet et de son nom. Proposez six vérifications OSINT, en indiquant pour chacune la source et ce qu'elle permettrait de confirmer ou d'infirmer.

**Corrigé (exemple).**

1. **Registre britannique** : existence de l'entité, date de constitution, administrateurs, comptes. Confirme ou infirme la présence à Londres depuis 2010.
2. **Registres de Dubaï et de Singapour** : existence d'entités correspondantes.
3. **Données d'enregistrement du nom de domaine et archives web** : date de création du domaine et premières versions du site, à comparer à « depuis 2010 ».
4. **Imagerie et vues de rue** des adresses affichées : bureaux réels ou centres d'affaires partagés.
5. **Réseaux professionnels** : nombre et ancienneté des personnes déclarant y travailler, cohérence avec un cabinet « international ».
6. **Presse et publications professionnelles** : mentions du cabinet, références revendiquées confirmées par les clients cités.

## Synthèse

- L'OSINT produit du renseignement à partir de sources **légalement** accessibles au public, selon un **cycle** structuré.
- Les **opérateurs** de recherche, les **langues** et les **moteurs multiples** élargissent la couverture.
- Les **sites web**, leurs **archives** et leurs **traces techniques** révèlent l'histoire réelle d'une entreprise.
- Les **offres d'emploi** et les **réseaux professionnels** sont des sources de signaux précieuses mais déclaratives.
- L'**imagerie** vérifie l'existence physique des sites ; sa date doit toujours être relevée.
- La **chronologie** fait apparaître les coïncidences ; les **signaux faibles** restent des pistes.
- La **sécurité opérationnelle** protège la mission ; le **droit** fixe les limites.

## Auto-évaluation

1. Pourquoi une information accessible par une erreur de configuration n'est-elle pas une source ouverte ?
2. Pourquoi utiliser plusieurs moteurs et plusieurs graphies ?
3. Que peut révéler la date de création d'un nom de domaine ?
4. Citez trois types d'informations qu'on peut tirer des offres d'emploi.
5. Pourquoi une recherche OSINT négative ne prouve-t-elle pas l'absence de risque ?

*Réponses : (1) parce que l'accès n'est pas autorisé et peut constituer un accès frauduleux ; (2) parce que les moteurs n'indexent pas les mêmes contenus et que les noms s'écrivent de plusieurs façons ; (3) une incohérence avec l'ancienneté revendiquée par l'entreprise ; (4) projets d'implantation, difficultés (recouvrement, restructuration), technologies et certifications ; (5) parce qu'elle mesure la visibilité publique de la cible, pas son comportement réel.*

---
