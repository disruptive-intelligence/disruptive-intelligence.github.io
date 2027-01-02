---
title: 'Chapitre 28 — OSINT pour l''IE : workflows spécifiques'
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Intelligence économique — Tome II, Savoir et anticiper.md
note: Intelligence économique — Tome II, Savoir et anticiper
up:
- - Intelligence économique — Tome II, Savoir et anticiper
  - ../index.md
- - 'Partie IV — Collecter : savoir chercher'
  - index.md
---

*Ce chapitre ne redouble pas le cours OSINT Mastery — il enseigne les workflows OSINT spécifiques à l'IE que le cours OSINT général ne couvre pas. Pour les techniques OSINT générales (Google Dorking, SOCMINT, GEOINT, investigation technique), voir le cours OSINT de la bibliothèque.*

## 28.1 La veille brevets comme outil de renseignement concurrentiel

Les brevets sont une des sources ouvertes les plus sous-estimées en IE, et pourtant l'une des plus riches. Un brevet publié révèle l'orientation de la R&D du déposant (dans quelle direction innove-t-il ?), ses marchés visés (dans quels pays dépose-t-il ?), ses partenariats (qui sont les codéposants et les inventeurs ?) et son rythme d'innovation. Il parle aussi en creux : ce qui n'est pas breveté est soit gardé secret, soit inexistant.

**Le piège est le retard.** Une demande n'est en principe publiée que 18 mois après le premier dépôt. Un pic de publications aujourd'hui décrit donc un programme lancé **il y a au moins un an et demi**. Ne jamais dater une intention par la date de publication : c'est la **date de priorité** qui compte. Confondre les deux suffit à fausser toute une analyse.

Les bases gratuites suffisent pour commencer. **Espacenet** (OEB) offre une couverture mondiale, l'**USPTO** les dépôts américains, **PATENTSCOPE** (WIPO) les demandes internationales, et **Google Patents** une interface simple avec traduction automatique.

L'analyse suit toujours le même chemin :

1. Suivre les dépôts d'un concurrent sur plusieurs années. Une accélération dans un domaine signale un programme.
2. Comparer les **revendications**, pas les titres : elles seules définissent la protection.
3. Repérer les **familles** : la même invention étendue à dix pays compte pour une invention, mais dit l'importance du projet.
4. Lire les **inventeurs**. Un nom connu qui apparaît chez un concurrent est une information de recrutement.
5. Cartographier les citations : qui s'appuie sur qui.
6. Contrôler le **statut** : demande, brevet délivré, abandonné, déchu faute de paiement.

## 28.2 L'analyse des recrutements comme signal stratégique

Les offres d'emploi révèlent les projets futurs d'une organisation. Un concurrent qui recrute 15 ingénieurs en composites haute température prépare un programme dans ce domaine, et le signal est public et gratuit : LinkedIn, sites d'emploi, Glassdoor.

L'analyse porte sur quatre dimensions. Le **volume** d'abord : un pic de recrutement dans un domaine précède souvent un lancement. Les **profils** ensuite, car les compétences demandées dessinent la solution technique retenue. Les **lieux** : un nouveau site annonce une expansion. Les **départs** enfin : vers qui partent les seniors ? Un départ groupé, chez vous comme chez un autre, est un signal d'alerte.

Il faut garder une certaine prudence. Des annonces sont publiées pour constituer un vivier, ou simplement pour impressionner. On croise donc avec les brevets et les investissements avant de conclure.

Le piège : LinkedIn est aussi un terrain d'approche pour l'adversaire. Les « connexions spontanées » de profils inconnus dans un secteur sensible peuvent être des démarches de renseignement. La DGSI a décrit en novembre 2025 le cas d'une start-up approchée par un cabinet de conseil et un fonds d'investissement **sans aucune existence légale**.[^ie-f116] L'HUMINT défensif (Ch.29) traite ce risque.

## 28.3 La cartographie capitalistique

L'investigation des structures de propriété est une compétence fondamentale de l'IE. Elle répond à une question simple à poser, rarement simple à résoudre : qui possède réellement quoi ?

La base la plus complète pour les liens de capital internationaux est **Orbis** (Moody's), payante. Pour la France, **Diane** (Moody's) et **Ellisphere**, deux produits distincts, sont payants aussi, mais **Pappers, Infogreffe, le BODACC et data.inpi.fr** donnent gratuitement une grande partie des statuts, comptes et annonces. À l'étranger, l'accès varie beaucoup d'un registre à l'autre.

