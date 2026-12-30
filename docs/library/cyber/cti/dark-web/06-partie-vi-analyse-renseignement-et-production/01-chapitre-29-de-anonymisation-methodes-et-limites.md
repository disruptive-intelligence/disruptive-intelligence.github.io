---
title: 'Chapitre 29 — Dé-anonymisation : méthodes et limites'
source: Cyber/01 CTI & renseignement/Menace cyber/Dark Web.md
note: Dark Web
up:
- - Dark Web
  - ../index.md
- - Partie VI — ANALYSE, renseignement et production
  - index.md
---

La **dé-anonymisation** — associer un pseudonyme dark web à une identité réelle — est l'un des Graal de l'investigation. Elle est possible, mais rarement facile. Ce chapitre cartographie les méthodes, leurs limites, et les principes de calibration.

## 29.1 Les grandes catégories d'attaque

**Attaques contre le réseau Tor**. Aucune affaire connue ne repose sur un chiffrement cassé. L'**analyse temporelle**, elle, a servi : surveillance de relais et concours d'un opérateur télécom dans l'affaire Boystown (§5.4). Elle demande un État, du temps et une cible joignable en permanence. Pour l'analyste CTI privé, cette voie est fermée.

**Erreurs d'OPSEC**. Voie principale d'attribution historique. Un acteur qui réutilise un pseudo entre monde réel et dark web, qui révèle des détails personnels, qui laisse des métadonnées dans ses fichiers — s'auto-dé-anonymise. C'est ainsi qu'Ulbricht et Cazes ont été identifiés. Majoritaire parmi les cas de dé-anonymisation documentés publiquement.

**Corrélation OSINT**. Reconstruction progressive d'une identité par agrégation. Un pseudo sur un forum, une adresse de contact, un profil réutilisé, un dépôt de code, un nom. Chaque étape réduit les candidats **et** peut introduire une erreur : une chaîne de cinq liens « probables » donne une conclusion fragile.

**Attaques applicatives**. Exploitation de failles d'un service .onion ou de comportements du navigateur de la cible pour faire leaker l'IP réelle. Les **NIT** (Network Investigative Techniques) policières — Ch.30 — en sont l'incarnation.

**Attaques financières**. Traçage blockchain qui remonte jusqu'à un off-ramp KYC. Ch.31.

**Attaques humaines**. Infiltration, informateurs, coopération sous pression de pairs arrêtés. Réservé aux forces de l'ordre mais structurant dans les grandes opérations (Operation Bayonet, Cronos).

## 29.2 Les signaux d'auto-dé-anonymisation

Les acteurs se trahissent souvent par patterns observables. Les plus fréquents :

**Réutilisation de pseudonymes**. Un acteur utilise le même pseudo ou une variation proche entre dark web et clearnet. Le pseudo apparaît sur GitHub, forums publics, réseaux sociaux, jeux en ligne. Chaque occurrence ajoute des données.

**Métadonnées dans fichiers publiés**. Documents PDF/DOCX avec champ « auteur » renseigné du nom réel. Photos avec données EXIF (GPS, appareil photo, horodatage). Captures d'écran avec notifications, onglets, langue du système, niveau de batterie ou fond d'écran.

**Fuseau horaire révélé**. Patterns d'activité cohérents avec un fuseau unique. Un acteur prétendument « américain » actif exclusivement entre 10h et 22h MSK vit probablement près de ce fuseau, ou veut le faire croire.

**Langue maternelle révélée**. Tournures, fautes, idiomes trahissent la langue native. Analyse stylométrique automatisée peut corréler multiples pseudos.

**Détails personnels involontaires**. Mentions de villes, d'événements locaux, de traditions culturelles, de sports préférés — chaque détail contraint l'espace d'identification.

**Infrastructure partagée**. Même adresse email jetable pour multiple comptes. Même serveur XMPP. Même registrar/hébergeur pour projets publics et projets clandestins.

