---
title: Chapitre 10 — Le pare-feu
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE II — Les composants d'infrastructure
  - index.md
---

C'est probablement le composant le plus dessiné, et celui dont le schéma dit le moins.

## 10.1 À quoi ça sert

Le pare-feu autorise ou refuse un flux entre deux zones, selon des règles. Un routeur fait passer tout ce qui est routable. Dès que l'on veut que certaines choses passent et d'autres non, il faut un composant qui décide, et qui garde une trace de sa décision.

## 10.2 Comment il fonctionne, juste assez pour raisonner

Trois générations coexistent, et elles ne voient pas la même chose. Le **filtrage simple** examine les adresses, les ports et le sens ; il ne sait pas si le flux correspond vraiment au service annoncé. Le **suivi d'état** y ajoute la mémoire des connexions en cours, mais ne regarde pas le contenu. L'**inspection applicative** examine le contenu, à condition que le flux ne soit pas chiffré ou qu'il soit déchiffré au passage.

Le suivi d'état est la notion la plus utile. Un pare-feu qui suit l'état sait qu'une réponse appartient à une connexion qu'il a déjà autorisée. C'est pourquoi autoriser un flux sortant ne revient pas à autoriser un flux entrant.

```text
SANS SUIVI D'ÉTAT
   règle 1 : autoriser interne → Internet, port 443
   règle 2 : autoriser Internet → interne, ports 1024 à 65535
             (il faut ouvrir le retour en grand)

AVEC SUIVI D'ÉTAT
   règle 1 : autoriser interne → Internet, port 443
             (les réponses reviennent, aucune règle entrante nécessaire)
```


Un jeu de règles qui autorise de larges plages en entrée signale donc souvent un équipement ancien, ou une configuration héritée d'une époque où le suivi d'état n'était pas disponible. C'est un signe de strate, au sens du [chapitre 4](../01-partie-i-lire-un-systeme-d-information/04-chapitre-4-la-sedimentation.md).

### Exemple — lire cinq règles

Voici un extrait de politique de filtrage, avec des noms plutôt que des adresses.

| N° | Source | Destination | Service | Action | Commentaire |
|---|---|---|---|---|---|
| 1 | Postes | Proxy | Web | Autoriser | Navigation |
| 2 | Postes d'administration | Serveurs | SSH, RDP | Autoriser | Exploitation |
| 3 | Postes | Serveurs | Tout | Autoriser | Temporaire, projet 2023 |
| 4 | Postes | Serveur de paie | Tout | Refuser | Demande des RH |
| 5 | Tout | Tout | Tout | Refuser | Règle finale |

Sur la plupart des pare-feu, on lit de haut en bas et la première règle qui correspond s'applique. La règle 4 ne sert donc jamais : la règle 3 a déjà laissé passer. Les RH croient la paie protégée, le tableau semble le confirmer, et un poste ordinaire l'atteint. La règle 3 rend aussi la règle 2 inutile, puisqu'elle ouvre l'administration des serveurs à tous les postes. Une seule ligne « temporaire » a vidé la politique de son sens. La règle 5, elle, est la bonne pratique : ce qui n'est pas explicitement autorisé est refusé.

## 10.3 Le même composant, trois placements différents

C'est en variant le placement que l'on comprend la fonction.

![Le même pare-feu placé en bordure, entre deux zones, puis au cœur du réseau](../../../../assets/architecture-des-systemes-d-information-ch10-trois-placements-du-pare-feu.svg){ width="822" }

*Un même pare-feu, trois placements, trois protections différentes.*

Dans le cas A, une seule frontière protège le serveur contre l'extérieur. Si elle est contournée ou compromise, plus rien ne protège. Dans le cas B, un composant compromis dans la DMZ ne suffit pas pour atteindre l'intérieur ; il faut en revanche maintenir deux jeux de règles, parfois chez deux constructeurs, et les échanges au sein de chaque zone restent hors de portée. Dans le cas C, la frontière côté Internet ne vous appartient plus : votre pare-feu ne protège que le lien privé, et rien de ce qui se passe chez le fournisseur.

Devant un pare-feu dessiné sur un schéma, posez six questions :

1. Quelle frontière matérialise-t-il exactement ?
2. Qu'est-ce qui le contourne ? Un lien direct, une machine à deux interfaces ?
3. Combien de règles contient-il, et quand ont-elles été revues ?
4. Qui l'administre, et depuis où ?
5. Que se passe-t-il s'il tombe ?
6. Que signifie « paire redondée » ici ?

La troisième est celle qui révèle le plus. Un pare-feu dont les règles n'ont pas été revues depuis six ans autorise probablement des flux dont personne ne connaît plus l'usage. Chaque projet ajoute des règles, presque aucun n'en retire. L'ANSSI consacre d'ailleurs un guide à la définition d'une politique de filtrage lisible et maintenable[^c10-filtrage].

