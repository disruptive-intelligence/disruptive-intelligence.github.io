---
title: Annexe D — L'administration publique et le réseau interministériel de l'État
source: IT/06 Infrastructure & architecture/Cloud/Cloud — briques, flux et rattachement.md
note: Cloud — briques, flux et rattachement
up:
- - Cloud — briques, flux et rattachement
  - ../index.md
- - Annexes
  - index.md
---

Cette annexe s'appuie uniquement sur des documents publics. Elle donne les repères ; chaque administration a ses règles, que l'on demande à son service numérique et à son responsable de la sécurité.

## D.1 La doctrine « cloud au centre »

Depuis la circulaire du 5 juillet 2021, actualisée en 2023, le cloud est le mode d'hébergement *par défaut* des nouveaux projets numériques de l'État[^cd-doc]. La doctrine ouvre deux voies : les clouds internes de l'État, et les offres commerciales.

Elle fixe une limite. Les données d'une sensibilité particulière, dont la fuite porterait atteinte à l'ordre public, à la sécurité publique, à la santé et à la vie des personnes ou à la propriété intellectuelle, ne peuvent être confiées à une offre commerciale que si celle-ci est qualifiée SecNumCloud, ou dispose d'une qualification européenne équivalente, et se trouve protégée des accès non autorisés d'autorités étrangères.

## D.2 De la doctrine à la loi

L'article 31 de la loi du 21 mai 2024, dite SREN, a donné à cette exigence une force légale. Le décret du 14 avril 2026 en fixe les conditions, et un arrêté du même jour encadre les dérogations[^cd-daj]. Le dispositif vise les administrations de l'État, leurs opérateurs et six groupements d'intérêt public désignés par le décret.

Deux conditions se cumulent dans le raisonnement : la donnée est d'une sensibilité particulière, *et* sa violation porterait une atteinte grave à l'un des intérêts protégés. Le premier travail n'est donc pas technique. Il consiste à classer les données et à écrire la justification.

## D.3 Les clouds internes

Deux clouds de l'État ont été ouverts aux autres ministères. **Nubo** est exploité par la direction générale des finances publiques. **Pi** est exploité par le ministère de l'Intérieur. Tous deux reposent sur OpenStack.

La Cour des comptes a dressé fin 2025 un bilan nuancé : une vraie réussite technique, mais un usage presque entièrement limité aux ministères d'origine. La part interministérielle était estimée à 5 %[^cd-lmi]. L'explication dépasse la technique. Utiliser le cloud d'un autre oblige à adopter ses standards, ses procédures et ses règles de réseau.

L'enseignement vaut partout. *Une plateforme mutualisée ne se décrète pas : elle se rend plus commode que la solution locale.*

## D.4 Le réseau interministériel de l'État

Le **RIE** relie les administrations de l'État. Ouvert en 2013 et opéré par la direction interministérielle du numérique, la DINUM, il a remplacé un ensemble de réseaux ministériels séparés. Fin 2024, il comptait environ quatorze mille points de raccordement et un million d'utilisateurs[^cd-rie].

Quatre caractères le rendent intéressant pour un architecte.

**Deux dorsales différentes.** Le cœur a été doublé. Les équipements des deux dorsales viennent de fabricants différents, et les liaisons optiques sont exploitées par deux opérateurs différents. Une faille ou une panne propre à un constructeur ne touche donc pas tout. C'est l'application de l'idée de panne commune du chapitre 31.

**Des communautés cloisonnées.** Environ deux cents domaines de sécurité distincts coexistent sur la même infrastructure. Partager les câbles n'implique pas de partager les accès.

**Une sortie maîtrisée.** Les agents rejoignent Internet par une plateforme dédiée, répartie sur plusieurs sites, qui sépare le réseau interne de l'extérieur. Elle a été visée par des attaques par déni de service en mars 2024, et son filtrage a été renforcé.

**Une supervision interne.** Un centre de supervision surveille le réseau, construit avec de nombreux opérateurs tiers. Garder cette compétence permet de maîtriser l'assemblage.

