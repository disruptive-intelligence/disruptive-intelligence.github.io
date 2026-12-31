---
title: Chapitre 11 — Le proxy (serveur mandataire)
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE II — Les composants d'infrastructure
  - index.md
---

## 11.1 À quoi ça sert

Le proxy, ou *serveur mandataire* en français, concentre les accès des postes internes vers l'extérieur en un point unique, où l'on peut filtrer, journaliser et authentifier.

Sans lui, six cents postes sortent chacun de leur côté à travers le pare-feu. On peut filtrer par adresse et par port, mais pas savoir facilement quel site a été consulté ni par qui, ni bloquer une catégorie de destinations. Le proxy déplace le point de décision du niveau réseau au niveau applicatif.

## 11.2 Comment il fonctionne, juste assez pour raisonner

Sans proxy, le poste s'adresse directement au site, et le pare-feu voit une adresse interne, une adresse externe et un port. Avec un proxy, le poste s'adresse à lui, et c'est lui qui contacte le site. Il connaît l'utilisateur, puisqu'il l'authentifie. Il connaît la destination demandée. Il peut refuser selon une catégorie. Et il enregistre le tout.

![Le poste ouvre une connexion vers le proxy, qui en ouvre une seconde vers le site ; la sortie directe est bloquée](../../../../assets/architecture-des-systemes-d-information-ch11-chemin-par-le-proxy.svg){ width="880" }

*Deux connexions distinctes, et une sortie directe refusée par le pare-feu.*

Le schéma montre l'essentiel : il n'y a pas *une* connexion du poste au site, mais **deux**, dos à dos. Le site voit l'adresse du proxy ou celle du pare-feu, jamais celle du poste. C'est aussi ce qui explique la phrase « les postes n'ont pas accès à Internet », à laquelle le [§25 bis.2](../04-partie-iv-les-reseaux-et-les-zones/03-chapitre-25-bis-l-interconnexion-le-rie-et-l-acces.md#25-bis2-ce-que-veut-dire-les-postes-nont-pas-acces-a-internet) répond en détail.

Deux modes de mise en œuvre existent, et ils ne donnent pas le même résultat. Dans le mode **déclaré**, le poste est configuré pour utiliser le proxy ; un logiciel qui ignore cette configuration sort directement, si le pare-feu le permet. Dans le mode **imposé**, le trafic est redirigé sans que le poste le sache ; il devient difficile à contourner, mais certains protocoles s'en accommodent mal.

La différence est décisive. Un proxy déclaré encadre les usages coopératifs. Il n'arrête pas un logiciel malveillant, qui n'a aucune raison de respecter la configuration du navigateur. La question à poser est donc : *le pare-feu autorise-t-il une sortie directe, ou tout doit-il passer par le proxy ?* La recommandation classique est de refuser toute sortie qui ne vient pas de lui[^c11-passerelle].

### Exemple — ce que le proxy voit d'une page chiffrée

Marie consulte un article sur un site en HTTPS. Son navigateur demande au proxy un passage vers ce site, puis chiffre directement avec lui à travers ce passage. Le proxy note le nom du site, l'heure, le compte de Marie, la durée et le volume. Il ne connaît ni la page lue, ni ce qui a été saisi dans un formulaire.

Pour voir le contenu, il doit déchiffrer au passage. C'est l'*inspection TLS* : il présente au poste un certificat émis par l'autorité interne, lit, puis rechiffre vers le site. On détecte alors un fichier malveillant dans un flux chiffré, mais le proxy concentre tous les contenus en clair. L'ANSSI demande que cette inspection soit étudiée et maîtrisée, avec une liste de sites que l'on n'inspecte pas, comme les banques[^c11-passerelle]. Un indice trahit l'inspection : le certificat affiché par le navigateur est signé par votre organisation, et non par une autorité publique.

## 11.3 Deux architectures de sortie

![Une sortie Internet centralisée au siège, puis une sortie locale sur chaque site](../../../../assets/architecture-des-systemes-d-information-ch11-deux-architectures-de-sortie.svg){ width="770" }

*Sortie centralisée ou sortie locale.*

