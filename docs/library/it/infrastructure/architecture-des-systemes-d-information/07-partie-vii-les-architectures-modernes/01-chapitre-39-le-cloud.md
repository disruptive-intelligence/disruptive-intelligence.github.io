---
title: Chapitre 39 — Le cloud
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE VII — Les architectures modernes
  - index.md
---

## 39.1 La question qui structure tout le chapitre

> **Qu'est-ce qui disparaît du schéma sans disparaître du système ?**

Le fournisseur masque une partie de l'infrastructure. Mais le réseau, les identités, les données, les dépendances, les secrets et la résilience existent toujours. Ils ont changé de forme, et souvent de responsable.

![Rangées de serveurs sur des rayonnages dans un centre de données](../../../../assets/architecture-des-systemes-d-information-centre-donnees.webp)

*Un centre de données en Lituanie. Le cloud, c'est d'abord cela : des machines, dans un bâtiment, chez quelqu'un. Image : BalticServers.com, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:BalticServers_data_center.jpg), [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.fr).*

## 39.2 Ce qui change et ce qui ne change pas

Les trois familles de flux restent les mêmes. Ce qui change, c'est qui les exploite. Les points de rupture demeurent, mais leur emplacement et leur visibilité changent. Il faut toujours authentifier, avec un autre composant. La donnée se trouve toujours quelque part, et il faut savoir où.

Quant à l'accumulation des strates, décrite au [chapitre 4](../01-partie-i-lire-un-systeme-d-information/04-chapitre-4-la-sedimentation.md), elle s'accélère. Obtenir une machine demandait des semaines ; cela prend quelques minutes. Des ressources créées pour un essai ne sont jamais supprimées, ni même inventoriées.

## 39.3 La frontière de responsabilité

| | Sur site | Infrastructure louée (IaaS) | Plateforme (PaaS) | Logiciel en ligne (SaaS) |
|---|---|---|---|---|
| Données | Vous | Vous | Vous | Vous |
| Accès et identités | Vous | Vous | Vous | Vous |
| Configuration | Vous | Vous | Vous | Vous |
| Application | Vous | Vous | Vous | Fournisseur |
| Exécution | Vous | Vous | Fournisseur | Fournisseur |
| Système | Vous | Vous | Fournisseur | Fournisseur |
| Virtualisation | Vous | Fournisseur | Fournisseur | Fournisseur |
| Matériel | Vous | Fournisseur | Fournisseur | Fournisseur |

Les trois premières lignes restent à votre charge dans tous les modèles. Vous répondez des données que vous placez, des identités qui y accèdent et des choix de configuration qui vous sont offerts.

Une nuance compte, surtout pour les logiciels en ligne : *responsable* ne signifie pas *maître de tous les réglages*. Le fournisseur décide de ce qui est configurable, et règle lui-même une partie du reste, comme le cloisonnement entre clients ou la durée de conservation de certains journaux. Demandez donc : *quels réglages ce service m'offre-t-il, et lesquels décide-t-il à ma place ?*

Prenons trois services d'une même entreprise. Sur une *machine virtuelle louée*, une faille du système d'exploitation est à corriger par vous. Sur une *base de données managée*, le fournisseur corrige le moteur, mais un compte administrateur sans second facteur reste votre affaire, comme le choix de la rendre joignable depuis Internet. Sur une *messagerie en ligne*, vous ne corrigez plus rien ; en revanche, une règle qui transfère tous les courriels d'un directeur vers l'extérieur ne sera remarquée que si *vous* la cherchez.

Une erreur courante consiste à croire qu'il existe *une* frontière de responsabilité. Il y en a une *par service*, et une organisation utilise souvent les quatre modèles à la fois.

## 39.4 Six comparaisons, et ce que chacune coûte

Pour chaque transformation, posez trois questions : qu'est-ce que je n'exploite plus ? qu'est-ce que je dois toujours concevoir ? quelle nouvelle dépendance ai-je achetée ?

### A — Sur site contre infrastructure louée

On n'exploite plus le matériel, l'alimentation ni la virtualisation. On conçoit toujours le système, les correctifs, les sauvegardes, le réseau et les identités. On dépend désormais de la disponibilité du fournisseur et d'une facturation à l'usage. Un point surprend souvent : les correctifs du système restent entièrement à votre charge. *Louer une machine ne la maintient pas.*

### B — Infrastructure louée contre plateforme managée

On n'exploite plus le système ni ses correctifs. On conçoit toujours l'application, les données, les accès et l'architecture. Le coût caché est le calendrier : c'est le fournisseur qui décide quand une version change ou disparaît. On y gagne en exploitation et on y perd en maîtrise, avec un retour en arrière plus difficile.

### C — Machine virtuelle contre conteneur

On n'exploite plus un système complet par application. On conçoit toujours l'image, les dépendances qu'elle embarque et l'orchestration. Le piège est de croire que le système a disparu : une partie en est *déplacée dans l'image*. Une image que l'on ne reconstruit jamais contient des composants jamais corrigés. La maintenance a changé de main, et parfois plus personne ne s'en sent responsable.

### D — Base auto-hébergée contre base managée

On n'exploite plus les correctifs, les sauvegardes automatiques ni la réplication. On conçoit toujours le schéma de données, les accès et la performance. On découvre souvent après coup que certaines opérations d'administration ne sont plus possibles. Le confort se paie en souplesse.

### E — Monolithe contre microservices

On n'a plus un déploiement unique pour tout. On doit concevoir les contrats entre services et la cohérence des données. Surtout, le réseau devient un composant du système : un appel entre deux services peut se perdre, tarder, arriver deux fois, ou réussir sans que l'appelant le sache.

