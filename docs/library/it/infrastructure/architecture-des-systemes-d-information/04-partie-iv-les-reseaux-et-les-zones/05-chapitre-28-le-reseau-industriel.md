---
title: Chapitre 28 — Le réseau industriel
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE IV — Les réseaux et les zones
  - index.md
---

Ici, les règles s'inversent.

## 28.1 L'inversion des priorités

| | Système de gestion | Système industriel |
|---|---|---|
| Priorité première | Souvent la confidentialité | La sûreté des personnes et la disponibilité |
| Durée de vie d'un équipement | De 3 à 6 ans | De 15 à 30 ans |
| Fenêtre d'arrêt | Nuits et week-ends | Arrêts de production planifiés sur l'année |
| Correctif | Appliqué selon un processus | Validé par le constructeur, ou impossible |
| Conséquence d'une erreur | Perte de données, indisponibilité | Atteinte possible aux personnes ou à l'environnement |
| Qui décide | La direction des systèmes d'information | La production, et parfois un organisme certificateur |

L'industriel n'est pas « en retard ». Ses contraintes sont différentes, et plus fortes. Un système qui pilote une machine ne peut pas redémarrer parce qu'un correctif l'exige.

La dernière ligne est celle que l'on oublie, et elle bloque beaucoup de projets. Modifier un système industriel peut invalider une certification, une garantie ou une homologation de sûreté. Ce n'est pas une question de volonté.

## 28.2 Ce qu'on y trouve

L'**automate** pilote une machine ou un processus. Il est souvent ancien, avec peu de mémoire et parfois sans authentification. Le **poste de supervision** affiche l'état et permet de commander ; son système est souvent figé par le constructeur. Le serveur d'**historisation** enregistre les mesures, et constitue fréquemment le point de contact avec le monde de la gestion. Le **poste d'ingénierie** programme les automates. La **passerelle** fait communiquer les deux mondes, et c'est le point le plus exposé.

![Trois automates programmables industriels : un petit modèle, un modèle compact et un modèle à modules enfichables](../../../../assets/architecture-des-systemes-d-information-automate.webp)

*Des automates de trois tailles. Le modèle de droite reçoit des modules selon les capteurs et les moteurs à piloter. Image : Bisgaard, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Programmable_logic_controller.jpg), [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.fr).*

Le poste d'ingénierie mérite une attention particulière. Il détient les programmes des automates, parfois les seuls exemplaires. Le compromettre permet de modifier ce qu'une machine fait *physiquement* ; le perdre peut rendre un automate très difficile à reprogrammer.

## 28.3 Pourquoi l'authentification y est souvent absente

Il est important de le comprendre pour ne pas juger trop vite. L'*ancienneté* joue : un automate de 2004 ne connaissait souvent pas la notion d'authentification. La *sûreté* aussi : en cas d'urgence, un opérateur doit pouvoir agir sans délai. La *disponibilité* également : un mécanisme d'authentification est un composant de plus qui peut tomber. L'*isolement supposé*, enfin : le réseau était censé être séparé, et il l'était, en 2004.

La sécurité de ces systèmes reposait sur l'isolement physique. C'est cet isolement qui a disparu. La conception, elle, était cohérente avec son époque.

## 28.4 La frontière entre les deux mondes

```mermaid
flowchart TB
  subgraph A["A. Séparation totale"]
    A1[Gestion]
    A2[Industriel]
  end
  subgraph B["B. Passerelle à sens unique"]
    B1[Industriel] --> B2[Historisation] --> B3[Gestion]
  end
  subgraph C["C. Lien filtré à double sens"]
    C1[Industriel] <--> C2[Pare-feu] <--> C3[Gestion]
  end
```


Dans la **séparation totale**, les données transitent par un support amovible. C'est contraignant, de moins en moins praticable, et le support devient lui-même le vecteur d'attaque. Avec une **passerelle à sens unique**, les données remontent et rien ne descend. C'est le modèle le plus protecteur, parfois garanti par un équipement physique appelé *diode*. Il suppose que rien n'ait besoin de descendre, ce qu'il faut vérifier. Le **lien filtré à double sens** est très répandu, et le plus exposé, car chaque règle ajoutée réduit la séparation.

