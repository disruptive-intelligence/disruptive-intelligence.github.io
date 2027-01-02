---
title: Chapitre 65 — Concevoir une offre de services cyber
source: IT/10 Management & stratégie/Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité.md
note: Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité
up:
- - Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité
  - ../index.md
- - Partie XIII — Construire et diriger la fonction cyber
  - index.md
---

## 65.1 Cent quatorze pour cent

M33. Vous demandez à l'équipe de noter ses journées pendant un mois. Sept personnes, environ deux cents jours de travail par an chacune : **1 400 jours**. Le relevé, ramené à l'année, donne 1 600.

| Activité | Jours par an |
|---|---:|
| Surveillance et incidents | 320 |
| Entretien des outils de sécurité | 300 |
| Questionnaires de sécurité des clients (130 × 2 jours) | 260 |
| Avis sur les projets | 240 |
| Demandes d'accès et exceptions | 180 |
| Sensibilisation | 60 |
| « Divers », urgences et réunions | 240 |
| **Total** | **1 600** |

Il manque 200 jours. Ils sont pris sur les soirées, et sur ce que personne ne réclame : les exercices de reprise n'apparaissent nulle part.

Claire propose de demander une personne de plus. Est-ce la bonne première question ?

## 65.2 D'une équipe qui répond à un service qui s'engage

Une équipe qui traite ce qui arrive est gouvernée par ceux qui demandent le plus fort. Un **service** se définit autrement : un résultat utile à quelqu'un, dans un délai, avec des conditions. Le tome II l'a décrit pour le numérique en général. La sécurité a longtemps échappé à cet exercice, parce qu'elle se voyait comme une autorité. Or un développeur qui attend trois semaines un avis se passera de l'avis.

On part des trois résultats du mandat. Quels services y conduisent ?

| Service | Pour qui | Engagement | Ce que le demandeur apporte | Coût annuel |
|---|---|---|---|---:|
| **Dossier de confiance client** | Commerce | Réponse en 10 jours ; 2 jours si le dossier type suffit | Le contexte, l'échéance | 105 j |
| **Avis de conception** | Chefs de projet | Une heure sous 5 jours ; écrit sous 10 | Un schéma, un interlocuteur | 180 j |
| **Accès de prestataire** | Usine, services clients | 5 minutes s'il est connu, 24 h sinon | Un responsable nommé | 120 j |
| **Surveillance et réponse** | Tous | Prise en compte sous 30 min, heures ouvrées ; astreinte la nuit | Un contact par système | 340 j |
| **Préparation à la reprise** | Direction, exploitation | Deux exercices par an | La présence des directeurs | 90 j |

Le dernier service n'avait aucun demandeur. Personne ne réclame un exercice. Il figure pourtant dans le mandat, et c'est donc la direction qui en est cliente. Un catalogue construit uniquement sur les demandes oublierait ce qui compte le plus.

## 65.3 Gagner du temps avant d'en demander

Reprenons les 260 jours de questionnaires. En relisant trente d'entre eux, on constate que 80 % des questions sont les mêmes. Un **dossier type**, tenu à jour, répond entièrement à environ 90 questionnaires sur 130, en un quart de journée chacun. Les 40 autres en demandent toujours deux.

90 × 0,25 + 40 × 2 = 102,5 jours. On récupère près de **158 jours**, soit les trois quarts du dépassement, et les commerciaux reçoivent leur réponse en deux jours.

Trois questions à poser à chaque activité, dans l'ordre : *peut-on ne plus la faire ? la rendre inutile ? la faire faire par le demandeur, avec un bon outil ?* Le recrutement vient en quatrième.

## 65.4 Écrire ce que l'on ne fait pas

Une stratégie contient des renoncements (chapitre 5). Une offre de service aussi. Voici ceux d'HELIOMED.

- Nous ne relisons plus les projets sans donnée sensible ni connexion extérieure. Une liste de huit questions suffit.
- Nous n'administrons plus l'antivirus des postes. L'équipe des postes de travail le fait mieux.
- Nous ne répondons plus aux questionnaires des clients qui n'ont pas engagé de discussion commerciale.
- Nous n'organisons plus de semaine de la cybersécurité.

Chaque renoncement transfère quelque chose, ou laisse un risque. Le troisième fera perdre une vente un jour. Il faut l'écrire avec le nom de celui qui l'a accepté ; ici, Inès Caron. Un renoncement silencieux est une négligence. Un renoncement écrit est un choix.

Certains responsables de sécurité refusent cet exercice : *« on ne choisit pas ses risques »*. Ils ont raison sur un point, la menace ne respecte pas le catalogue. Mais une équipe qui prétend tout faire choisit aussi, sans le dire, et ce sont en général les tâches discrètes qui disparaissent.

## 65.5 Responsabilités partagées

Un service fonctionne si chacun sait ce qui lui revient. Prenons une vulnérabilité sur un serveur. La sécurité **signale**, explique le danger et donne un délai. L'exploitation **corrige**. Le directeur concerné **accepte** ou refuse une interruption. La sécurité **vérifie**.

Les mots comptent. « La sécurité est responsable des vulnérabilités » produit une équipe qui relance tout le monde, et des équipes qui attendent d'être relancées. Le [Maintien en condition de sécurité (MCS)](../../../../cyber/vulnerabilites/maintien-en-condition-de-securite-mcs/index.md) détaille cette organisation.

