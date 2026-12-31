---
title: Partie V — Le cycle de vie
source: Cyber/05 Hardening/Identités & accès/Gestion des identités et des accès (IAM).md
note: Gestion des identités et des accès (IAM)
up:
- - Gestion des identités et des accès (IAM)
  - index.md
---

## Chapitre 20 — Arriver, changer, partir

Trois moments résument la gestion des identités au quotidien. On les désigne souvent par leurs initiales anglaises, *JML* pour *joiner, mover, leaver*. Le premier est le plus visible, le troisième le plus surveillé, et le deuxième celui où tout se dérègle.

### 20.1 L'arrivée

L'arrivée se mesure à une question simple : la personne peut-elle travailler le premier matin ? Pour y parvenir, la fiche créée par les ressources humaines déclenche quelques jours avant la création de l'identité, du compte et de l'adresse, puis l'attribution du socle et du rôle lié au poste. Le compte reste **inactif** jusqu'à la date prévue. L'accès initial est remis selon la procédure du chapitre 5.

Deux demandes reviennent toujours et méritent une réponse préparée. La première est « donnez-lui les mêmes droits que Sophie ». Sophie est là depuis quatorze ans et a changé trois fois de service. Copier ses droits revient à transmettre une collection de souvenirs. La réponse est un rôle, complété au besoin par des demandes ciblées. La seconde concerne l'arrivée non annoncée : la personne est devant le bureau et rien n'est prêt. Une procédure accélérée est utile, à condition de créer l'identité dans le système des ressources humaines et non dans un coin de l'annuaire.

### 20.2 Le changement de poste

Une salariée passe de la comptabilité au contrôle de gestion. Elle reçoit les droits de son nouveau poste. Personne ne retire les anciens, parce qu'elle « donne encore un coup de main » pendant la transition. Trois ans et deux changements plus tard, elle cumule des droits qui n'auraient jamais dû être réunis. On appelle cela la **dérive des privilèges**, et c'est le principal producteur de droits excessifs.

La règle consiste à recalculer les droits à chaque changement, comme s'il s'agissait d'un départ suivi d'une arrivée. Les droits de l'ancien poste ne sont pas retirés brutalement : ils reçoivent une **date d'expiration**, trente jours par exemple, que l'ancien responsable peut prolonger une fois. L'expiration fait le travail que personne ne pense à faire.

### 20.3 Le départ

Un départ ordinaire se prépare. Les accès se ferment le dernier jour, à une heure convenue, et une séquence s'exécute.

1. Bloquer la connexion et **révoquer les sessions** ouvertes, y compris sur le téléphone.
2. Retirer les méthodes d'authentification et les appareils enregistrés.
3. Transférer au responsable la messagerie et les fichiers utiles, dans le respect de la vie privée.
4. Réattribuer ce que la personne **possédait** : groupes, applications, automatisations, comptes de service, agents d'IA.
5. Renouveler les **secrets partagés** qu'elle connaissait.
6. Récupérer le matériel, clés et cartes comprises.
7. Supprimer définitivement le compte après un délai fixé, trente à quatre-vingt-dix jours.

Les étapes 4 et 5 sont presque toujours oubliées. Une automatisation créée par un salarié s'arrête le jour de la suppression de son compte, et l'on découvre qu'elle payait les fournisseurs. Un mot de passe commun à une équipe continue de fonctionner pour celui qui est parti.

Un départ **conflictuel** suit le même ordre, en quelques minutes, au moment où la personne est informée. Cela demande une coordination discrète entre les ressources humaines et l'informatique, et un numéro d'astreinte. Le cas du licenciement à distance, où la personne garde son ordinateur chez elle, doit avoir été pensé à l'avance.

### 20.4 Les absences longues et les retours

Congé maternité, longue maladie, année sabbatique : le compte reste dans l'annuaire, sans activité et sans surveillance. Il faut le **suspendre**, dans un cadre validé avec les représentants du personnel, puis le rétablir au retour après une nouvelle vérification d'identité. À l'inverse, une personne qui revient deux ans après son départ doit retrouver son **identité** d'origine, pour la continuité des journaux, mais pas ses anciens droits.