La sortie **centralisée** offre un seul point de contrôle et de journalisation, mais aussi un point de rupture unique. Le trafic des sites distants remonte au siège, ce qui ajoute un délai, et une coupure du lien prive le site d'Internet. La sortie **locale** supprime cette dépendance et ce délai. Elle multiplie en revanche les points à maintenir, et les journaux se trouvent répartis : les rapprocher devient un travail.

La contrainte qui décide est toujours la même : *le site doit-il garder son accès à Internet si le lien vers le siège tombe ?*

Un troisième cas s'est imposé avec le télétravail. Hors des murs, les postes nomades ne passent par aucun proxy, sauf si un tunnel les y ramène. Une organisation dont un tiers des postes est nomade a donc, en pratique, deux politiques de sortie, alors que le schéma n'en montre qu'une. C'est pour cela que beaucoup d'organisations confient désormais cette fonction à un service en ligne, parfois appelé *passerelle web sécurisée* : le poste y est dirigé où qu'il se trouve. Le contrôle redevient homogène, mais un fournisseur voit désormais passer toute la navigation.

## 11.4 Ce qu'il fait à la donnée

Il voit toutes les destinations consultées depuis l'organisation et, selon sa configuration, le contenu. C'est une source de journaux très riche sur le comportement des postes. C'est aussi un point sensible : ce journal contient l'historique de navigation nominatif de chaque salarié. Sa conservation et sa consultation sont encadrées par le droit du travail et la protection des données, et les salariés doivent en être informés.

## 11.5 S'il disparaît

Plus aucun poste n'accède à Internet, alors que le réseau fonctionne parfaitement.

### Scénario — « j'ai du réseau, mais pas Internet »

Les postes joignent les serveurs internes, mais aucun site externe ne s'ouvre. On croit le lien Internet coupé. En réalité, le proxy est en cause, avec parfois la résolution des noms externes, si c'est lui qui la fait. Le schéma aurait dû montrer que la sortie est *applicative*, et pas seulement réseau.

Pour vérifier, on teste depuis un serveur ou un équipement autorisé à sortir directement. Si la connexion aboutit, le lien va bien et le proxy devient le premier suspect. Un test depuis un poste n'est concluant que si la sortie directe lui est permise, ce qui n'est justement pas souhaitable. C'est l'une des pannes les plus déroutantes pour un utilisateur, parce que tout ce qu'il appelle « le réseau » paraît normal.

## 11.6 Sur un schéma

Il se trouve entre le réseau interne et la bordure. Il manque souvent sur les schémas centrés sur les serveurs, parce qu'il concerne surtout les postes. Notez toutefois que les serveurs aussi ont besoin de sortir, par exemple pour leurs mises à jour : demandez par où.

### Contrainte et coût

Le proxy contrôle et trace les accès sortants, filtre les destinations et authentifie les utilisateurs. Il devient en échange un point de rupture pour tout accès à Internet, dépend de l'annuaire et produit un gros volume de données nominatives. Le filtrage demande une liste à maintenir et provoque de faux blocages. S'il devient pénible, quelqu'un finira par ouvrir un accès direct « pour tester ». Le principe du coût trouve ici une illustration parfaite.

### Trois tailles — la sortie Internet

Atelier Martin n'a pas de proxy : la sortie directe est filtrée par le boîtier tout-en-un. HELIOMED a un proxy au siège et une sortie centralisée. Novaris a choisi la sortie locale, parce que quarante sites remontant leur trafic au siège satureraient les liens et ajouteraient un délai inacceptable.

### Vocabulaire de réunion

| Ce que vous entendrez | Ce que la personne veut dire | À vérifier |
|---|---|---|
| « Ça sort par le proxy » | Le flux passe par le proxy, au sens strict | Déclaré ou imposé ? Une sortie directe est-elle possible ? |
| « Il faut l'autoriser dans le proxy » | Ajouter une destination à la liste | Qui décide ? Combien d'exceptions existent déjà ? |
| « On a contourné le proxy pour ce serveur » | Une exception a été créée | Depuis quand ? Est-elle encore justifiée ? |

[^c11-passerelle]: ANSSI, *Recommandations relatives à l'interconnexion d'un système d'information à Internet*. https://messervices.cyber.gouv.fr/guides/recommandations-relatives-linterconnexion-dun-si-internet
