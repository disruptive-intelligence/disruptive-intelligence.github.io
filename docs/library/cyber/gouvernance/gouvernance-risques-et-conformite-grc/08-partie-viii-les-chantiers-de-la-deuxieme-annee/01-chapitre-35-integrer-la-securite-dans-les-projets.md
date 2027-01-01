---
title: Chapitre 35 — Intégrer la sécurité dans les projets
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Gouvernance, risques et conformité (GRC).md
note: Gouvernance, risques et conformité (GRC)
up:
- - Gouvernance, risques et conformité (GRC)
  - ../index.md
- - Partie VIII — Les chantiers de la deuxième année
  - index.md
---

## 35.1 Pourquoi tout se joue avant la mise en service

Un projet, au sens de ce chapitre, est tout travail limité dans le temps qui crée ou modifie un service : développer une application, installer un logiciel acheté, ouvrir un accès à un partenaire, brancher un assistant d'intelligence artificielle sur la messagerie. **Intégrer la sécurité dans les projets** (on trouve souvent le sigle ISP) consiste à placer, à chaque étape de ce travail, une question de sécurité et une personne chargée d'y répondre.

L'enjeu est d'abord économique. Un défaut de conception repéré sur un schéma se corrige en effaçant un trait. Le même défaut découvert la veille de l'ouverture oblige à choisir entre retarder le service et l'ouvrir avec une faiblesse connue. Découvert deux ans plus tard, il se corrige sur un système utilisé tous les jours, avec des données réelles et des partenaires qui dépendent de l'existant.