```mermaid
flowchart TB
  A1["Site d'une administration"] --> C["Réseau de collecte<br/>opérateurs"]
  A2["Autre administration"] --> C
  C --> D1["Dorsale 1"]
  C --> D2["Dorsale 2<br/>autre constructeur, autre opérateur"]
  D1 <--> D2
  D1 --> P["Plateforme d'accès à Internet"]
  D2 --> P
  P --> I((Internet))
  D1 --> E["Clouds internes de l'État"]
  D2 --> E
  D1 -.->|liaison directe envisagée| Q["Clouds qualifiés SecNumCloud"]
```


Ce schéma est une représentation pédagogique de ce que la presse et la DINUM ont décrit. Il ne reproduit pas l'architecture réelle.

## D.5 Le RIE et le cloud

Les clouds internes sont déjà reliés au RIE. Pour les clouds commerciaux qualifiés, la DINUM a dit étudier des liaisons physiques *sans passage par Internet*. La difficulté annoncée n'est pas le câble : il faut prolonger le cloisonnement des communautés jusque chez le fournisseur.

On reconnaît tous les sujets de la partie IV : plan d'adressage, cloisonnement au point de rencontre, résolution de noms, identités et journaux. Un agent qui comprend ces chapitres peut suivre une réunion sur ce rattachement, même sans être ingénieur réseau.

## D.6 Diffusion restreinte et systèmes sensibles

La mention *Diffusion restreinte* relève de règles propres. La qualification SecNumCloud ne les remplace pas : chiffrement agréé, architecture et homologation restent exigés selon le cas. L'ANSSI a publié en 2024 des recommandations qui précisent, selon le type de système, les formes de cloud envisageables[^cd-anssi].

Dans tous les cas, le recours au cloud ne supprime pas l'**homologation**. L'autorité responsable accepte des risques décrits, pour une durée définie, et la répartition des responsabilités avec le fournisseur fait partie du dossier.

## D.7 Le chemin d'un projet

1. Décrire le service et *classer les données*, avec le métier, le délégué à la protection des données et la sécurité.
2. Déterminer si l'article 31 s'applique et écrire la conclusion, même négative.
3. Choisir : cloud interne, offre qualifiée, autre offre commerciale ou hébergement local.
4. Vérifier que la qualification couvre le service *exact* et sa date de validité.
5. Choisir la voie d'achat avec le service compétent.
6. Dessiner les flux : utilisateurs, administrateurs, échanges avec les autres administrations.
7. Demander tôt les ouvertures réseau, souvent plus longues que la création des machines.
8. Conduire l'homologation en même temps que la construction, et non à la fin.
9. Prévoir la sortie, la sauvegarde indépendante et l'exercice de reprise.

[^cd-doc]: Premier ministre, circulaire n° 6282-SG du 5 juillet 2021, *Doctrine d'utilisation de l'informatique en nuage par l'État*. https://www.transformation.gouv.fr/files/presse/Circulaire-n6282-SG-5072021-doctrineuutilisation-informatique-en-nuage-Etat.pdf
[^cd-daj]: Direction des affaires juridiques de Bercy, *Fiche technique sur la mise en œuvre de l'article 31 de la loi du 21 mai 2024*, mai 2026. https://www.economie.gouv.fr/node/3240493 ; Acteurs publics, *L'État clarifie enfin la liste des entités concernées par la loi SREN*, avril 2026. https://acteurspublics.fr/articles/letat-clarifie-enfin-la-liste-des-entites-concernees-par-la-loi-sren/
[^cd-lmi]: Le Monde Informatique, *Les clouds Nubo et Pi de l'État souffrent d'un manque d'intérêt*, 11 décembre 2025. https://www.lemondeinformatique.fr/actualites/lireamp-les-clouds-nubo-et-pi-de-l-etat-souffrent-d-un-manque-d-interet-98767.html
[^cd-rie]: Le Monde Informatique, *Comment la Dinum améliore performance et résilience du RIE*, 20 décembre 2024. https://www.lemondeinformatique.fr/actualites/lireamp-comment-la-dinum-ameliore-performance-et-resilience-du-rie-95592.html
[^cd-anssi]: ANSSI, *Recommandations pour l'hébergement des SI sensibles dans le cloud*, 2024. https://messervices.cyber.gouv.fr/documents-guides/20240814_np_anssi_recommandations_hebergement_cloud_si_a5_v1g_fr.pdf
