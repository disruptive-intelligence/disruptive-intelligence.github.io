---
title: Chapitre 7 — Les acteurs et leurs langues
source: IT/06 Infrastructure & architecture/Cloud/Cloud — briques, flux et rattachement.md
note: Cloud — briques, flux et rattachement
up:
- - Cloud — briques, flux et rattachement
  - ../index.md
- - Partie I — Comprendre le cloud
  - index.md
---

## 7.1 Les trois géants et les autres

Au troisième trimestre 2026, Amazon représentait environ 26 % du marché mondial des infrastructures cloud, Microsoft 19 % et Google 16 %[^c7-part]. Le reste se partage entre des groupes chinois, Oracle, IBM, des spécialistes du calcul pour l'intelligence artificielle et des fournisseurs européens comme OVHcloud, Scaleway, Outscale, IONOS ou Hetzner.

Chaque grand fournisseur a son tempérament. AWS possède le catalogue le plus vaste et une logique d'assemblage de petites pièces. Azure s'intègre étroitement à l'annuaire et aux logiciels de Microsoft, ce qui explique son succès dans les entreprises. Google Cloud se distingue par les données, Kubernetes et son réseau. Les européens proposent un catalogue plus court, des prix souvent plus lisibles et un cadre juridique différent.

![Centre de données de Google au pied de collines, avec ses tours de refroidissement](../../../../assets/cloud-briques-flux-et-rattachement-dalles.webp)

*Un centre de données de Google à The Dalles, dans l'Oregon. Les équipements visibles à l'extérieur servent surtout au refroidissement. Image : Tony Webster, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Google_Datacenter_-_The_Dalles%2C_Oregon_%2817832143871%29.jpg), [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/deed.fr).*

## 7.2 Apprendre une fois

Le premier fournisseur demande des mois, le deuxième quelques semaines. Les noms changent, les idées restent. Un réseau virtuel s'appelle VPC chez AWS et Google, VNet chez Azure. Un stockage d'objets s'appelle S3, Blob Storage ou Cloud Storage.

Attention tout de même aux faux amis. Un réseau virtuel est *régional* chez AWS et Azure, *mondial* chez Google. Un « rôle » n'a pas le même sens chez AWS et chez Azure. Ces écarts provoquent des erreurs réelles lorsqu'une équipe change de fournisseur en croyant tout savoir.

## 7.3 Les fournisseurs européens

Les fournisseurs européens ne sont pas de petites copies des géants. Ils ont souvent un catalogue plus resserré, centré sur les machines, le stockage, Kubernetes et les bases courantes. Pour une majorité d'applications, c'est assez. Leurs prix de sortie de données sont fréquemment plus faibles, parfois nuls dans certaines limites, et leur support parle la langue du client.

En contrepartie, certains services avancés manquent, le nombre de régions est plus réduit et les outils tiers les prennent en charge plus tardivement. Le bon réflexe consiste à partir de la liste des briques *réellement* nécessaires, et non du catalogue le plus long.

## 7.4 Les revendeurs et les places de marché

On achète rarement en direct dans une grande organisation. Un revendeur porte le contrat, consolide la facture et apporte parfois du conseil. Une question s'impose avec lui : possède-t-il des droits d'administration sur votre environnement ? Pendant des années, des partenaires ont reçu de tels droits par défaut. Un intrus chez le partenaire arrivait alors chez tous ses clients. On demande donc la liste des relations déléguées et on la réduit.

Les fournisseurs tiennent aussi des **places de marché**, où l'on trouve des logiciels préinstallés. C'est commode. Ce n'est pas un gage de qualité : une image publiée par un inconnu se vérifie comme n'importe quel téléchargement.

## 7.5 Se former sans se perdre

Les certifications d'entrée des trois grands fournisseurs demandent quelques semaines et donnent un vocabulaire solide. Elles sont aussi, en partie, un outil commercial : elles vous apprennent à résoudre chaque problème avec un service de la maison. On les prend pour ce qu'elles sont, une carte dessinée par le propriétaire du terrain.

Pour un non-spécialiste, une autre voie est efficace. Choisissez une application réelle, dessinez-la, retrouvez le nom de chaque brique et lisez la page d'introduction de sa documentation. Dix applications plus tard, vous connaîtrez l'essentiel de ce qui sert vraiment.

[^c7-part]: TechInsights (Synergy Research), *Cloud Infrastructure Services Market, Q3 2026*. https://techinsights.com/blog/global-cloud-market-q3-2026-growth