| Source | Couverture | Accès |
|---|---|---|
| **Orbis** (Moody's) | Liens de capital, monde entier | Payant |
| **Diane** (Moody's), **Ellisphere** | Entreprises françaises : deux produits distincts | Payant |
| **Pappers, Infogreffe, BODACC, data.inpi.fr** | France : statuts, comptes, annonces | Gratuit en grande partie |
| **Companies House** | Royaume-Uni | Gratuit |
| **EDGAR** (SEC) | Sociétés cotées aux États-Unis | Gratuit |
| **ACRA (Singapour), Companies Registry (Hong Kong)** | Actionnaires déclarés, dirigeants | Payant à l'unité, quelques euros |
| **Offshore Leaks** (ICIJ) | Fuites sur les sociétés écrans | Gratuit |

**Les bénéficiaires effectifs ne sont plus publics en France.** Le registre est fermé au grand public depuis le 31 juillet 2024. Depuis 2026, il faut justifier d'un **intérêt légitime** ; la réponse est due sous 12 jours et le certificat d'accès vaut 3 ans.[^ie-rbe] Un partenaire peut en revanche **fournir lui-même** son extrait. Le lui demander est devenu le premier test de bonne foi : celui qui n'a rien à cacher l'envoie dans la journée.

La méthode consiste à remonter la chaîne, maillon par maillon, sans se contenter du premier nom trouvé :

1. **Remonter la chaîne** : société, holding, fonds, puis bénéficiaires effectifs (personnes physiques).
2. **Repérer les écrans** : sociétés interposées sans activité, juridictions opaques (îles Vierges britanniques, Caïmans, Guernesey), administrateurs professionnels.
3. **Chercher l'argent, pas seulement les parts** : qui prête, qui garantit, qui est l'investisseur principal du fonds ?
4. **Croiser** avec les listes de sanctions (OFAC, UE, registre français des gels).
5. **Relier les dirigeants** : mêmes noms, mêmes adresses, mêmes dates de création.
6. **Noter la force de chaque lien.** « Détient 60 % » et « a siégé au même conseil en 2019 » ne se valent pas.

Le schéma ci-dessous applique cette méthode à Meridian, dont l'épisode suivant raconte l'enquête.

```mermaid
flowchart LR
    M["Meridian<br/>Singapour"] --> D["Dragon Gate<br/>Hong Kong"] --> C["Conglo-<br/>mérat"] --> F["Fonds lié<br/>à AVIC"]
    F -.-> R["Chasseur<br/>de têtes"]
```


Trait plein : une participation lue dans un registre. Pointillé : un rapprochement (une filiale d'AVIC mandate le cabinet), à confirmer par une autre source.

## 28.4 Fil rouge — SENTINELLE : l'investigation OSINT

> **📋 SENTINELLE — Épisode 4**
>
> Camille lance 3 investigations OSINT en parallèle.
>
> **Brevets :** 8 demandes de GlobalComposites publiées en 18 mois sur les composites haute température, contre 2 ou 3 par an auparavant. Les dates de priorité montrent que le programme a démarré **plus d'un an avant Houston**. Seule la demande litigieuse est postérieure au salon : ses revendications recoupent en partie celles de NovaTech, et l'une d'elles mentionne une plage de température de cuisson jamais publiée. Camille mandate un conseil en propriété industrielle.
>
> **Recrutements :** 12 ingénieurs spécialisés recrutés en 12 mois par GlobalComposites, dont 3 venus de concurrents européens. Le programme est réel, et il ne doit pas tout à NovaTech.
>
> **Capital :** Meridian a été créée il y a 3 ans, avec 10 M SGD et un seul dirigeant. Le registre de Singapour donne pour actionnaire une holding de Hong Kong, **Dragon Gate Investments Ltd**. Le registre de Hong Kong mène à un conglomérat dont l'actionnaire de référence est un fonds lié à **AVIC**. Or c'est une filiale d'AVIC qui mandate le cabinet de recrutement.
>
> **Ce qui est établi :** les signaux 2 et 3 ont le même acteur en amont. **Ce qui ne l'est pas :** aucun lien n'apparaît entre cet acteur et GlobalComposites, ni avec l'article.

## 28.5 Trois sources que l'on oublie

**Les marchés publics** racontent les entreprises par leurs ventes. Le portail européen TED publie les avis et les attributions : acheteur, titulaire, souvent le montant. En remontant cinq ans, on reconstitue les clients publics d'un concurrent, ses prix approximatifs et ses partenaires habituels. Une entreprise qui cesse soudain de répondre aux appels d'offres d'un pays a probablement changé de stratégie.

**Les données de commerce extérieur** racontent les pays par leurs échanges. Eurostat, les douanes françaises et la base Comtrade des Nations unies donnent les volumes et les valeurs par code de marchandise (chapitre 36). On y voit une dépendance se former des mois avant que la presse en parle.

**Les dossiers environnementaux et d'urbanisme** racontent les usines avant leur construction : capacité, procédés, produits stockés, calendrier. Ils sont publics parce que les riverains ont le droit de savoir. L'entreprise y écrit souvent plus précisément que dans son communiqué. Le constat vaut dans les deux sens, et il faut **relire ses propres dossiers** avant leur dépôt.

L'imagerie satellite complète ces sources : un parking qui se remplit, une dalle qui s'étend, un quai qui se vide. Les images gratuites du programme européen Copernicus suffisent pour de grands ouvrages. Les méthodes sont décrites dans [OSINT — cours complet](../../../osint/osint-cours-complet/index.md).

---

[^ie-f116]: DGSI, [flash ingérence n° 116](https://iccf.uca.fr/medias/fichier/flash-ingerence-116-3_1765188591816-pdf), novembre 2025.
[^ie-rbe]: Lefebvre Dalloz, [Registre des bénéficiaires effectifs : nouvelles règles d'accès](https://formation.lefebvre-dalloz.fr/actualite/registre-des-beneficiaires-effectifs-nouvelles-regles-dacces-et-procedure-renforcee-depuis-le-26-avril-2026), 2026.
