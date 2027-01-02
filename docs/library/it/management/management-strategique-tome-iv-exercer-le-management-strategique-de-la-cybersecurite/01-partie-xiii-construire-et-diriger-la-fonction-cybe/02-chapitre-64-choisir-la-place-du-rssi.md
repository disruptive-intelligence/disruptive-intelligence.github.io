---
title: Chapitre 64 — Choisir la place du RSSI
source: IT/10 Management & stratégie/Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité.md
note: Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité
up:
- - Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité
  - ../index.md
- - Partie XIII — Construire et diriger la fonction cyber
  - index.md
---

## 64.1 Deux chemins pour une mauvaise nouvelle

M32. Une mise à jour urgente immobiliserait le système de la DSI deux heures, un vendredi. Sonia Weber refuse : elle a promis un taux de disponibilité. Si Claire était rattachée à Sonia, la discussion s'arrêterait là. Comme elle dépend du directeur général, elle peut lui en parler.

Mais Pierre Vasseur, qui dirige 1 380 personnes, reçoit Claire une demi-heure par mois. Et Sonia n'invite plus Claire à ses réunions de projet.

Quel rattachement auriez-vous choisi ?

## 64.2 Ce que le rattachement donne et retire

**Responsable de la sécurité des systèmes d'information** (RSSI, en anglais *Chief Information Security Officer* ou CISO) : le titre est assez stable, sa place ne l'est pas du tout.

| Rattachement | Ce qu'il donne | Ce qu'il fait perdre | Convient quand |
|---|---|---|---|
| **Direction des systèmes d'information** | Connaissance du terrain, moyens, rapidité | L'indépendance, quand la sécurité retarde un projet du chef | L'essentiel est de construire, et la confiance est bonne |
| **Direction générale** | L'accès aux arbitrages | La proximité ; le temps d'un dirigeant est rare | Le sujet touche le produit, l'usine et les clients |
| **Direction des risques** | Une méthode, une indépendance | Le contact avec la technique ; peut devenir un exercice de conformité | L'organisation est grande et réglementée |
| **Direction financière ou juridique** | Une oreille pour les pertes | Une vision centrée sur l'audit ou le contrat | Faute de mieux, avec des relais ailleurs |

Aucune étude solide, à notre connaissance, n'établit qu'un rattachement protège mieux qu'un autre. Les enquêtes de cabinets comparent des organisations très différentes. Le bon critère est concret : **quelle mauvaise nouvelle ne remonterait pas avec ce rattachement ?**

## 64.3 Quatre rôles qui se contredisent

Le même poste mélange souvent quatre rôles.

- **Conseiller :** « voici les options ».
- **Décider :** « cet accès est fermé ».
- **Exécuter :** « j'installe l'outil ».
- **Contrôler :** « je vérifie que c'est bien fait ».

Le conflit d'intérêts apparaît quand on **contrôle ce que l'on a exécuté**, ou quand on est jugé sur la livraison de ce que l'on devrait critiquer. La Cour de justice de l'Union européenne a traité un problème voisin au sujet du délégué à la protection des données : il ne peut pas exercer par ailleurs des tâches qui le conduiraient à déterminer les finalités et les moyens des traitements qu'il contrôle[^c64-xfab]. La règle ne vise pas le RSSI. Le raisonnement lui convient très bien.

Le **modèle des trois lignes** de l'Institut des auditeurs internes aide à répartir[^c64-iia]. La première ligne réalise et possède ses risques : Sonia, Thomas, Yann. La deuxième apporte expertise et contradiction : Claire. La troisième, l'audit interne, vérifie les deux autres en toute indépendance. Le modèle est parfois appliqué comme une frontière étanche. Ses auteurs insistent pourtant sur la coopération entre les rôles.

Dans une petite organisation, une seule personne fait tout. Le conflit ne disparaît pas ; on le compense. Un regard extérieur une fois par an. Une règle selon laquelle personne n'approuve sa propre demande.

## 64.4 L'organigramme compte moins que trois droits

Deux écoles se répondent. Pour la première, *« si le RSSI n'est pas au comité de direction, l'entreprise ne prend pas la sécurité au sérieux »*. Pour la seconde, l'influence se gagne par l'utilité, et un siège ne sert à rien à quelqu'un que l'on n'écoute pas.

Regardez ce qui se passe dans les faits, et vérifiez trois droits.

1. **Un accès direct et régulier** à celui qui arbitre, même sans dépendre de lui.
2. **Un droit d'alerte**, sans passer par la personne concernée par l'alerte.
3. **Une place en amont** : être informé d'un projet, d'un achat ou d'une acquisition avant la signature.

Un RSSI rattaché à la DSI qui possède ces trois droits est mieux placé que celui qui siège au comité et découvre les projets le jour de la mise en service.

HELIOMED a donc gardé le rattachement à la direction générale et réparé ce qu'il abîmait. Claire participe chaque lundi à la réunion d'architecture de Sonia, **comme conseillère, sans droit de veto**. Les deux femmes ont écrit sur une demi-page ce que chacune attend de l'autre. Deux de leurs équipes travaillent dans la même pièce. Et l'entretien mensuel avec Pierre a un ordre du jour fixe : *un résultat, une décision demandée, une inquiétude.*

## 64.5 Groupe et filiales

Une difficulté s'ajoute quand il y a plusieurs sites ou filiales. Trop centralisée, la sécurité édicte des règles impossibles à suivre. Trop locale, elle laisse une petite filiale devenir la porte d'entrée de toutes les autres.

On sépare trois niveaux.