### F — Tunnel chiffré contre interconnexion dédiée

On n'exploite plus de passerelle de chiffrement. On conçoit toujours le routage, les identités et la résolution de noms. On dépend d'un lien contractuel, long à mettre en place. Une interconnexion dédiée donne un lien privé et performant, qui n'est pas forcément chiffré. Et elle ne règle ni l'identité, ni la résolution, ni les dépendances entre applications.

### À reconnaître — SASE, SSE, CASB

Un avertissement d'abord : ces sigles viennent en partie de catégories de marché, inventées par des cabinets d'analyse. Deux produits qui portent le même sigle ne font pas forcément la même chose.

Le **SASE** réunit dans une même offre des fonctions de WAN et de sécurité, délivrées depuis le cloud. Le **SSE** en est la partie sécurité, sans le WAN. Le **CASB** apporte visibilité et contrôle sur l'usage des services en ligne : qui utilise quoi, avec quelles données.

![Des postes nomades et des sites qui passent par un service de sécurité en ligne](../../../../assets/architecture-des-systemes-d-information-ch39-sase.svg){ width="770" }

*Les contrôles se rapprochent des utilisateurs, hors de votre infrastructure.*

Quand les applications sont en ligne et les postes nomades, faire remonter le trafic au siège pour le contrôler perd son sens. Les contrôles se rapprochent donc des utilisateurs. En échange, ils quittent votre infrastructure. Si le service est indisponible, vos postes peuvent ne plus accéder à rien. Votre visibilité dépend de ce que le fournisseur expose, et il est difficile d'en changer. Ce fournisseur voit aussi passer le trafic de vos salariés, y compris personnel, ce qui engage le droit des données personnelles et l'information des représentants du personnel.

En réunion, « on passe en SASE » appelle la question « quelles fonctions, exactement ? ». « Le CASB voit nos SaaS » veut dire qu'il voit ceux qu'il connaît. Et « c'est du Zero Trust » désigne un modèle, pas un produit : demandez quelle décision d'architecture se cache derrière. Le cours [Zero Trust](../../../../cyber/notions/zero-trust.md) détaille ce modèle.

## 39.5 Ce qui devient invisible

Sur site, le réseau se compose de segments et d'équipements. Dans le cloud, ce sont des *règles logiques*, sans appareil à montrer du doigt. Une machine n'est plus dans une baie : c'est un identifiant et une région. Une frontière n'est plus un pare-feu, mais des groupes de règles, beaucoup plus nombreux. Une sauvegarde n'est plus un serveur, mais une option. Une redondance n'est plus un second équipement, mais une case cochée, ou non.

Ces deux derniers points réservent le plus de mauvaises surprises. Selon les services, la sauvegarde est activée d'office avec une courte durée de conservation, ou ne l'est pas du tout. Aucun dispositif central ne rattrape un oubli, à moins que vous ne l'ayez construit.

### Scénario — la ressource supprimée par erreur n'était pas sauvegardée

Une base est supprimée, et il n'existe aucune sauvegarde. On croit que la sauvegarde a échoué. En réalité, elle n'avait jamais été activée, ou elle a disparu avec la ressource. Le schéma n'aurait rien montré, puisqu'une sauvegarde cloud n'est pas un composant mais un *paramètre*. Il faut donc vérifier la configuration, conserver une copie dans un autre compte, et protéger les ressources importantes contre la suppression.

## 39.6 Ce qui reste entièrement à votre charge

Retenez cette liste, car elle survivra à tous les modèles :

- les **données** : où elles sont, qui y accède, combien de copies existent ;
- les **identités** : qui peut faire quoi, et qui peut le changer ;
- la **configuration** : ce qui est activé, exposé, sauvegardé ;
- les **dépendances** : ce que votre service appelle, et ce qui l'appelle ;
- les **secrets** : où ils vivent, et qui les voit ;
- la **résilience** : ce qui se passe si une région tombe ;
- la **réversibilité** : ce que coûterait un changement de fournisseur.

La résilience n'est pas théorique. Le 20 octobre 2025, un incident de résolution de noms dans une région d'Amazon Web Services a perturbé pendant des heures de très nombreux services dans le monde, y compris chez des clients qui ignoraient en dépendre. Quant à la réversibilité, le règlement européen sur les données, applicable depuis le 12 septembre 2025, oblige les fournisseurs à faciliter le changement de prestataire[^c39-data]. Il ne supprime pas le travail de migration.

### Contrainte et coût

Le cloud permet d'obtenir une ressource en quelques minutes, de payer à l'usage, de déléguer les couches basses et d'absorber une charge variable. Il crée des ressources non déclarées, une dépendance à un tiers, une facture variable, des ressources oubliées qui continuent de coûter, une réversibilité limitée et un calendrier de versions subi.

### Vocabulaire de réunion

| Ce que vous entendrez | Ce que la personne veut dire | À vérifier |
|---|---|---|
| « C'est dans le cloud » | La ressource est chez un fournisseur | Quel modèle ? La responsabilité en dépend |
| « C'est managé » | Le fournisseur exploite une partie | Laquelle ? Les correctifs ? Les sauvegardes ? |
| « On est multi-région » | La ressource existe à deux endroits | Bascule automatique ou manuelle ? Testée ? |
| « Le cloud est plus sûr » | Le fournisseur sécurise son socle | Données, accès et configuration restent à vous |

[^c39-data]: Règlement (UE) 2023/2854 du 13 décembre 2023 sur les données (*Data Act*), chapitre VI. https://eur-lex.europa.eu/eli/reg/2023/2854/oj?locale=fr
