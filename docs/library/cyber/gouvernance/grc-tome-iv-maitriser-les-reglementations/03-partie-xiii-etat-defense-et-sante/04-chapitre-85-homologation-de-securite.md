---
title: Chapitre 85 — Homologation de sécurité
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome IV, Maîtriser les réglementations.md
note: GRC — Tome IV, Maîtriser les réglementations
up:
- - GRC — Tome IV, Maîtriser les réglementations
  - ../index.md
- - Partie XIII — État, défense et santé
  - index.md
---

décider, documenter, maintenir

## 85.1 Qu'est-ce que l'homologation

L'homologation de sécurité est la **décision formelle** d'autoriser l'emploi d'un système d'information, en connaissance de cause des risques qui subsistent. Ce n'est pas un audit, ni une certification, ni une simple acceptation de risque ponctuelle. C'est l'acte par lequel une autorité déclare : « j'ai compris les risques de ce système, je juge que les mesures en place sont suffisantes pour l'usage prévu, et j'autorise son exploitation dans ces conditions ». L'ANSSI le résume d'une formule : homologuer un système d'information autorise son emploi.

Un malentendu est à lever tout de suite. Un système peut être homologué alors qu'il comporte des risques non traités, pourvu qu'ils soient connus et acceptés. L'homologation ne dit pas que le système est sûr. Elle dit que quelqu'un d'habilité à le faire a décidé qu'on pouvait s'en servir.

Elle est **obligatoire** dans de nombreux cas : pour tous les systèmes de l'État et de ses établissements publics, au titre du décret du 8 avril 2022 et de la PSSIE ; pour les téléservices publics ; pour les systèmes sensibles ou Diffusion Restreinte, avec l'II 901 ; pour les systèmes classifiés, avec l'IGI 1300 ; pour les SIIV des opérateurs d'importance vitale ; pour les systèmes qui traitent des informations classifiées de l'Union européenne ou de l'OTAN. Elle est **recommandée** partout ailleurs pour les systèmes les plus critiques, et souvent demandée par des clients publics à leurs fournisseurs.

La méthode de référence est le guide de l'ANSSI, élaboré avec la direction interministérielle du numérique, publié en avril 2025 et mis à jour depuis[^c15-guide]. Il remplace le guide « en neuf étapes » de 2014 et en change l'esprit. L'ancienne démarche était souvent vécue comme la production d'un gros dossier en fin de projet. La nouvelle insiste sur trois idées : proportionner l'effort, s'appuyer sur la documentation qui existe déjà, et faire davantage confiance aux équipes pour les systèmes peu sensibles, en contrôlant après coup.

## 85.2 Homologation vs certification vs conformité vs acceptation de risque

La **certification** (ISO 27001, HDS) prouve qu'un système de management respecte un référentiel. Un tiers indépendant la délivre, et elle porte sur l'organisation, pas sur une application donnée. La **conformité** est le respect continu d'obligations. L'**acceptation de risque** porte sur un risque précis : « j'accepte que ce serveur ancien reste sans MFA pendant six mois ». L'**homologation** porte sur un système complet : « j'autorise l'exploitation de la plateforme dans sa configuration actuelle, avec ses risques identifiés, pour une durée donnée ».

| | Certification ISO 27001 | Homologation |
|---|---|---|
| Objet | Système de management | Système d'information |
| Qui décide | Organisme accrédité, extérieur | Autorité d'homologation, au sein de l'organisation |
| Caractère | Volontaire, sauf contrat | Obligatoire dans le secteur public et pour certains systèmes, conseillée ailleurs |
| Durée | Trois ans, surveillance annuelle | Trois ans au plus, revue annuelle conseillée |
| En cas d'échec | Pas de certificat, ou retrait | Le système ne doit pas être employé |

L'homologation intègre donc l'analyse de risques, la conformité, les audits et les exceptions. Elle en est la synthèse sous forme de décision. Un certificat ISO 27001 l'aide sans la remplacer.

## 85.3 Les acteurs