**Le socle :** quelques règles obligatoires partout, parce qu'une faiblesse locale exposerait les autres. Identités, connexions entre sites, sauvegardes, signalement des incidents. Pas plus d'une dizaine.
**Le choix encadré :** un objectif commun, des moyens libres. La formation, la sécurité physique.
**Le local :** ce qui ne concerne que le site.

Et l'on nomme dans chaque filiale quelqu'un qui dépend de son directeur pour le quotidien et rend compte au RSSI du groupe pour le socle. Cette double relation crée des tensions. Elle est supportable si l'on a écrit qui l'emporte, et sur quoi.

```mermaid
flowchart TD
    DG["Direction générale<br/>prend les risques de l'entreprise"] --- R["RSSI : conseille, fixe le socle,<br/>alerte, décide l'urgence"]
    R -->|"socle obligatoire"| L["Lyon"]
    R -->|"socle obligatoire"| S["Saint-Étienne"]
    R -->|"socle obligatoire"| N["Nantes"]
    L -->|"rend compte, demande une exception"| R
    S -->|"rend compte, demande une exception"| R
    N -->|"rend compte, demande une exception"| R
    A["Audit indépendant"] -.->|"vérifie les deux"| DG
    A -.-> R
```


*Les flèches vont dans les deux sens. Un socle que l'on ne peut pas contester finit par être contourné en silence.*

## 64.6 Une méthode : le test des cinq mauvaises nouvelles

Écrivez cinq situations plausibles et gênantes. Pour chacune, suivez le chemin de l'information.

1. Le projet préféré du directeur général a une faiblesse grave.
2. La DSI a repoussé trois fois une correction.
3. Une filiale cache un incident.
4. Le RSSI lui-même s'est trompé.
5. Un fournisseur ami de la maison ne respecte pas son contrat.

Qui le sait d'abord ? Peut-il l'étouffer ? En combien de temps celui qui décide est-il informé ? Un chemin qui passe par une seule personne ayant intérêt au silence doit être doublé.

Au premier essai, HELIOMED échoue au **quatrième** cas. Si Claire se trompe, personne n'a le droit de le dire. On a ajouté une revue annuelle par un confrère d'une autre entreprise, avec restitution à Pierre en présence de Claire.

**Là où la méthode se retourne.** Un droit d'alerte trop souvent utilisé perd sa valeur et dégrade les relations ; réservez-le à ce qui a déjà été discuté. Un rattachement élevé peut également isoler un expert, flatté d'être reçu et coupé de ceux qui font. À Rivemont, il n'y a pas de RSSI. Le responsable informatique dépend d'un directeur adjoint chargé aussi des bâtiments. La ville a passé un accord avec deux communes voisines pour partager une spécialiste, deux jours par semaine. Son premier geste a été de demander un rendez-vous trimestriel avec la directrice générale des services. Il figure dans la convention.

## 64.7 Exercice : la promotion

On vous propose de devenir RSSI et, « en plus », responsable de l'exploitation informatique. Le salaire augmente de 18 %. Votre futur chef, le DSI, touche une prime sur la disponibilité et sur le respect du budget.

**À produire :** les conflits prévisibles, trois conditions à négocier et celle sans laquelle vous refusez.

??? success "Corrigé"

    *Conflits.* Vous contrôlez ce que vous exploitez. Vous êtes jugé, à travers votre chef, sur la disponibilité, alors que la sécurité demande parfois une interruption. En cas d'incident, vous enquêtez sur vous-même. Et l'exploitation occupera 90 % de votre temps, parce qu'elle crie plus fort.

    *Conditions.* Un entretien trimestriel avec la direction générale, hors présence du DSI. Un audit annuel extérieur, dont vous ne choisissez pas seul le prestataire. Un adjoint pour l'exploitation. La disponibilité **et** le délai des corrections dans les objectifs de votre chef.

    *Condition indispensable :* l'accès direct à la direction générale, écrit. Sans lui, le conflit n'a pas d'issue. Choisir l'audit extérieur comme condition principale se défend aussi, surtout dans une petite structure où la direction est déjà proche.

    Accepter est raisonnable dans une organisation de 200 personnes. Dans une de 5 000, ce sont deux métiers.

    **Erreur fréquente.** Accepter et compter sur sa propre honnêteté. Le problème est une question de structure : il existerait avec n'importe qui.

## 64.8 À retenir

Chaque rattachement donne un accès et en retire un autre. On juge une place en suivant le chemin d'une mauvaise nouvelle. Conseiller, décider, exécuter et contrôler se distinguent, même si une seule personne les exerce. Trois droits comptent plus que l'organigramme : l'accès, l'alerte et l'amont. Entre groupe et filiales, un socle court, contestable, et un propriétaire local.

**Question de transfert.** Quelle est la dernière mauvaise nouvelle que votre rattachement a retardée ?

**Pour continuer.** Chapitre 76 pour une filiale, chapitre 78 pour l'alerte, chapitre 32 pour la gouvernance d'un portefeuille.

**Bibliographie commentée.** *Modèle professionnel :* IIA, 2020, court et souvent caricaturé. *Jurisprudence :* l'arrêt X-FAB Dresden, sur un autre métier, éclaire la notion de conflit d'intérêts. *Limite :* les enquêtes sur le rattachement des RSSI mesurent des usages, et non des effets.

[^c64-xfab]: Cour de justice de l'Union européenne, 9 février 2023, *X-FAB Dresden*, [affaire C-453/21](https://curia.europa.eu/juris/liste.jsf?num=C-453/21&language=fr).
[^c64-iia]: The Institute of Internal Auditors, [*The IIA's Three Lines Model*](https://www.theiia.org/en/content/position-papers/2020/the-iias-three-lines-model-an-update-of-the-three-lines-of-defense/), juillet 2020.

---
