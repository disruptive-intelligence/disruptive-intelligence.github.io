---
title: Chapitre 19 — L'économie de la confiance dans l'illégal
source: Cyber/01 CTI & renseignement/Menace cyber/Cartographie des écosystèmes cybercriminels.md
note: Cartographie des écosystèmes cybercriminels
up:
- - Cartographie des écosystèmes cybercriminels
  - ../index.md
- - Partie IV — Comprendre l'économie cybercriminelle
  - index.md
---

## 19.1 Le problème fondamental

Comment des criminels qui ne se connaissent pas physiquement, ne se font pas confiance a priori, opèrent sous des pseudonymes, et ne peuvent pas recourir à la justice en cas de litige, coopèrent-ils malgré tout de manière efficace ? C'est le paradoxe fondamental de l'économie criminelle en ligne. La réponse est un système de gouvernance informel sophistiqué qui remplit les fonctions que le droit commercial remplit dans l'économie légale.

## 19.2 Réputation et vouching

Le capital réputationnel est le bien le plus précieux d'un acteur sur un forum underground. Un profil avec un historique de 50+ transactions réussies, un rating de 4.8/5, et une ancienneté de 3 ans sur le forum est l'équivalent d'un bilan financier AAA dans l'économie légale. Ce capital ne se construit que par le temps et la fiabilité — il ne s'achète pas (sauf en achetant un compte, pratique risquée car elle peut être détectée).

Le vouching — un membre respecté qui se porte garant d'un nouveau venu — est l'équivalent d'une recommandation professionnelle. Un vouch engage la réputation du garant : si le protégé arnaque quelqu'un, le garant perd également en crédibilité.

Ce système de réputation a une conséquence analytique importante : la destruction de la réputation est une forme de disruption extrêmement efficace. Quand les échanges internes de Conti ont été publiés, puis ceux de Black Basta en février 2025 (environ 200 000 messages),[^blackbasta] chacun a pu lire ce que les chefs disaient de leurs partenaires, qui était payé et qui protégeait qui. Aucune des deux marques n'y a survécu.

## 19.3 Escrow et arbitrage

L'escrow (séquestre) est le mécanisme qui permet les transactions entre inconnus. Fonctionnement : l'acheteur dépose les fonds auprès d'un tiers de confiance (le forum ou un service dédié), le vendeur livre le produit, l'acheteur confirme la réception, et le tiers libère les fonds. Si l'acheteur conteste, un arbitre examine le litige et tranche.

![Schéma de l’escrow de Silk Road : l’argent de l’acheteur est bloqué jusqu’à la validation](../../../../assets/cartographie-des-ecosystemes-cybercriminels-silk-road-paiement.webp)

*L’escrow de Silk Road, dessiné par l’accusation au procès : les bitcoins restent bloqués jusqu’à la validation, puis le site prend sa commission. Image : gouvernement américain, pièce 113 A du procès Ulbricht, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Silk_road_payment.jpg), domaine public.*

Les admins et modérateurs des forums jouent le rôle d'arbitres. Leur pouvoir de sanction (bannissement, gel des fonds en escrow, exposition publique) est le principal mécanisme de discipline dans l'écosystème.

## 19.4 Exit scams et sanctions internes

Quand un acteur accumule suffisamment de fonds en escrow ou de confiance, il peut être tenté de disparaître avec les fonds — c'est l'exit scam. Les exit scams les plus spectaculaires sont ceux des admins de forums ou de marchés eux-mêmes (qui détiennent les fonds de tous les escrow en cours). Plusieurs darknet markets ont fermé ainsi, emportant des millions de dollars. Dans le rançongiciel, le cas d'école est ALPHV : en mars 2024, l'opérateur encaisse les 22 millions de dollars de Change Healthcare, affiche une fausse page de saisie et disparaît sans payer son affilié. Celui-ci, qui détenait encore les données, a relancé l'extorsion ailleurs. Une rançon payée ne lie que celui qui la reçoit.

Les sanctions internes — bannissement, exposition publique du pseudo ou parfois du vrai nom, blacklisting sur les autres forums — sont les mécanismes de punition. Mais elles ont une portée limitée : un acteur banni d'un forum peut recréer un compte, changer de pseudo, et recommencer.

**La violence remplace parfois l'arbitrage.** Les conflits entre groupes passent par le piratage (ShinyHunters défigurant le site de Clop), la divulgation d'identité, et dans la mouvance The Com, l'intimidation physique.

## 19.5 Service client criminel

La professionnalisation de la cybercriminalité se manifeste aussi dans la qualité du « service client ». Certains opérateurs RaaS offrent :

- un support technique aux affiliés (FAQ, tutoriels, assistance en direct) ;
- des interfaces de négociation conviviales pour les victimes (portail web professionnel avec chat en direct, FAQ sur « comment acheter du Bitcoin », et même des « garanties » : si le déchiffreur ne fonctionne pas, l'opérateur le corrige).

Cette professionnalisation n'est pas gratuite — elle reflète un calcul économique : un opérateur dont les affiliés sont satisfaits attire plus d'affiliés. Un opérateur dont les victimes croient que payer la rançon résoudra leur problème obtient plus de paiements.

**La garantie la plus vendue est la moins tenue.** « Payez, et nous supprimerons les données » est invérifiable. LockBit les conservait. En 2026, la fuite des échanges du Silent Ransom Group a révélé le nom de victimes qui avaient payé précisément pour rester discrètes.[^coveware-t3-2] C'est l'un des effets les plus utiles d'une cartographie : opposer des faits à la promesse.

## 19.6 Fil rouge — NEXUS : le marché structuré

> **🔍 NEXUS — Épisode 18**
>
> Le forum XSS, sur lequel opère kr0n0s_ops, utilise un système d'escrow intégré pour les transactions IAB. Le profil de ghost_access montre 47 transactions avec un rating de 4.8/5 et 3 « positive reviews » de clients identifiés comme affiliés RaaS actifs. Il offre une « garantie 48h » : si l'accès vendu ne fonctionne plus dans les 48 heures suivant la vente (parce que la victime a changé ses credentials entre-temps), il fournit un remplacement ou un remboursement.
>
> Le service de négociation nego_phantom a un « portail victime » professionnel avec chat en direct, FAQ multilingue (anglais, français, allemand, espagnol), et un délai de réponse garanti de 4 heures. Le design est soigné — plus professionnel que de nombreux sites de support client légitimes.

[^blackbasta]: Trellix, [analyse de la fuite des échanges de Black Basta](https://www.trellix.com/blogs/research/analysis-of-black-basta-ransomware-chat-leaks/), 2025.
[^coveware-t3-2]: Coveware by Veeam, [tendances des paiements au troisième trimestre 2026](https://www.veeam.com/blog/cyber-extortion-payment-trends-q3-2026.html), 28 octobre 2026.

---