L'**autorité d'homologation** signe. Dans une administration, il s'agit de l'autorité qualifiée (AQSSI) ou d'une personne à qui elle a délégué cette compétence ; dans une entreprise, d'un membre de la direction. Elle doit être assez haut placée pour engager des moyens et refuser une mise en service, et assez proche du métier pour comprendre les enjeux. Ce n'est jamais le RSSI, qui conseille et ne décide pas. Quand on hésite, le guide propose quatre questions : quelle direction utilise le système, qui le finance, qui dispose des leviers de décision, qui est juridiquement responsable ? On évite d'en désigner plusieurs, car la responsabilité se dilue. La délégation, enfin, transmet la signature et non la responsabilité première.

Le **comité d'homologation** instruit. Un responsable l'anime, en général le RSSI ou le conseiller à la sécurité numérique. Il réunit les métiers, l'équipe projet, l'exploitation, des experts, le gestionnaire des risques et, si besoin, les auditeurs. Il rend un avis motivé et impartial. Il ne rédige pas la documentation à la place des équipes et n'audite pas le système : il évalue ce qu'on lui apporte.

La **commission d'homologation** est le moment où l'autorité se prononce, en réunion ou par échange électronique selon le niveau de la démarche.

On retrouve ici les trois lignes de maîtrise du chapitre 1. La première, l'informatique et le projet, sécurise et documente. La deuxième, le RSSI, conseille et vérifie. La troisième, le comité, évalue en toute indépendance.

## 85.4 Le dossier d'homologation

Avant de réunir des documents, on choisit le **niveau de démarche** : simplifié, intermédiaire ou renforcé. Il dépend de la criticité du système et de son exposition, jamais de sa complexité technique.

La **criticité** se juge avec trois questions : que se passe-t-il si le système s'arrête, si ses données sont divulguées, si elles sont altérées ? L'impact est mineur, modéré, important ou maximal. L'**exposition** va de nulle (aucun réseau, supports contrôlés) à totale (ouvert sur Internet à tous types d'utilisateurs), en passant par faible (réseau interne, personnel habilité) et importante (interconnexions, accès de tiers, nomadisme). La matrice du guide donne ensuite le niveau conseillé :

| Criticité ↓ / Exposition → | Nulle | Faible | Importante | Totale |
|---|---|---|---|---|
| **Maximale** | Intermédiaire | Renforcé | Renforcé | Renforcé |
| **Importante** | Intermédiaire | Intermédiaire | Renforcé | Renforcé |
| **Modérée** | Simplifié | Simplifié | Intermédiaire | Intermédiaire |
| **Mineure** | Simplifié | Simplifié | Simplifié | Intermédiaire |

Le niveau détermine les pièces attendues :

| Pièce du dossier | Simplifié | Intermédiaire | Renforcé |
|---|:---:|:---:|:---:|
| Document d'accompagnement (une à deux pages) | ✔ | ✔ | ✔ |
| Dossier d'architecture technique | — | ✔ | ✔ |
| Matrice de conformité | ✔ | ✔ | ✔ |
| Analyse de risques | Allégée | Allégée | Complète |
| Procédures d'exploitation | — | ✔ | ✔ |
| Plan de maintien en condition opérationnelle | — | ✔ | ✔ |
| Plan de maintien en condition de sécurité | — | ✔ | ✔ |
| Plan d'action | ✔ | ✔ | ✔ |
| Plan de résilience | — | — | ✔ |
| Audits | — | ✔ | ✔ |
| Historique du système, s'il est déjà en service | ✔ | ✔ | ✔ |

Pour les deux premiers niveaux, l'analyse de risques peut se limiter à une partie de la méthode, par exemple aux ateliers 1 et 5 d'EBIOS RM. Les procédures et les plans de maintien sont en général communs à tous les systèmes de l'organisation : on les écrit une fois.

Le **document d'accompagnement** est la pièce la plus lue. En deux pages, il répond aux questions que se pose l'autorité : à quoi sert le système, quel est son périmètre, quelles données traite-t-il, avec qui communique-t-il, qui l'administre, à quels textes est-il soumis, comment sa sécurité a-t-elle été éprouvée, quels risques restent et qu'est-il prévu pour les réduire ? L'annexe I en propose un modèle.

