---
title: Chapitre 11 — Le mandataire sortant
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE II — Les composants d'infrastructure
  - index.md
---

## 11.1 À quoi ça sert

Le mandataire sortant, que tout le monde appelle « le proxy », concentre les accès des postes internes vers l'extérieur en un point unique, où l'on peut filtrer, journaliser et authentifier.

Sans lui, six cents postes sortent chacun de leur côté à travers le pare-feu. On peut filtrer par adresse et par port, mais pas savoir facilement quel site a été consulté ni par qui, ni bloquer une catégorie de destinations. Le mandataire déplace le point de décision du niveau réseau au niveau applicatif.

## 11.2 Comment il fonctionne, juste assez pour raisonner

Sans mandataire, le poste s'adresse directement au site, et le pare-feu voit une adresse interne, une adresse externe et un port. Avec un mandataire, le poste s'adresse à lui, et c'est lui qui contacte le site. Il connaît l'utilisateur, puisqu'il l'authentifie. Il connaît la destination demandée. Il peut refuser selon une catégorie. Et il enregistre le tout.

Deux modes de mise en œuvre existent, et ils ne donnent pas le même résultat. Dans le mode **déclaré**, le poste est configuré pour utiliser le mandataire ; un logiciel qui ignore cette configuration sort directement, si le pare-feu le permet. Dans le mode **imposé**, le trafic est redirigé sans que le poste le sache ; il devient difficile à contourner, mais certains protocoles s'en accommodent mal.

La différence est décisive. Un mandataire déclaré encadre les usages coopératifs. Il n'arrête pas un logiciel malveillant, qui n'a aucune raison de respecter la configuration du navigateur. La question à poser est donc : *le pare-feu autorise-t-il une sortie directe, ou tout doit-il passer par le mandataire ?* La recommandation classique est de refuser toute sortie qui ne vient pas de lui[^c11-passerelle].

## 11.3 Deux architectures de sortie

```mermaid
flowchart TB
  subgraph A["A. Sortie centralisée"]
    A1[Postes site 1] --> AM[Mandataire du siège]
    A2[Postes site 2] --> AM
    A3[Postes site 3] --> AM
    AM --> AI((Internet))
  end
  subgraph B["B. Sortie locale par site"]
    B1[Postes site 1] --> BM1[Mandataire local] --> BI((Internet))
    B2[Postes site 2] --> BM2[Mandataire local] --> BI
  end
```


La sortie **centralisée** offre un seul point de contrôle et de journalisation, mais aussi un point de rupture unique. Le trafic des sites distants remonte au siège, ce qui ajoute un délai, et une coupure du lien prive le site d'Internet. La sortie **locale** supprime cette dépendance et ce délai. Elle multiplie en revanche les points à maintenir, et les journaux se trouvent répartis : les rapprocher devient un travail.

La contrainte qui décide est toujours la même : *le site doit-il garder son accès à Internet si le lien vers le siège tombe ?*

Un troisième cas s'est imposé avec le télétravail. Hors des murs, les postes nomades ne passent par aucun mandataire, sauf si un tunnel les y ramène. Une organisation dont un tiers des postes est nomade a donc, en pratique, deux politiques de sortie, alors que le schéma n'en montre qu'une. C'est pour cela que beaucoup d'organisations confient désormais cette fonction à un service en ligne, parfois appelé *passerelle web sécurisée* : le poste y est dirigé où qu'il se trouve. Le contrôle redevient homogène, mais un fournisseur voit désormais passer toute la navigation.

## 11.4 Ce qu'il fait à la donnée

Il voit toutes les destinations consultées depuis l'organisation et, selon sa configuration, le contenu. C'est une source de journaux très riche sur le comportement des postes. C'est aussi un point sensible : ce journal contient l'historique de navigation nominatif de chaque salarié. Sa conservation et sa consultation sont encadrées par le droit du travail et la protection des données, et les salariés doivent en être informés.

## 11.5 S'il disparaît

Plus aucun poste n'accède à Internet, alors que le réseau fonctionne parfaitement.

### Scénario — « j'ai du réseau, mais pas Internet »

Les postes joignent les serveurs internes, mais aucun site externe ne s'ouvre. On croit le lien Internet coupé. En réalité, le mandataire est en cause, avec parfois la résolution des noms externes, si c'est lui qui la fait. Le schéma aurait dû montrer que la sortie est *applicative*, et pas seulement réseau.

Pour vérifier, on teste depuis un serveur ou un équipement autorisé à sortir directement. Si la connexion aboutit, le lien va bien et le mandataire devient le premier suspect. Un test depuis un poste n'est concluant que si la sortie directe lui est permise, ce qui n'est justement pas souhaitable. C'est l'une des pannes les plus déroutantes pour un utilisateur, parce que tout ce qu'il appelle « le réseau » paraît normal.

## 11.6 Sur un schéma

Il se trouve entre le réseau interne et la bordure. Il manque souvent sur les schémas centrés sur les serveurs, parce qu'il concerne surtout les postes. Notez toutefois que les serveurs aussi ont besoin de sortir, par exemple pour leurs mises à jour : demandez par où.

### Contrainte et coût

Le mandataire contrôle et trace les accès sortants, filtre les destinations et authentifie les utilisateurs. Il devient en échange un point de rupture pour tout accès à Internet, dépend de l'annuaire et produit un gros volume de données nominatives. Le filtrage demande une liste à maintenir et provoque de faux blocages. S'il devient pénible, quelqu'un finira par ouvrir un accès direct « pour tester ». Le principe du coût trouve ici une illustration parfaite.

### Trois tailles — la sortie Internet

Atelier Martin n'a pas de mandataire : la sortie directe est filtrée par le boîtier tout-en-un. HELIOMED a un mandataire au siège et une sortie centralisée. Novaris a choisi la sortie locale, parce que quarante sites remontant leur trafic au siège satureraient les liens et ajouteraient un délai inacceptable.

### Vocabulaire de réunion

| Ce que vous entendrez | Ce que la personne veut dire | À vérifier |
|---|---|---|
| « Ça sort par le proxy » | Le flux passe par le mandataire sortant | Déclaré ou imposé ? Une sortie directe est-elle possible ? |
| « Il faut l'autoriser dans le proxy » | Ajouter une destination à la liste | Qui décide ? Combien d'exceptions existent déjà ? |
| « On a contourné le proxy pour ce serveur » | Une exception a été créée | Depuis quand ? Est-elle encore justifiée ? |

[^c11-passerelle]: ANSSI, *Recommandations relatives à l'interconnexion d'un système d'information à Internet*. https://messervices.cyber.gouv.fr/guides/recommandations-relatives-linterconnexion-dun-si-internet
