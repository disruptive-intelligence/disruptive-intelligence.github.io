---
title: Chapitre 17 — Division du travail et sous-traitance criminelle
source: Cyber/01 CTI & renseignement/Menace cyber/Cartographie des écosystèmes cybercriminels.md
note: Cartographie des écosystèmes cybercriminels
up:
- - Cartographie des écosystèmes cybercriminels
  - ../index.md
- - Partie IV — Comprendre l'économie cybercriminelle
  - index.md
---

## 17.1 Les rôles spécialisés

L'écosystème cybercriminel mature comprend au moins une douzaine de rôles spécialisés, chacun avec ses compétences, ses risques, et sa rémunération.

Le tableau suivant les présente avec leur rémunération et leur exposition. Les montants sont des ordres de grandeur, tirés de fuites et d'enquêtes :

| Rôle | Ce qu'il fait | Rémunération | Exposition |
|---|---|---|---|
| **Développeur** | Code ransomware, voleur, loader, builder, panel | Salaire (1 000 à 2 000 dollars par mois chez Conti, davantage pour les meilleurs) ou part des gains | Modérée |
| **Opérateur** | Gère la marque, la plateforme et l'infrastructure | 10 à 20 % de chaque rançon | Élevée : cible prioritaire des enquêtes |
| **Affilié** | Mène l'intrusion et le déploiement | 80 à 90 % de la rançon | Élevée : il laisse les traces |
| **IAB** | Obtient et revend l'accès | Quelques centaines à quelques dizaines de milliers de dollars l'accès | Modérée |
| **Fournisseur de crypter, de signature de code, d'EDR killer** | Rend l'outil indétectable ou aveugle la défense | À l'unité ou par abonnement | Modérée |
| **Hébergeur bulletproof** | Fournit serveurs, IP et proxys | Abonnements plus chers que le marché | Croissante : sanctions, arrestations |
| **Appelant** (*caller*) | Téléphone au support ou aux salariés pour obtenir un accès | À l'appel réussi ou à la part | Élevée : sa voix est enregistrée |
| **Blanchisseur** | Convertit la crypto en monnaie utilisable | Une commission, variable selon l'urgence et la provenance | Élevée sur le plan judiciaire |
| **Mule** | Prête un compte bancaire ou un compte d'exchange | Faible, fixe ou au pourcentage | Très élevée : elle est sous son vrai nom |
| **Négociateur** | Échange avec les victimes | Forfait ou part | Modérée |
| **Modérateur, arbitre** | Fait vivre la place de marché, tranche les litiges | Commission de séquestre | Élevée en cas de saisie |

Deux enseignements s'en dégagent. La rémunération suit le contrôle, et non le risque : la mule, qui apparaît sous son vrai nom, est la moins payée de tous. Et le rôle de l'appelant, absent des descriptions d'il y a cinq ans, montre que la chaîne se réorganise autour de l'identité et non plus de la faille technique.

**Le prestataire légitime qui bascule.** La sous-traitance criminelle recrute aussi dans nos métiers. En 2026, deux professionnels américains de la réponse à incident et de la négociation ont été condamnés à quatre ans de prison pour avoir eux-mêmes attaqué des entreprises avec le rançongiciel BlackCat ;[^pros-blackcat] un négociateur a pris près de six ans pour avoir renseigné l'attaquant sur ses propres clients.[^nego-blackcat] Pour l'entreprise : cloisonner ce que sait chaque prestataire (plafond d'assurance, montant acceptable) et ne jamais le lui écrire en clair.

## 17.2 L'acteur menaçant comme assemblage de services

Dans la plupart des attaques, «  l'attaquant » n'est pas une personne ou un groupe unique mais un assemblage temporaire de services spécialisés. L'attaque contre Énergis dans le fil rouge implique au moins cinq prestataires distincts : l'opérateur PhantomCrypt (qui fournit le ransomware et l'infrastructure), l'affilié kr0n0s_ops (qui mène l'opération), l'IAB ghost_access (qui a vendu l'accès initial), l'hébergeur bulletproof moldave (qui héberge le C2 et le blog), et le service de mixing (qui blanchira les fonds).

Ces cinq prestataires n'ont pas besoin de se connaître personnellement. Ils n'ont pas besoin d'être dans le même pays. Ils n'ont pas besoin de partager une motivation commune au-delà du profit. Leur coopération est purement transactionnelle : chacun fournit son service, reçoit sa rémunération, et passe à l'opération suivante.

## 17.3 Répartition de la valeur et du risque

Qui capte quelle part du profit, et qui supporte quel risque ? La répartition est inégale et révélatrice.

L'**affilié** prend le plus de risque opérationnel (il interagit directement avec le réseau de la victime, déploie le malware, laisse des traces forensiques) mais capte la plus grande part du revenu (80 à 90 %).

L'**opérateur** RaaS prend le moins de risque opérationnel, puisqu'il ne touche jamais au réseau de la victime. Son risque stratégique est en revanche considérable : si la plateforme est compromise, tout l'édifice s'effondre. Il capte 10 à 20 % de toutes les rançons payées par tous les affiliés.

L'**IAB** prend un risque modéré (il compromet les réseaux mais n'est pas directement lié à l'extorsion) pour un revenu plus faible mais régulier. Le **blanchisseur** prend un risque judiciaire élevé, le blanchiment d'argent étant sévèrement puni dans la plupart des juridictions, en échange d'une commission. La **mule**, enfin, prend le plus de risque pour le moins d'argent : c'est elle dont le nom figure sur le compte.

## 17.4 Fil rouge — NEXUS : le graphe des rôles

> **🔍 NEXUS — Épisode 16**
>
> Le graphe Maltego est enrichi avec les rôles identifiés. Chaque nœud reçoit un attribut « rôle » : kr0n0s_ops = affilié, ghost_access = IAB, PhantomCrypt = opérateur RaaS, nego_phantom = négociateur externalisé, l'hébergeur moldave = facilitateur technique, le service de mixing = facilitateur financier, l'exchange Dubaï = point de cash-out. La chaîne de sous-traitance est visible.

[^pros-blackcat]: The Hacker News, [deux professionnels condamnés à quatre ans](https://thehackernews.com/2026/05/two-cybersecurity-professionals-get-4.html), mai 2026.
[^nego-blackcat]: Help Net Security, [un négociateur condamné](https://www.helpnetsecurity.com/2026/07/13/ransomware-negotiator-blackcat-sentence/), 13 juillet 2026.

---