Une règle du guide mérite d'être affichée dans chaque équipe projet : ces documents doivent exister pour faire vivre le système, et non être écrits pour l'homologation. Un dossier d'architecture rédigé la veille de la commission ne sert à personne. Le dossier lui-même est sensible, puisqu'il décrit les faiblesses du système ; il se protège en conséquence.

## 85.5 La décision d'homologation

La démarche se déroule en quatre étapes.

```mermaid
flowchart TB
    E1["1. Constituer<br/>le comité"] --> E2["2. Choisir le niveau<br/>et réunir le dossier"]
    E2 --> E3["3. Évaluer les pièces<br/>et rendre un avis"]
    E3 --> E4["4. Décider,<br/>en commission<br/>ou à distance"]
    E4 --> X["Exploiter, suivre<br/>le plan d'action,<br/>revue annuelle"]
    X --> R["Renouveler<br/>avant l'échéance"]
    R --> E1
```


L'avis du comité ne prend que deux formes. Soit le système **n'est pas prêt** : les risques sont trop élevés, il ne doit pas être employé, et l'on explique ce qu'il manque. Ce refus est un signal utile, qui permet souvent de débloquer des moyens. Soit il **est prêt** : les risques sont identifiés et ramenés à un niveau acceptable, ou bien les enjeux imposent une autorisation malgré une sécurisation incomplète, et le plan d'action est crédible.

Le système peut aussi être nécessaire alors que des risques importants subsistent. Le comité peut alors proposer une homologation **sous réserve**. Les actions qui permettent de lever les réserves doivent être menées dans un délai de douze mois au maximum. Si elles le sont, l'homologation se poursuit.

La doctrine actuelle ne distingue plus d'homologation « provisoire », « de test » ou « ferme ». Il n'existe qu'un seul type d'homologation, et seule sa **durée** varie, en fonction de la maturité du système, des évolutions prévues et de son exposition. L'ANSSI ne recommande pas de dépasser **trois ans**. Un plan d'action chargé appelle une durée plus courte, ce qui revient à resserrer la surveillance. Quand le calendrier le permet, repousser la décision de quelques semaines, le temps d'appliquer des mesures, vaut mieux qu'une autorisation trop brève.

Le mode de décision dépend du niveau :

- **Simplifié et intermédiaire** : l'équipe déclare avoir appliqué les mesures, le RSSI rend son avis, et la décision peut se prendre par échange électronique. Le comité contrôle ensuite les informations, par échantillon ou dans le détail. Si le contrôle révèle un écart, une commission est réunie rapidement et l'homologation peut être suspendue.
- **Renforcé** : le comité évalue toutes les pièces avant de rendre son avis, puis une commission se réunit.

La commission dure une heure au plus, questions comprises. Une réunion préparatoire sans l'autorité permet de régler les désaccords et d'anticiper les questions. Les risques y sont exposés clairement, sans être minimisés. La décision est écrite, signée, communiquée aux intéressés, et mentionne le périmètre, la durée, les réserves et les conditions d'emploi.

Un système en test, sans données réelles et déconnecté de toute production, n'a pas besoin d'être homologué. Il doit l'être avant son passage en conditions réelles. À l'inverse, un système déjà en service et jamais homologué, cas très fréquent, doit être homologué dans un délai raisonnable ou arrêté.

## 85.6 Maintien et ré-homologation

L'homologation n'est pas un aboutissement. Elle ouvre une période pendant laquelle le plan d'action s'exécute, les correctifs sont appliqués et la documentation reste à jour.

Une **revue annuelle** de tous les systèmes d'information, homologués ou non, est recommandée sous la présidence de l'autorité ou de son délégué. On y examine l'avancement des actions, les indicateurs, les incidents, les événements marquants et les améliorations proposées. Présenter aussi les systèmes non homologués oblige à expliquer pourquoi ils ne le sont pas.

La décision est reprise avant son échéance dans deux cas : un changement notable du système ou de son contexte. Un nouvel hébergeur, une nouvelle interconnexion, l'ouverture à Internet, un incident sérieux ou une évolution réglementaire en font partie. Une migration vers le cloud est un nouveau système. Hors de ces cas, l'ANSSI conseille de ne pas revenir sur une décision prise sans réserve.