Le lien créé chez HELIOMED en 2018 relève du troisième modèle. Devant toute passerelle industrielle, demandez : *dans quel sens circule-t-elle, qui l'a décidé et quand ?* Pour aller plus loin, la norme IEC 62443 découpe un système industriel en zones et en conduits, et le NIST publie un guide complet et gratuit[^c28-nist].

## 28.5 Les quatre chemins qui traversent malgré la séparation

Même quand on croit la séparation totale, quatre chemins existent souvent, et aucun n'est dessiné. Le **poste d'ingénierie** est parfois connecté aux deux mondes. La **télémaintenance du constructeur** donne un accès distant à un tiers. Le **support amovible** transporte programmes et données. Le **portable d'un intervenant** se branche sur les deux réseaux, à des moments différents.

La télémaintenance est celle qui inquiète le plus en audit. Prévue au contrat, elle donne souvent un accès permanent à un système de production, créé il y a dix ans et rarement réexaminé. Elle devrait être activée à la demande, tracée, puis refermée.

### Scénario — la production s'arrête après une mise à jour bureautique

Une ligne de production s'arrête, sans aucune intervention sur le réseau industriel. On cherche une panne mécanique. En réalité, le poste de supervision dépend d'un service du réseau bureautique : annuaire, résolution de noms ou serveur de licences. Le schéma aurait dû montrer les dépendances de l'industriel *vers* la gestion. La correction consiste à rendre le réseau industriel autonome pour ses propres dépendances.

Ce scénario plaide pour la séparation mieux que n'importe quel argument de sécurité. Une dépendance non maîtrisée transforme un incident bureautique en arrêt de production. La réalité en fournit une variante célèbre : en mai 2021, l'entreprise américaine Colonial Pipeline a arrêté elle-même son oléoduc après une attaque par rançongiciel qui touchait son réseau de gestion. Faute de certitude sur la frontière entre les deux mondes, elle a préféré tout couper[^c28-cisa].

## 28.6 Ce qu'on peut faire, et ce qu'on ne peut pas

| Action | Réseau de gestion | Réseau industriel |
|---|---|---|
| **Corriger** | Selon un processus | Seulement si le constructeur valide, pendant un arrêt planifié |
| **Installer un agent** | Oui | Rarement : ressources, garantie, certification |
| **Balayer activement** | Oui | À proscrire sans accord : un balayage peut arrêter un automate |
| **Observer passivement** | Oui | Oui, c'est la méthode de référence |
| **Segmenter** | Oui | Oui, et c'est la mesure principale |
| **Journaliser** | Oui | En partie, beaucoup d'équipements ne produisent rien |

L'interdiction du balayage actif n'est pas une précaution excessive. Certains automates anciens cessent de fonctionner face à un trafic qu'ils n'attendent pas. Un outil de sécurité peut alors provoquer l'incident qu'il devait prévenir.

### Contrainte et coût

Relier l'industriel à la gestion permet de remonter des données de production et crée un chemin vers le monde industriel. Superviser à distance suppose un accès à protéger avec un soin particulier. Séparer totalement impose des transferts manuels, lents et eux-mêmes risqués. Rendre l'industriel autonome oblige à dupliquer des composants : résolution, annuaire, horloge.

### Trois tailles — l'industriel

Atelier Martin a deux machines à commande numérique. Sur le papier, elles se trouvent dans un segment « atelier ». En pratique, celui-ci est routé sans aucun filtrage vers la bureautique : un poste infecté les atteint directement. C'est le risque le plus élevé de son architecture, et personne ne l'a identifié. HELIOMED a un segment séparé à Saint-Étienne, avec le lien de 2018. Novaris n'a pas d'activité industrielle, mais ses entrepôts automatisés soulèvent les mêmes questions.

Le cas d'Atelier Martin est le plus instructif. Une petite organisation n'échappe pas à la contrainte industrielle : elle l'ignore. L'absence de séparation n'est pas un arbitrage quand personne n'a posé la question.

### Vocabulaire de réunion

| Ce que vous entendrez | Ce que la personne veut dire | À vérifier |
|---|---|---|
| « C'est isolé » | Le réseau industriel est séparé | Les quatre chemins du §28.5 existent-ils ? |
| « On ne peut pas patcher » | Le constructeur ne valide pas | Est-ce vérifié ou supposé ? La validation existe parfois |
| « Le constructeur a un accès » | Une télémaintenance | Permanente ou à la demande ? Tracée ? |
| « On a mis une DMZ industrielle » | Une zone intermédiaire | Dans quel sens circulent les flux ? |