La quatrième est devenue la plus urgente. Un pare-feu ou une passerelle d'accès distant est lui-même un logiciel, exposé à Internet et rarement surveillé par les outils installés sur les postes et les serveurs. Depuis plusieurs années, les vulnérabilités des équipements de bordure figurent parmi les voies d'entrée les plus exploitées, comme le rappelle l'ANSSI dans ses panoramas annuels[^c10-panorama]. Le composant chargé de protéger doit donc être corrigé en priorité, et son interface d'administration ne doit jamais être accessible depuis Internet.

## 10.4 Ce qu'il fait à la donnée

Cela dépend de sa génération. Il regarde les extrémités et les ports, ou bien il inspecte le contenu applicatif, ou encore il déchiffre pour inspecter. Dans ce dernier cas, il voit tout en clair, ce qui en fait un équipement extrêmement sensible.

## 10.5 « Paire redondée » : ce que cela signifie réellement

Deux pare-feu dessinés côte à côte peuvent décrire trois situations. En mode **actif / passif**, le second attend et prend le relais si le premier tombe. En mode **actif / actif**, les deux traitent du trafic. **En série**, ils forment deux barrières successives, souvent de constructeurs différents, pour qu'une faille propre à l'un n'ouvre pas tout.

Le principe de preuve s'applique ici avec force. Dans une paire, plusieurs choses restent communes. La *configuration* est répliquée : une règle erronée se retrouve sur les deux. La *version logicielle* est la même : une vulnérabilité les touche tous les deux. L'*alimentation*, la *baie* et le *site* peuvent être partagés. L'*administrateur* est le même, et son erreur aussi.

> **Une paire redondée protège contre la panne d'un équipement. Elle ne protège contre à peu près rien d'autre.**

## 10.6 S'il disparaît

Trois cas opposés se présentent, et c'est ce qui rend ce composant intéressant. S'il est en coupure, sans contournement, plus rien ne passe et le service s'arrête : la frontière était réelle. S'il est redondé, le second prend le relais, à condition que la bascule fonctionne. S'il est contourné par un chemin oublié, rien ne change : la frontière était fictive.

### Scénario — le pare-feu tombe et rien ne se passe

Un pare-feu est arrêté pour maintenance. Aucun utilisateur ne signale quoi que ce soit. On conclut volontiers que la bascule a fonctionné. Peut-être. Mais peut-être aussi que le trafic passait déjà ailleurs. Le schéma aurait dû montrer tous les chemins entre les deux zones, pas seulement celui-là. Pour trancher, on regarde le compteur de sessions du second pare-feu : a-t-il vraiment repris le trafic ?

Arrêter un composant pendant une fenêtre planifiée et observer si quelque chose change est l'un des tests les plus instructifs qui soient. Quand rien ne change, ce n'est pas toujours une bonne nouvelle.

## 10.7 Sur un schéma

Il est presque toujours dessiné, et presque toujours sur une frontière. Deux pare-feu côte à côte évoquent une redondance ; deux pare-feu en série, une double barrière.

Le piège de lecture est de croire que le dessin garantit le filtrage. Un pare-feu dessiné ne dit rien de ses règles, et une frontière peut être matérialisée par un équipement dont la règle est « tout autoriser ».

### Contrainte et coût

Le pare-feu contrôle ce qui traverse une frontière, garde la trace des flux refusés et peut inspecter le contenu. Le prix à payer est un ensemble de règles qui a tendance à croître sans cesse, un volume de journaux considérable et, si l'on inspecte, un délai supplémentaire et un point où tout passe en clair. Le redonder suppose deux équipements et une bascule à tester.

### Trois tailles — les pare-feu

Atelier Martin a un boîtier unique qui sert de routeur, de pare-feu et d'accès distant. HELIOMED en a deux en redondance. Novaris en exploite plusieurs dizaines. Ce qui les multiplie est le nombre de frontières à contrôler, pas la taille.

### Vocabulaire de réunion

| Ce que vous entendrez | Ce que la personne veut dire | À vérifier |
|---|---|---|
| « C'est dans la DMZ » | Le composant est publié | Y a-t-il une seconde frontière derrière ? |
| « On a une paire HA » | Deux pare-feu redondés | Actif/passif ou actif/actif ? La bascule a-t-elle été testée ? |
| « Le flux est ouvert » | Une règle autorise ce trafic | Dans quel sens ? Depuis quand ? Qui l'a demandée ? |
| « On met une règle any-any en attendant » | On autorise tout, temporairement | Quelle date de fin, et qui la supprimera ? |

[^c10-filtrage]: ANSSI, *Recommandations pour la définition d'une politique de filtrage réseau d'un pare-feu*. https://messervices.cyber.gouv.fr/guides/definition-dune-politique-de-pare-feu
[^c10-panorama]: ANSSI, CERT-FR, *Panorama de la cybermenace*, publication annuelle. https://www.cert.ssi.gouv.fr/cti/