**PGP keys stables**. Une clé PGP peut persister sur des années et traverser plusieurs pseudos. Elle est un identifiant fort **si** des messages signés l'accompagnent (§26.1).

**Photos personnelles leaked**. Par vanité, opportunisme, ou sexting, certains acteurs partagent des photos d'eux-mêmes. Reverse image search peut identifier.

**Comptes bancaires / crypto liés au vrai nom**. Les échanges KYC ou les cartes bancaires utilisées pour payer infrastructure exposent l'identité.

**Machine infectée par un stealer**. Des criminels se font voler leurs propres données : leurs identifiants de forum apparaissent alors dans un log, à côté de leur messagerie personnelle. Des chercheurs et des polices ont identifié des auteurs ainsi. Un log peut aussi être fabriqué : à recouper.

**Base de forum publiée**. Les fuites de RaidForums, BreachForums et d'autres ont livré courriels, IP et messages privés. Une IP de 2019 sans VPN vaut parfois plus que des années d'observation.

## 29.3 La stylométrie

L'**analyse stylométrique** est l'étude des patterns stylistiques d'un auteur. Appliquée au dark web, elle permet :

- De corréler plusieurs pseudos comme appartenant au même auteur.
- Parfois d'orienter vers une région linguistique (locuteur natif russe ? arabophone ?).
- Exceptionnellement d'associer un texte dark web à un auteur connu (publications académiques, articles, posts publics).

**Techniques** :

- **Analyse de fréquence lexicale** : mots caractéristiques, vocabulaire.
- **Patterns syntaxiques** : structures de phrase, ponctuation, usage majuscules.
- **Fautes récurrentes** : erreurs grammaticales systématiques révélant langue maternelle.
- **Idiomes et expressions** : tournures idiomatiques spécifiques.
- **Métriques informatiques** : n-grams de caractères, distribution de longueur de phrase, type-token ratio.

**Ce que l'IA change, dans les deux sens** :

- les modèles de langage rapprochent des textes courts et multilingues mieux que les outils classiques ;
- ils permettent aussi de **réécrire** un message : style lissé, fautes effacées, accent imité. L'absence de fautes ne dit plus rien, et des fautes « typiques » s'achètent en une consigne ;
- la **traduction automatique** produit des tournures qui passent pour un accent.

La stylométrie garde sa valeur sur les textes anciens, longs et spontanés.

**Outils** :

- **Signature** (logiciel académique ancien).
- **JGAAP** (Java Graphical Authorship Attribution Program).
- **Stylo** (R package).
- Solutions commerciales dédiées pour grandes entreprises.

**Limites** :

- **Besoin d'un corpus suffisant** : idéalement plusieurs milliers de mots par pseudo, et des textes de même genre (une annonce ne se compare pas à une dispute).
- **Fragilité face à modification intentionnelle** : un acteur conscient peut altérer son style.
- **Biais des outils** : beaucoup entraînés sur littérature anglophone, moins fiables sur langues peu documentées.
- **Conclusions probabilistes** : stylométrie fournit un scoring de similarité, jamais une identification certaine.

## 29.4 L'attribution technique versus attribution personnelle

Distinction fondamentale :

**Attribution technique** : associer un ensemble d'activités à un même acteur (ou cluster d'acteurs coordonnés), sans identifier son identité civile. On sait que « aero_source », « aerosrc », « aero_src » sont probablement un même individu, sans savoir qui il est dans la vie réelle. Utile pour le suivi, la priorisation, la threat intelligence.

**Attribution personnelle** : identifier l'identité civile de l'acteur (nom, localisation, état civil). Beaucoup plus difficile, réservé aux cas aboutis. Nécessaire pour action coercitive (arrestation, poursuite).

Pour l'analyste CTI privé, **l'attribution technique est presque toujours l'objectif réaliste**. L'attribution personnelle relève des forces de l'ordre et des services de renseignement. Le rôle du privé est de fournir la matière à l'attribution personnelle, pas de la produire directement.