## 🔬 Mini-lab 7 — Tracer les zones sur un schéma qui n'en montre aucune

L'objectif est de reconstituer un découpage en zones à partir des seuls composants et flux. Comptez trente-cinq minutes.

```mermaid
flowchart TB
  I((Internet)) --- P1["P1 : filtre les flux entrants"]
  P1 --- P2["P2 : reçoit du 443, émet du 8080"]
  P2 --- S1["S1 : serveur web"]
  S1 --- S2["S2 : serveur applicatif"]
  S2 --- S3["S3 : serveur de fichiers"]
  S2 --- S5[("S5 : base de données")]
  P2 --- S4["S4 : annuaire"]
  S4 --- PO["400 postes"]
  PO --- S6["S6 : poste de supervision"]
  S6 --- S7["S7 : passerelle"]
  S7 --- AU["Automates"]
```


1. Combien de zones distinguez-vous, et où passent les frontières ?
2. Quels composants sont mal placés ?
3. Que manque-t-il ?

**Corrigé**

*Cinq zones.* L'extérieur, avec Internet. La bordure, avec P1. La zone démilitarisée, avec P2, dont la seconde frontière n'est pas représentée. L'interne, avec S1 à S5 et les 400 postes. L'industriel, avec S6, S7 et les automates, sans aucun équipement de filtrage entre les postes et S6.

*Trois anomalies.* Il n'y a pas de frontière visible entre la zone démilitarisée et l'intérieur : P2 compromis atteint S1, puis tout le reste. S6 est joignable depuis les 400 postes : un poste compromis atteint la supervision industrielle sans traverser de filtre. S4, l'annuaire, semble partager le segment des postes, alors qu'il devrait se trouver dans un segment de serveurs.

*Ce qui manque.* La résolution de noms, sans laquelle aucun de ces flux n'aurait lieu. Le réseau d'administration : comment gère-t-on ces serveurs, depuis les 400 postes ? La sauvegarde, alors que S5 contient les données. Les segments internes : les postes et les serveurs partagent-ils le même ? Le sens des flux, puisqu'aucun trait n'est fléché. Et le sens de la passerelle S7, à sens unique ou à double sens, qui change tout.

Trois erreurs sont attendues. Certains comptent quatre zones et oublient la bordure, alors que P1 et P2 ne jouent pas le même rôle. D'autres ne relèvent pas l'absence de la seconde frontière, l'anomalie la plus discrète et la plus lourde : seule son absence la trahit. D'autres enfin trouvent normal le lien vers S6 parce qu'il est dessiné, alors qu'un trait indique une possibilité, pas une autorisation.

## Ce que vous savez à la fin de la Partie IV

Vous savez qu'un pare-feu entre deux zones ne protège pas des échanges à l'intérieur de chacune, et qu'une segmentation contournée protège moins qu'une segmentation absente. Vous savez qu'une zone démilitarisée se définit par sa seconde frontière, et que relier deux réseaux n'en fait pas un seul périmètre de confiance.

Vous savez demander à un site distant ce qui survit si le lien tombe. Vous savez que le chemin d'administration est plus puissant que ce qu'il administre, et qu'un rebond joignable depuis la bureautique ajoute une étape, pas une frontière. Vous savez que les priorités s'inversent dans l'industriel, et que le sans-fil peut être une porte directe sur le réseau interne.

Reste à voir ce qui circule réellement dans tout cela, par quels chemins, et pourquoi certains ne sont jamais dessinés. C'est l'objet de la Partie V, le cœur du cours.

[^c28-nist]: NIST, *SP 800-82 Rev. 3 : Guide to Operational Technology (OT) Security*, 2023. https://csrc.nist.gov/pubs/sp/800/82/r3/final
[^c28-cisa]: CISA et FBI, *DarkSide Ransomware : Best Practices for Preventing Business Disruption from Ransomware Attacks* (AA21-131A), 2021. https://www.cisa.gov/news-events/cybersecurity-advisories/aa21-131a

---