### 20.5 Vue d'ensemble

```mermaid
flowchart TB
    A["Embauche ou contrat signé"] --> B["Identité créée<br/>inactive jusqu'au premier jour"]
    B --> C["Socle + rôle du poste<br/>enrôlement de la clé"]
    C --> D{"Que se passe-t-il ?"}
    D -->|besoin ponctuel| E["Demande approuvée<br/>avec date de fin"]
    E --> D
    D -->|mobilité| F["Nouveau rôle ajouté<br/>ancien rôle : expire à 30 jours"]
    F --> D
    D -->|absence longue| G["Suspension<br/>puis vérification au retour"]
    G --> D
    D -->|départ| H["Blocage, révocation<br/>transfert, secrets renouvelés"]
    H --> I["Suppression après délai<br/>identifiant jamais réattribué"]
```


Ce schéma appelle une remarque. Toutes les flèches partent d'un **événement**, et tout événement a une source. Si l'on sait nommer pour chacun le système qui le connaît le premier et la personne qui le déclenche, l'essentiel de l'automatisation est décrit. Si l'on hésite sur l'un d'eux, on a trouvé la fuite.

---


## Chapitre 21 — Automatiser l'approvisionnement

Créer un compte à la main dans douze applications prend une heure et introduit douze occasions de se tromper. Le supprimer à la main demande de se souvenir des douze.

### 21.1 SCIM, la langue commune

**SCIM** est une norme qui permet à un annuaire de créer, modifier et supprimer des comptes dans une application en ligne, par des appels standardisés.[^scim] Voici, simplifié, ce qui circule quand quelqu'un quitte l'entreprise.

```http
PATCH /scim/v2/Users/2819c223-7f76-453a-919d HTTP/1.1
Host: application.exemple.fr
Content-Type: application/scim+json

{
  "schemas": ["urn:ietf:params:scim:api:messages:2.0:PatchOp"],
  "Operations": [
    { "op": "replace", "path": "active", "value": false }
  ]
}
```


Il ne faut pas confondre cette fonction avec la connexion unique. Une application reliée en SAML mais sans SCIM refusera l'entrée à la personne partie, puisque le guichet ne la reconnaît plus. Son **compte** y existe pourtant toujours, avec ses données, ses clés d'API et parfois un mot de passe local qui fonctionne encore. Pour l'auditeur, et pour l'attaquant, l'accès n'est pas fermé.

### 21.2 La création à la volée

Certaines applications créent le compte à la première connexion, à partir des informations contenues dans l'attestation. C'est commode, et asymétrique : rien ne supprime jamais ce compte. On réserve ce mode aux applications peu sensibles, avec un nettoyage périodique.

### 21.3 Quand l'application ne coopère pas

Une partie du parc n'offre aucun connecteur. On dispose alors de solutions moins élégantes, par ordre de préférence : un script qui utilise l'API de l'éditeur, un fichier échangé chaque nuit, un **ticket automatique** envoyé à l'administrateur de l'application avec une relance et une preuve de clôture. Le ticket paraît archaïque. Il est infiniment meilleur que rien, parce qu'il laisse une trace et qu'on peut mesurer son délai.

### 21.4 Le garde-fou

L'automatisation exécute aussi les erreurs, et très vite. Un fichier des ressources humaines tronqué un dimanche soir peut signifier, pour la machine, que deux mille personnes sont parties. Tout moteur doit comporter un **seuil d'arrêt** : au-delà d'un certain nombre de suppressions en une exécution, il s'interrompt et appelle un humain. On vérifie ce seuil en le déclenchant volontairement, dans un environnement de test.