## 29.5 Niveaux de confiance en dé-anonymisation

Deux questions séparées : **à quel point est-ce probable ?** et **sur quoi repose ce jugement ?**

**Probabilité**, échelle britannique PHIA, à trous volontaires[^phia] :

| Terme | Intervalle |
|---|---|
| Très faible chance | 0-5 % |
| Très improbable | 10-20 % |
| Improbable | 25-35 % |
| Possibilité réaliste | 40 à moins de 50 % |
| Probable | 55-75 % |
| Très probable | 80-90 % |
| Quasi certain | 95-100 % |

**Confiance** (faible, modérée, élevée) : qualité, indépendance et accord des sources. « Probable, confiance faible » est une phrase normale.

**Appliquée à un pseudonyme**, cette échelle donne des repères concrets. **Quasi certain** suppose une preuve directe : même clé privée démontrée sur deux comptes, aveu corroboré, matériel saisi. Même une donnée KYC ne suffit pas seule, car il existe des comptes prêtés, des identités volées et des mules.

On écrit **très probable** quand plusieurs indices **indépendants** convergent, par exemple un paiement, une infrastructure et une erreur personnelle. **Probable** correspond à une convergence incomplète, où plusieurs candidats restent plausibles. La **possibilité réaliste** est une piste à travailler, pas à écrire en titre. Et quand les données ne permettent même pas de formuler une hypothèse crédible, on dit que c'est **indéterminé**, sans remplir le vide.

**Piège** : style, fuseau et langue ne sont **pas** trois indices indépendants. Un russophone les réunit tous, comme des millions de personnes.

## 29.6 Fil rouge — DARKSTREAM

attribution technique confirmée, personnelle partielle

> **🌐 DARKSTREAM — Épisode 17 : état de l'attribution**
>
> Synthèse attribution DARKSTREAM au moment du rapport final :
>
> **Attribution technique** :
>
> - aero_source (IndustrialLeaks) et aerosrc (XSS) : même acteur, **quasi certain, confiance élevée** (messages signés avec la même clé privée).
> - aero_src (Exploit.in) : même acteur, **probable, confiance modérée** (clé affichée sans message signé, style proche).
> - Actif depuis environ 2 ans, profil de courtier intermédiaire.
> - Aucun lien étatique **observé**, ce qui ne prouve pas son absence.
>
> **Attribution personnelle** : non établie.
>
> - Russophone : **très probable**, confiance modérée.
> - Localisation : fuseau de Moscou **probable** ; en déduire un pays serait hasardeux.
> - Âge et genre : **non déterminés**. Rien d'observable ne permet de les estimer sérieusement.
> - **Aucun nom**. Lucas décrit un profil, pas un individu, et n'écrit aucun nom « au cas où ».
>
> **Communication à la DGSI** : la DGSI reçoit le dossier technique complet. Elle dispose de capacités additionnelles (réquisitions aux plateformes d'échange, coopération européenne, entraide judiciaire). La coopération opérationnelle avec la Russie, elle, est pratiquement à l'arrêt depuis 2022. Ces capacités peuvent permettre de pousser plus loin l'attribution personnelle, mais Athéna n'en sera pas informée.
>
> **Pour Vectris** : l'attribution technique suffit pour l'action défensive (monitoring, durcissement, communication). L'attribution personnelle, même si elle advenait, ne changerait pas immédiatement les actions. Elle pourrait servir ultérieurement pour d'éventuelles poursuites civiles internationales (longues, coûteuses, et souvent sans effet si l'intéressé reste en Russie ; un voyage à l'étranger a toutefois perdu plus d'un cybercriminel).

[^phia]: College of Policing, [échelle de probabilité PHIA](https://www.college.police.uk/app/intelligence-management/analysis/delivering-effective-analysis).

---