Faut-il **facturer** les services aux directions ? L'idée limite les demandes inutiles. Elle décourage aussi les bonnes : un chef de projet économisera l'avis qui lui aurait évité un incident. HELIOMED a choisi de *montrer* les coûts sans les facturer. Chaque directeur reçoit une fois par an le nombre de jours consacrés à ses demandes.

```mermaid
flowchart TD
    M["Les trois résultats du mandat"] --> S["Services : cinq au plus"]
    S --> C{"Somme des jours<br/>inférieure à la capacité ?"}
    C -- non --> Q["Supprimer, rendre inutile,<br/>outiller le demandeur"]
    Q --> C2{"Toujours trop ?"}
    C2 -- oui --> D["Faire choisir la direction :<br/>moyens, ou renoncement signé"]
    C2 -- non --> E["S'engager sur des délais"]
    D --> E
    C -- oui --> E
    E --> V["Publier : ce que nous faisons,<br/>et ce que nous ne faisons pas"]
```


*La question des moyens se pose après le tri. Elle devient alors beaucoup plus facile à défendre.*

## 65.6 Une méthode : la fiche de service

Une demi-page : *nom compréhensible par un commercial ; à qui il sert ; ce qu'il obtient ; en combien de temps ; ce qu'il doit fournir ; ce qui n'est pas compris ; que faire en urgence ; comment nous saurons que c'est utile.*

Essayez la fiche avec un vrai demandeur, sans l'expliquer. Mesurez ensuite deux choses : le **délai tenu** et le nombre de demandes **qui ne passent pas par vous**. La seconde est la plus instructive, et la plus difficile à obtenir.

Gardez 15 à 20 % de la capacité sans affectation. Les incidents n'attendent pas le trimestre suivant. Ici, le catalogue consomme 835 jours, auxquels s'ajoutent 300 jours d'entretien des outils. Il reste 265 jours, soit 19 % : juste ce qu'il faut pour les urgences, les congés de maladie et l'amélioration.

**Là où la méthode se retourne.** Un catalogue trop fier de ses délais fait oublier qu'un avis rapide et faux est pire qu'un avis lent. Il peut aussi installer une relation de guichet, où l'on répond à la demande formulée sans demander pourquoi elle est posée. Chez Atelier Martin, le « service sécurité » est un prestataire local. Son contrat promettait une « supervision proactive ». Le patron a demandé ce que cela voulait dire. Réponse : rien, en dehors des heures de bureau. Le contrat a été réécrit : *« Nous vérifions la sauvegarde chaque matin et nous vous téléphonons si elle a échoué. »*

## 65.7 Exercice : le catalogue intenable

Une équipe de quatre personnes (800 jours par an) propose : surveillance 24 heures sur 24 ; tests d'intrusion sur tous les projets (30 projets × 8 jours) ; réponse aux incidents ; formation de 1 200 salariés en petits groupes de 12 (une demi-journée d'animation et une demi-journée de préparation par groupe) ; avis sous 48 heures.

**À produire :** les calculs qui montrent l'impossibilité, un catalogue réaliste et la phrase adressée à la direction.

??? success "Corrigé"

    *Calculs.* Surveillance permanente : environ six personnes pour un seul poste (chapitre 39). L'équipe en compte quatre. Tests : 30 × 8 = 240 jours. Formation : 100 groupes × 1 jour = 100 jours. Il reste 460 jours, avant les incidents, les avis, les congés déjà déduits et l'entretien des outils. La surveillance seule rend l'ensemble impossible.

    *Catalogue.* Surveillance en heures ouvrées, nuit confiée à un prestataire pour les systèmes les plus importants. Tests pour les six projets les plus exposés (48 jours), liste de questions et outils automatiques pour les autres. Formation assurée par les responsables d'équipe, avec des cas préparés (20 jours). Avis sous cinq jours. Un exercice de reprise par an.

    *Phrase.* « Avec quatre personnes, nous pouvons tenir cinq engagements sur les neuf que l'on attend de nous. Voici les quatre que nous proposons d'abandonner, ce que cela laisse comme risque, et ce qu'il faudrait pour les conserver. »

    Demander deux personnes supplémentaires est recevable, à condition d'annoncer ce qu'elles permettront, et non ce qu'elles soulageront.

    **Erreur fréquente.** Garder la surveillance permanente « sur la base du volontariat ».

## 65.8 À retenir

On compte les jours avant de demander des moyens. Un service promet un résultat, un délai et des conditions. Le mandat ajoute les services que personne ne réclame. Supprimer, rendre inutile et outiller passent avant recruter. Un renoncement écrit et accepté est un choix de direction. On garde une marge pour l'imprévu.

**Question de transfert.** Qu'est-ce que votre équipe a cessé de faire, sans que personne l'ait décidé ?

**Pour continuer.** Chapitre 66 pour choisir les investissements, chapitre 71 pour un service aux développeurs, chapitre 21 pour décrire un service de bout en bout.

**Bibliographie commentée.** *Ouvrage de praticiens :* M. Skelton et M. Pais, *Team Topologies* (IT Revolution, 2019), sur les équipes qui offrent une plateforme aux autres et sur la charge qu'une équipe peut porter. *Doctrine interne :* le [Stratégie et pilotage de la cybersécurité](../../../../cyber/gouvernance/strategie-et-pilotage-de-la-cybersecurite/index.md) présente des indicateurs pour suivre ces services.

---
