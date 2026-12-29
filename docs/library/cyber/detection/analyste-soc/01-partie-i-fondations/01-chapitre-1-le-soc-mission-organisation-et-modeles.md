---
title: 'Chapitre 1 — Le SOC : mission, organisation et modèles'
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - Partie I — Fondations
  - index.md
---

## 1.1 Définition opérationnelle

Le Security Operations Center est la structure qui assure la surveillance, la détection, l'investigation et la réponse aux incidents de sécurité en continu. Sa mission se résume en trois verbes : **détecter** (transformer les logs et les alertes en signaux exploitables), **investiguer** (comprendre ce qui s'est passé, avec quelle certitude), et **répondre** (contenir la menace, éradiquer, et restaurer).

Le SOC ne fait pas tout et c'est important de le poser d'emblée. Il ne définit pas la politique de sécurité (c'est le RSSI), ne réalise pas de tests d'intrusion (c'est le pentest/red team), ne gère pas les vulnérabilités au quotidien (c'est la gestion des vulnérabilités, même si les frontières bougent — Ch.34), et ne mène pas les investigations forensiques approfondies (c'est le CERT ou l'analyste forensique, voir [Investigation numérique (forensic)](../../../forensic/investigation-numerique-forensic/index.md)). Le SOC est le système nerveux central de la sécurité opérationnelle — il capte les signaux, les interprète, et déclenche les réponses de premier niveau.

![Salle de supervision avec plusieurs postes à deux écrans et un mur d'images](../../../../assets/analyste-soc-salle-supervision.webp)

*Une salle de supervision réseau, à l'université d'Indianapolis. Un SOC lui ressemble : le mur d'images impressionne les visiteurs, le travail se fait sur les écrans de bureau. Photo : Alan Levine, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:NOC-IUPUI.jpg), CC BY 2.0, recadrée.*

Pour quelqu'un qui découvre le métier, une journée ressemble à ceci. Une file d'alertes s'affiche, produite par des outils qui se trompent souvent. L'analyste en ouvre une, cherche ce qui s'est réellement passé dans les journaux, décide si c'est normal ou non, écrit pourquoi, puis passe à la suivante. La plupart du temps, ce n'est rien. Tout l'art consiste à garder la même rigueur sur la quarantième alerte de la journée que sur la première.

Quand l'incident dépasse ce premier niveau de réponse, le SOC passe la main sans disparaître : il continue de fournir des faits à l'équipe de réponse. Cette suite est décrite dans [Réponse à incident](../../reponse-a-incident/index.md).

## 1.2 Le modèle L1/L2/L3 — et ses évolutions

La plupart des descriptions du métier commencent par trois niveaux : un premier qui trie, un deuxième qui enquête, un troisième qui écrit les règles et chasse. Ce découpage aide à lire une offre d'emploi, mais il décrit de moins en moins le travail réel. **Ce qui compte, c'est la suite de gestes** : lire une alerte, la vérifier, comprendre, agir, améliorer la détection. Ce cours suit cette suite, sans se demander quel intitulé porte la personne qui la réalise.

Trier une alerte aboutit toujours à l'une de quatre conclusions, et ce vocabulaire reviendra partout : **vrai positif** (une menace réelle), **faux positif** (l'alerte se trompe), **vrai positif bénin** (l'alerte a raison, mais l'action est légitime, comme un administrateur qui utilise PsExec), ou **indéterminé** (il manque des éléments, il faut approfondir).

De nombreux SOC modernes adoptent des organisations différentes, mieux adaptées à leur contexte.

Le modèle **par rôle spécialisé** remplace les niveaux par des fonctions : des **analystes généralistes** (qui trient ET investiguent, ce qui est souvent plus satisfaisant et plus efficace, car l'enquêteur a le contexte depuis le début), des **detection engineers** (qui écrivent, testent et maintiennent les règles — un rôle de plus en plus identifié et valorisé), des **hunters** (recherche proactive dédiée), des **incident responders** (réponse et confinement), et des **content engineers** (gestion du SIEM — parsing, normalisation, data quality).

Le modèle **squad/pod** organise de petites équipes pluridisciplinaires (1 detection engineer + 2-3 analystes + 1 hunter) assignées à un périmètre client ou technologique, avec une autonomie opérationnelle forte.

Le modèle **follow-the-sun** distribue les shifts entre plusieurs fuseaux horaires (SOC Paris 6h-14h, SOC Montréal 14h-22h, SOC Singapour 22h-6h) — chaque site travaille en journée plutôt qu'en nuit.

La tendance est à la spécialisation par rôle, avec le *detection engineering* et le *hunting* comme fonctions distinctes, et au recul de la séparation stricte entre tri et enquête. Celui qui a trié l'alerte connaît déjà la moitié de l'histoire ; la faire raconter une seconde fois à un collègue coûte du temps et perd des détails.

## 1.3 Les modèles de SOC

**SOC interne :** géré par l'entreprise. Avantage : connaissance fine du contexte métier (l'analyste connaît les processus, les utilisateurs, les applications). Inconvénient : coût (recrutement, formation, 24/7), difficulté à recruter et retenir les talents.

**SOC externalisé (MSSP) :** sous-traité à un prestataire de services managés. Avantage : mutualisation des coûts, expertise partagée, 24/7 natif. Inconvénient : moindre connaissance du contexte client (l'analyste MSSP gère 10-20 clients et ne connaît pas les spécificités métier de chacun).

**MDR (Managed Detection & Response) :** service managé combinant EDR + analystes. Le fournisseur MDR gère la détection et la réponse initiale (triage, confinement). Le client conserve la décision finale sur les actions impactantes. Avantage : rapidité de déploiement, expertise EDR native. Inconvénient : périmètre limité (souvent endpoint-centric, peu de corrélation avec les logs réseau, AD, ou cloud).

**Hybride :** un modèle très courant. Le triage et la surveillance 24/7 sont externalisés (volume, nuits, week-ends), l'enquête approfondie, le detection engineering, et le hunting sont internes (contexte, expertise, valeur ajoutée).

Cette répartition fonctionne à une condition : que les règles d'escalade soient très claires. Quel que soit le modèle, il faut écrire **avant** l'incident qui a le droit d'isoler une machine ou de bloquer un compte, de jour comme de nuit. Un prestataire qui voit un rançongiciel démarrer à 3 h du matin et doit attendre l'ouverture des bureaux du client pour agir ne sert plus à grand-chose.

## 1.4 Les interactions du SOC

Le SOC n'opère pas en silo — il interagit avec toute l'organisation sécurité. Avec le **CERT/CSIRT** : escalade des incidents confirmés nécessitant une investigation approfondie, coordination de la réponse aux incidents majeurs, partage d'IoC. Avec le **RSSI** : reporting des métriques et des incidents, gouvernance des règles de détection, validation des exceptions. Avec l'**IT/Infra** : exécution des actions de confinement (isolation réseau, désactivation de compte), collecte de logs supplémentaires, patching coordonné. Avec la **CTI** : consommation des IoC et des TTP (feeds → SIEM), feedback sur les détections (FP, gaps), et contextualisation des incidents. Avec le **NOC** : corrélation des événements réseau, distinction entre incident de sécurité et incident de disponibilité. Avec les **métiers** : signalement d'activités suspectes, validation de la légitimité d'une action (« est-ce vous qui avez transféré ces fichiers vers Google Drive ? »).

La dernière question, « est-ce vous ? », résout à elle seule une grande partie des alertes. Encore faut-il la poser par **un canal que l'attaquant ne tient pas** : le téléphone, jamais la messagerie d'un compte suspect. Sinon, c'est l'attaquant qui répond « oui, c'est bien moi », et l'alerte est close avec son accord.

## 1.5 Fil rouge — FALCONWATCH : le contexte

> **🛡️ FALCONWATCH — Épisode 1**
>
> Lundi 9 mars 2026. Karim a pris la relève tôt ce matin dans le SOC de CyberShield : un espace sécurisé, huit analystes par équipe, quatre écrans par poste pour le SIEM, l'EDR, les tickets et la messagerie. Les consignes de la nuit tiennent en une phrase : « Nuit calme, douze alertes traitées, aucune escalade, trois en attente d'une réponse client. »
>
> Une ligne lui échappe d'abord dans la liste : une alerte de sévérité **moyenne** chez Norexia, datée de samedi, que personne n'a ouverte.
>
> À 07 h 42 UTC, une alerte **critique** s'affiche sur le même poste, WKS-PROD-112. Elle porte deux étiquettes ATT&CK : `T1218.011` (rundll32) et `T1105` (dépôt d'outil). Karim note l'heure, et commence le tri.

---

## 1.6 Le trajet d'une alerte

Entre un événement sur une machine et la clôture d'un dossier, une alerte passe par une série d'étapes qui sont toujours les mêmes. Les avoir en tête aide à savoir où l'on se trouve, et surtout où quelque chose a pu se perdre :

```mermaid
flowchart LR
    A[Événement<br/>sur une machine] --> B[Journal<br/>collecté]
    B --> C[Règle<br/>déclenchée]
    C --> D[Tri<br/>vrai ou faux ?]
    D -->|bénin| E[Clore,<br/>régler la règle]
    D -->|suspect| F[Enquêter<br/>quoi, qui, d'où]
    F --> G[Contenir]
    G --> H[Réponse à incident]
    H --> I[Retour d'expérience]
    E --> C
    I --> C
```


Deux flèches reviennent vers la règle, et elles comptent autant que les autres. La première part des alertes sans suite : si la même règle se trompe chaque matin, on la corrige au lieu de la clore chaque matin. La seconde part du retour d'expérience : après un incident, on se demande quelle règle aurait permis de le voir plus tôt. C'est toute la différence entre un SOC qui subit et un SOC qui progresse.

---
