---
title: 'Chapitre 2 — Parler juste : identité, compte, droit'
source: Cyber/05 Hardening/Identités & accès/Gestion des identités et des accès (IAM).md
note: Gestion des identités et des accès (IAM)
up:
- - Gestion des identités et des accès (IAM)
  - ../index.md
- - Partie I — Comprendre l'identité numérique
  - index.md
---

Beaucoup de projets échouent parce que les participants utilisent les mêmes mots pour des choses différentes. Quelques minutes de vocabulaire épargnent des mois de malentendus.

## 2.1 Personne, identité, compte, identifiant

Une **personne** existe dans le monde réel. L'**identité numérique** est l'ensemble des informations qui la représentent dans un système : un nom, un matricule, un service, un responsable, des dates de début et de fin de contrat. Le **compte** est ce que l'on crée dans une application pour qu'elle puisse agir. L'**identifiant** est l'étiquette de ce compte, par exemple une adresse électronique.

Une personne a donc, idéalement, **une** identité dans l'entreprise et **plusieurs** comptes. Inès Caradec possède une identité chez Valmorel, un compte dans l'annuaire, un autre dans le progiciel, un troisième réservé à l'administration. Cette distinction paraît scolaire. Elle est décisive le jour où quelqu'un part : on ne supprime pas « le compte », on retrouve tous les comptes rattachés à une identité. Si ce lien n'existe pas, on en oublie.

La même logique vaut pour ce qui n'est pas humain. Un serveur, un programme, un capteur ou un agent d'IA a une identité et des comptes. La différence est qu'il n'a ni contrat de travail ni service des ressources humaines pour signaler son départ.

## 2.2 Identifier, authentifier, autoriser, tracer

Quatre opérations se succèdent à chaque accès, et les confondre conduit à de mauvaises décisions.

**Identifier**, c'est annoncer qui l'on prétend être. Saisir une adresse électronique est une identification : elle ne prouve rien. **Authentifier**, c'est apporter la preuve, par un secret, un objet ou une caractéristique physique. **Autoriser**, c'est décider ce que cette identité prouvée a le droit de faire. **Tracer**, enfin, c'est conserver le souvenir de ce qui s'est passé, pour l'enquête, la facturation ou l'audit.

La confusion la plus fréquente porte sur les deux du milieu. Une authentification très forte ne dit rien des droits. Un stagiaire peut se connecter avec la meilleure clé de sécurité du monde et se retrouver, par héritage de groupes, administrateur du progiciel. À l'inverse, des droits parfaitement découpés ne servent à rien si n'importe qui peut se faire passer pour le directeur financier.

## 2.3 Les familles de solutions

Le marché a découpé le domaine en sigles. Les connaître aide à lire une offre commerciale, à condition de garder en tête que les frontières bougent et que les grands éditeurs vendent maintenant plusieurs briques à la fois.

|Sigle|Ce que cela recouvre|Question à laquelle on répond|
|-----|--------------------|-----------------------------|
|**IAM** ou *Access Management*|Connexion unique, authentification à plusieurs facteurs, accès conditionnel|Est-ce bien cette personne, et peut-elle entrer maintenant ?|
|**IGA** (*Identity Governance and Administration*)|Cycle de vie, demandes d'accès, revues, séparation des tâches|A-t-elle encore des raisons d'avoir ce droit ?|
|**PAM** (*Privileged Access Management*)|Coffre, bastion, élévation temporaire des comptes puissants|Qui a utilisé les droits d'administration, et pourquoi ?|
|**CIAM** (*Customer IAM*)|Comptes des clients et des usagers|Comment inscrire des millions de personnes sans les faire fuir ?|
|**ITDR** (*Identity Threat Detection and Response*)|Détection d'attaques visant les comptes et l'annuaire|Ce compte se comporte-t-il comme d'habitude ?|
|**NHI** (*Non-Human Identities*)|Comptes de service, clés, charges de travail, agents|À qui appartient cette clé, et à quoi sert-elle ?|

L'ordre de ce tableau n'est pas un ordre d'achat. Une petite entreprise peut couvrir l'essentiel avec les fonctions incluses dans sa suite bureautique et un bon processus d'arrivée et de départ. Un grand groupe aura besoin de presque tout, et son principal problème sera de faire travailler ces briques ensemble.

## 2.4 L'anatomie d'un droit

Un **droit**, ou *entitlement*, est la plus petite unité que l'on accorde : lire un dossier, valider une commande, redémarrer un serveur. On ne l'attribue presque jamais directement à une personne. Il passe par des étages successifs. La personne reçoit un **rôle**, le rôle donne accès à un ou plusieurs **groupes**, le groupe porte des **permissions** sur une ressource.

Ces étages simplifient l'administration et compliquent la compréhension. Dans un annuaire ancien, des groupes contiennent des groupes qui contiennent des groupes, si bien que personne ne sait plus dire, en regardant une fiche, ce que la personne peut réellement faire. On appelle **droits effectifs** le résultat final de toute cette imbrication. C'est toujours eux qu'il faut examiner. Le droit affiché dans un organigramme n'intéresse pas l'attaquant ; le droit effectif, si.

## 2.5 Le moindre privilège, et pourquoi il est si difficile

Tout le monde approuve le principe : chacun ne reçoit que ce dont il a besoin, pour le temps où il en a besoin. Presque personne ne l'applique, et ce n'est pas par paresse.

La raison tient à une asymétrie. Un droit manquant se voit immédiatement : quelqu'un est bloqué, appelle, s'agace. Un droit en trop ne se voit jamais, jusqu'au jour où un attaquant s'en sert. Celui qui accorde trop n'est donc pas puni, alors que celui qui accorde trop peu l'est dans l'heure. Laissés à leur pente naturelle, les droits ne font qu'augmenter.

On ne corrige pas une pente par un effort de volonté. On la corrige par des mécanismes qui poussent dans l'autre sens : une expiration par défaut, un retrait automatique de ce qui ne sert pas, une demande d'accès assez rapide pour qu'on ne craigne pas d'avoir retiré. La plupart des chapitres suivants décrivent, au fond, des façons d'inverser cette pente. La fiche [Moindre privilège](../../../notions/moindre-privilege.md) résume le principe.

---