Il n'y a **pas de renouvellement automatique**. Avant la fin de la période, le comité retrace l'histoire du système, vérifie l'avancement des actions promises et propose une nouvelle durée. Renouveler alors que rien n'a été fait est déconseillé : cela transformerait la décision en formalité. Le travail est léger si le système a été bien suivi, et considérable dans le cas contraire.

La fin de vie se traite aussi. Le système est arrêté lorsque ses données ont été détruites, transférées ou archivées et que ses composants ont été retirés, preuves à l'appui.

## 85.7 Fil rouge — COMPLIANCE : l'homologation Néoforma

> **📊 COMPLIANCE — Épisode 4**
>
> À M12, Marine prépare l'homologation de la plateforme SaaS. Aucun texte ne l'impose à une entreprise privée, mais deux CHU l'ont demandée, et le directeur général y voit un bon moyen de savoir à quoi il s'engage. La criticité est maximale et l'exposition totale : la démarche est de niveau renforcé.
>
> Le dossier réunit le document d'accompagnement, le dossier d'architecture, l'analyse EBIOS RM, le plan de traitement réalisé à 85 %, la déclaration d'applicabilité avec 64 mesures en place sur 78, le rapport de test d'intrusion (trois vulnérabilités corrigées, une acceptée avec une mesure de compensation) et deux exceptions actives, dont l'absence de segmentation fine autour des anciennes bases de données.
>
> Le comité propose une homologation sous réserve, avec six mois pour lever les deux exceptions. En commission, le directeur général pose une seule question : « Si je refuse, que se passe-t-il ? » Marine répond que le service continuerait de tourner sans que personne n'en ait accepté les risques, ce qui est la situation depuis dix ans. Il signe, pour deux ans et non trois.

## 85.8 S'outiller : MonServiceSécurisé et les fiches méthodes

Les administrations disposent de **MonServiceSécurisé**, un service gratuit de l'ANSSI qui guide pas à pas la sécurisation et l'homologation d'un service numérique[^c15-mss]. On y décrit le service, on obtient une liste de mesures adaptées, on suit leur avancement et l'on génère les pièces du dossier. C'est un bon point de départ pour une commune ou un établissement qui n'a pas d'équipe dédiée.

Le guide est accompagné de fiches méthodes : l'homologation expliquée aux décideurs, l'identification de l'autorité, la revue des systèmes d'information, le lien avec ISO 27001, les systèmes isolés et simples, les systèmes répliqués à l'identique sur plusieurs sites. Pour ces derniers, on homologue un modèle puis on vérifie que chaque exemplaire lui ressemble, au lieu de recommencer cinquante fois le même dossier.

## 85.9 Les erreurs qui coûtent cher

- **Commencer trop tard.** L'homologation découverte trois semaines avant l'ouverture révèle des choix d'architecture que l'on ne peut plus changer. Le comité se réunit dès le cadrage du projet.
- **Mal tracer le périmètre.** Un service hébergé, une authentification mutualisée, un prestataire d'administration : on distingue ce que l'on homologue de l'écosystème dont on dépend, et l'on examine les risques que ce dernier apporte.
- **Croire que l'homologation du fournisseur suffit.** Un cloud qualifié ne dit rien de la configuration que l'on en fait.
- **Noyer l'autorité.** Trois cents pages ne prouvent rien et déplacent la décision vers celui qui les a lues.
- **Oublier l'échéance.** Sans calendrier partagé, les dates passent en silence. Un tableau des homologations, avec la date de fin et le responsable, tient sur une page.

Le chapitre 113 applique toute la démarche à un téléservice public, du cadrage à la signature.

[^c15-guide]: ANSSI, [L'homologation de sécurité des systèmes d'information](https://messervices.cyber.gouv.fr/guides/lhomologation-de-securite-des-systemes-dinformation), [guide au format PDF](https://messervices.cyber.gouv.fr/documents-guides/guide-homologation-securite-web-04-2025.pdf), version 2.2, et ses fiches méthodes.
[^c15-mss]: ANSSI, [MonServiceSécurisé](https://monservicesecurise.cyber.gouv.fr/).