[^scim]: IETF, RFC 7644, [*System for Cross-domain Identity Management: Protocol*](https://www.rfc-editor.org/rfc/rfc7644.html).

---


## Chapitre 22 — Demander un accès

Tout ce qui n'est pas couvert par un rôle passe par une demande. La qualité de ce circuit détermine le comportement des gens. S'il est lent, ils se prêtent leurs comptes.

### 22.1 Un catalogue compréhensible

Le demandeur ne sait pas de quel groupe il a besoin. Il sait qu'il doit consulter les contrats fournisseurs. Le catalogue parle donc le langage du métier, regroupe les droits en **paquets** cohérents et indique à quoi ils servent, qui décide et pour combien de temps.

### 22.2 Qui approuve

Deux regards se complètent. Le **responsable hiérarchique** sait si la personne en a besoin. Le **propriétaire de la ressource** sait ce que l'accès permet. Au-delà de deux approbations, chacun suppose que l'autre a vérifié. Pour les accès ordinaires, une approbation suffit, ou même aucune si le droit est anodin. La vigilance se concentre sur ce qui est dangereux.

L'approbateur a besoin d'informations pour décider : la justification, la durée, les droits déjà détenus, les conflits éventuels, et si les collègues de même fonction disposent de cet accès. Un bouton « approuver » accompagné d'un identifiant technique produit un réflexe, pas une décision.

### 22.3 La durée par défaut

Le réglage le plus efficace de toute la gouvernance est sans doute celui-ci : **un accès exceptionnel expire**. Trois mois par défaut, un an au maximum, avec un renouvellement en un clic proposé avant l'échéance. Les accès utiles sont prolongés sans douleur. Les autres s'éteignent seuls, sans campagne, sans réunion et sans que personne n'ait à prendre la responsabilité de retirer quelque chose à un collègue.

---


## Chapitre 23 — Revoir les droits sans tuer tout le monde

La revue des droits, ou recertification, consiste à demander périodiquement à un responsable de confirmer que chaque accès est encore justifié. Les textes l'exigent. Dans la plupart des organisations, elle ne sert à rien.

### 23.1 Pourquoi elle échoue

Une cheffe de service reçoit un vendredi un tableau de six cents lignes. Elle connaît les personnes, pas les codes des droits. Si elle retire à tort, elle bloquera quelqu'un et en entendra parler. Si elle laisse à tort, il ne se passera rien. Elle sélectionne tout et valide. Ce comportement, appelé *rubber stamping*, est parfaitement rationnel.

### 23.2 Une revue qui sert

On réduit d'abord le volume. Les droits issus d'un rôle ne sont pas revus personne par personne : on revoit le **rôle**, une fois. Les droits **non utilisés** depuis quatre-vingt-dix jours sont retirés d'office après préavis, sans solliciter personne. Il reste les accès sensibles et les exceptions, soit quelques dizaines de lignes.

On donne ensuite de quoi décider : dernière utilisation, description en français, comparaison avec les collègues. On **inverse le défaut**, de sorte qu'une absence de réponse entraîne le retrait, avec une période de grâce. On adapte le rythme au risque : chaque trimestre pour l'administration, chaque année pour l'ordinaire. Et l'on déclenche une revue lors d'un **événement**, changement de poste ou fin de projet, ce qui est bien plus pertinent qu'une date au calendrier.

Un indicateur dit tout de la qualité d'une campagne : le **taux de retrait**. À 0 %, elle n'a pas eu lieu. Autour de 5 à 15 %, elle travaille. Au-delà, le problème se situe en amont, dans l'attribution.

### 23.3 Vérifier que la décision est appliquée

Une ligne marquée « à retirer » doit devenir un retrait effectif. Dans les environnements où le retrait est manuel, on constate souvent qu'un quart des décisions n'ont jamais été exécutées. La campagne se termine donc par un contrôle dans l'application elle-même, et non dans l'outil qui a enregistré l'intention.

> **Fil rouge, épisode 5**
> La première revue de Valmorel porte sur 41 000 lignes et retire 0,3 % des droits. Inès l'arrête. Six mois plus tard, après suppression des accès inutilisés et regroupement en rôles, la deuxième en compte 2 100, réparties entre 90 responsables, avec une description lisible. Elle en retire 14 %. Trois personnes protestent, dont deux avaient raison.

---
