---
title: 'Chapitre 15 — Le cloud : louer l''ordinateur de quelqu''un d''autre'
source: IT/09 Technologies & prospective/Géopolitique du numérique et souveraineté.md
note: Géopolitique du numérique et souveraineté
up:
- - Géopolitique du numérique et souveraineté
  - ../index.md
- - Partie IV — Le CLOUD, le logiciel, l'IA et la monnaie
  - index.md
---

## 15.1 De quoi parle-t-on ?

Le **cloud** consiste à louer, par le réseau, des ordinateurs installés chez un fournisseur, au lieu d'acheter les siens. On distingue trois niveaux selon ce qu'on loue.

| Niveau | On loue | On garde à sa charge | Exemple |
|---|---|---|---|
| **IaaS** (infrastructure) | Des machines virtuelles, du stockage, du réseau | Le système, les applications, les données | Une machine virtuelle chez OVHcloud ou AWS |
| **PaaS** (plateforme) | Un environnement prêt à recevoir un programme, une base de données gérée | L'application et les données | Une base de données administrée par le fournisseur |
| **SaaS** (logiciel) | Une application complète | Les données et les comptes | Microsoft 365, Salesforce |

Retenons une règle simple : **plus on monte dans ce tableau, plus le service est confortable, et plus il est difficile d'en partir.** Une machine virtuelle se déplace. Dix ans d'habitudes, de fichiers partagés et d'automatisations dans une suite bureautique, beaucoup moins. Le cours [Cloud — briques, flux et rattachement](../../../infrastructure/cloud-briques-flux-et-rattachement/index.md) détaille ces briques.

## 15.2 Un marché à trois

Trois entreprises américaines dominent le monde : Amazon (26 %), Microsoft (19 %) et Google (16 %) au troisième trimestre 2026, sur un marché qui a progressé de 55 % en un an, tiré par l'IA[^c15-srg-q3]. En Europe, elles tiennent **plus de 70 %** du marché. La part des fournisseurs européens est passée de 29 % en 2017 à 15 % en 2022, et elle n'a pas bougé depuis[^c15-cada].

Ce chiffre se lit de deux façons. Les Européens n'ont pas disparu : leur chiffre d'affaires a fortement grandi pendant cette période. Ils ont grandi moins vite que les autres. Les trois géants dépensent en équipements, chaque trimestre, plus que la valeur totale de la plupart de leurs concurrents. On ne rattrape pas un tel écart en copiant.

## 15.3 Pourquoi on reste

Le prix n'explique pas tout. Quatre mécanismes retiennent un client.

- **Les services propriétaires.** Un fournisseur propose une base de données très pratique, qui n'existe que chez lui. L'application qui s'appuie dessus devra être réécrite pour partir.
- **Les frais de sortie.** Faire entrer des données était gratuit, les faire sortir était payant. Le règlement européen sur les données y met fin : **les frais de changement de fournisseur, sortie des données comprise, sont interdits à partir du 12 janvier 2027**[^c15-dcd-dataact]. Trois coûts demeurent : les pénalités de résiliation anticipée prévues au contrat, le travail de migration lui-même et, si l'on garde deux fournisseurs en parallèle, des frais de transfert que le premier peut encore facturer à prix coûtant.
- **Les crédits et les remises.** Un engagement de trois ans donne un bon prix et supprime la menace de partir.
- **Les compétences.** Une équipe formée à un cloud pendant cinq ans hésite à tout réapprendre.

Aucun de ces mécanismes n'est illégal ni malhonnête. Ensemble, ils font qu'une décision révocable en théorie devient très coûteuse à révoquer.

## 15.4 Ce que recouvre l'expression « cloud souverain »

On trouve sous cette étiquette quatre montages très différents.

| Montage | Comment il fonctionne | Ce qu'il protège | Ce qu'il laisse ouvert |
|---|---|---|---|
| **Région locale** d'un géant | Centres de données en Europe, société mère américaine | La résidence des données, la rapidité | Le droit américain, la coupure, le prix |
| **Cloud « souverain » d'un géant** | Filiale européenne séparée, personnel européen, engagements renforcés | Une partie des accès et de la continuité | Le contrôle du capital et du logiciel |
| **Technologie étrangère opérée localement** | Une société française fait tourner la technologie d'un géant dans ses propres centres | Le droit applicable, les accès | Les mises à jour : sans elles, combien de temps le service tient-il ? |
| **Fournisseur européen** | Capital, exploitation et une large part du logiciel sous contrôle européen | Le droit, les accès, la décision | Le matériel, souvent américain ; l'étendue du catalogue |

En France, la troisième ligne est représentée par **S3NS**, société de Thales exploitant la technologie de Google, qualifiée **SecNumCloud** le 17 décembre 2025[^c15-thales-s3ns], et par **Bleu**, d'Orange et Capgemini, avec la technologie de Microsoft, dont la qualification était annoncée pour fin 2026[^c15-next-bleu]. La quatrième compte notamment OVHcloud, Scaleway, Outscale, Cloud Temple et Free Pro. Le chapitre 30 explique ce que garantit cette qualification.

> **À retenir.** Trois entreprises américaines tiennent plus de 70 % du cloud européen. On y reste à cause des services propriétaires, des remises et des compétences. « Souverain » désigne quatre montages qui ne protègent pas des mêmes choses : demandez toujours contre quoi.

[^c15-srg-q3]: [Data Center Dynamics, d'après Synergy Research Group, marché du cloud au troisième trimestre 2026, 30 octobre 2026](https://www.datacenterdynamics.com/en/news/synergy-enterprise-cloud-infrastructure-spending-jumped-55-yoy-in-q3/).
[^c15-cada]: [Commission européenne, proposition de Cloud and AI Development Act, document du Conseil ST 10104/2026](https://data.consilium.europa.eu/doc/document/ST-10104-2026-INIT/en/pdf).
[^c15-dcd-dataact]: [Data Center Dynamics, sur la fin des frais de changement de cloud en janvier 2027](https://datacenterdynamics.com/en/news/cloud-switching-fees-to-be-prohibited-in-the-eu-from-january-2027).
[^c15-thales-s3ns]: [Thales, « S3NS obtient la qualification SecNumCloud », décembre 2025](https://www.thalesgroup.com/fr/actualites-du-groupe/insights/groupe/s3ns-obtient-la-qualification-secnumcloud-un-tournant-pour-le).
[^c15-next-bleu]: [Next, sur le calendrier de qualification de Bleu, 2026](https://next.ink/260765/secnumcloud-bleu-vise-desormais-une-qualification-pour-la-fin-dannee/).

---