L'affaire Optus montre où mène l'absence de suivi. En septembre 2022, des données de millions de clients de cet opérateur australien ont été aspirées par une interface de programmation (une *API*, c'est-à-dire une porte par laquelle un logiciel interroge un autre logiciel). D'après l'action engagée par le régulateur australien des télécommunications, une modification du code avait neutralisé le contrôle d'accès en 2018. L'erreur a été repérée et corrigée en 2021 sur le site principal, mais pas sur un sous-domaine qui ne servait plus et restait joignable depuis Internet[^c35-optus]. Aucune de ces défaillances n'est exotique. Une modification n'a pas été testée du point de vue de la sécurité, une correction n'a pas été étendue aux copies du même code, un service abandonné n'a pas été éteint. Ce sont trois étapes ordinaires d'un projet.

Plusieurs textes en font désormais une obligation. Le RGPD impose la protection des données dès la conception (article 25). L'article 21 de NIS 2 vise la sécurité de l'acquisition, du développement et de la maintenance des systèmes. ISO 27001 y consacre la mesure A.5.8, qui demande de traiter la sécurité de l'information dans la gestion de projet.

## 35.2 Doser l'effort : le questionnaire de dix minutes

Une équipe de trois personnes ne peut pas accompagner quarante projets par an avec la même attention. Le premier outil est donc un **tri**, rempli par le chef de projet lui-même dès la demande de budget. Dix questions fermées suffisent :

1. Le service traite-t-il des données personnelles, et lesquelles ?
2. Traite-t-il des données de santé, financières ou classées « confidentiel » ?
3. Sera-t-il accessible depuis Internet ?
4. Des personnes extérieures à l'organisation l'utiliseront-elles ?
5. Un prestataire l'héberge-t-il, l'administre-t-il ou le maintient-il ?
6. Se connecte-t-il à l'annuaire, à l'ERP ou à un autre système critique ?
7. Que se passe-t-il s'il s'arrête une journée ? Une semaine ?
8. Comporte-t-il un composant d'intelligence artificielle ?
9. Remplace-t-il un service existant, et que devient l'ancien ?
10. Une obligation particulière s'applique-t-elle : homologation, HDS, PCI DSS, clause d'un client ?

Les réponses placent le projet dans l'un de trois parcours.

| Parcours | Profil | Ce que l'on demande |
|---|---|---|
| **Léger** | Pas de donnée sensible, pas d'exposition, service non critique | Application du socle commun, aucune réunion |
| **Normal** | Une ou deux réponses sensibles | Un atelier de deux heures, exigences écrites, vérification avant ouverture |
| **Renforcé** | Données de santé, service critique ou exposé à des tiers | Analyse de risques, AIPD si nécessaire, test d'intrusion, homologation ou décision équivalente |

Le parcours léger a autant d'importance que le renforcé. S'il n'existe pas, tous les projets subissent le même traitement lourd et les équipes apprennent à ne plus déclarer les leurs.

## 35.3 Ce que l'on fait à chaque étape

```mermaid
flowchart TB
    A["Idée et budget<br/>questionnaire de tri"] --> B["Conception<br/>risques et exigences"]
    B --> C["Achat ou développement<br/>clauses, revue de code"]
    C --> D["Avant l'ouverture<br/>tests et décision"]
    D --> E["Vie du service<br/>correctifs, revue"]
    E --> F["Arrêt<br/>données, accès, domaine"]
```


**À la conception**, un atelier réunit le responsable métier, un architecte ou un développeur, et la personne chargée de la sécurité. On dessine le service sur une page : les utilisateurs, les composants, les données qui circulent entre eux. Pour chaque flèche, on demande ce qu'un fraudeur, un salarié mécontent ou une erreur banale pourrait en faire. Cette pratique s'appelle la **modélisation de menaces** (*threat modeling*). Le guide *Agilité et sécurité numériques*, publié par l'ANSSI et la direction interministérielle du numérique, en propose une forme adaptée aux équipes qui livrent toutes les deux ou trois semaines : la même question est reprise à chaque nouvelle fonction au lieu d'être posée une fois pour toutes[^c35-agile].

De cet atelier sortent des **exigences de sécurité**, c'est-à-dire des phrases vérifiables. « L'application doit être sécurisée » n'en est pas une. « Un médecin ne peut ouvrir que les dossiers des patients de son établissement ; un essai d'accès à un autre dossier est refusé et journalisé » en est une, car un testeur peut la contrôler sans interpréter.

**À l'achat**, ces exigences entrent dans le cahier des charges et deviennent des critères de notation, avant la signature (Ch.21 et 26). **Au développement**, elles deviennent des tests, une relecture du code par une seconde personne et un contrôle des composants extérieurs. Les cours « Sécurité applicative » et « Chaîne logicielle et CI-CD » de la bibliothèque décrivent cette partie technique.

**Avant l'ouverture**, quelqu'un décide. Dans une administration, c'est l'homologation (Ch.15). Ailleurs, une page suffit : ce qui a été vérifié, ce qui ne l'a pas été, les défauts restants avec leur échéance, le nom de la personne qui accepte. Le refus d'ouvrir doit être possible, sinon la vérification est une formalité.

**À l'arrêt**, une courte liste évite le scénario d'Optus : retirer le nom de domaine, fermer les flux, supprimer les comptes de service, résilier le contrat, archiver ou détruire les données, et retirer la ligne de l'inventaire.

## 35.4 Le socle commun : répondre une fois pour toutes

La plupart des questions reviennent à l'identique d'un projet à l'autre. Comment authentifier les utilisateurs ? Où envoyer les journaux ? Comment stocker un secret ? L'organisation gagne beaucoup à y répondre une seule fois, sous la forme de briques prêtes à l'emploi : un service d'authentification unique, un modèle de serveur durci, un coffre de secrets, une chaîne de déploiement qui contrôle déjà les composants. Un projet qui les utilise hérite de leurs protections et n'a plus à les démontrer.

Ce socle change la relation entre la sécurité et les équipes. La voie sûre devient aussi la plus rapide, ce qu'aucune note de service n'obtient. On mesure son succès par la part des nouveaux projets qui l'utilisent sans qu'on le leur demande.

## 35.5 Les relais dans les équipes

Un **correspondant sécurité** (*security champion*) est un membre d'une équipe de développement ou d'un service métier qui consacre une partie de son temps, souvent une demi-journée par semaine, à la sécurité de ses propres projets. Il n'est pas un contrôleur envoyé de l'extérieur. Il connaît le code, l'histoire des choix et les contraintes, et sait quand il faut appeler le RSSI.

Le dispositif échoue de deux manières. La première est de désigner quelqu'un sans lui retirer autre chose : son temps de sécurité disparaît à la première échéance. La seconde est de l'isoler. Les correspondants tiennent dans la durée s'ils se retrouvent une fois par mois, partagent leurs cas et reçoivent une formation que leurs collègues n'ont pas.

> **📊 COMPLIANCE, deuxième année — Épisode 7**
>
> Marine recense les projets de l'année : trente et un, dont dix-neuf que la sécurité découvre à cette occasion. Le questionnaire de tri en classe dix-huit en parcours léger, neuf en normal et quatre en renforcé. Parmi ces quatre, un module de prise de rendez-vous prévoyait de copier chaque nuit la base de patients chez un prestataire de statistiques.
>
> Personne n'avait menti ni rien caché. Le chef de projet pensait qu'il s'agissait de « données de planning ». L'atelier de deux heures a remplacé la copie par un export sans identité, et le prestataire n'a jamais reçu un seul nom.

[^c35-optus]: iTnews, [Optus breach allegedly enabled by access control coding error](https://www.itnews.com.au/news/optus-breach-allegedly-enabled-by-access-control-coding-error-608985), juin 2024 ; Light Reading, [Optus domain unsecured for four years led to data breach](https://lightreading.com/security/optus-domain-unsecured-for-four-years-led-to-data-breach-acma), 2024. Il s'agit des éléments présentés par le régulateur ; Optus a annoncé se défendre.
[^c35-agile]: ANSSI et DINUM, [Agilité et sécurité numériques, méthode et outils à l'usage des équipes projet](https://catalogue.numerique.gouv.fr/uploads/guide_agilite-et-securite-numeriques.pdf).

---
