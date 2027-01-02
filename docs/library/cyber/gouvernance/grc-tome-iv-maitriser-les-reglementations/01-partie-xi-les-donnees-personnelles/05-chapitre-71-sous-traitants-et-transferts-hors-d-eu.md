---
title: Chapitre 71 — Sous-traitants et transferts hors d'Europe
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome IV, Maîtriser les réglementations.md
note: GRC — Tome IV, Maîtriser les réglementations
up:
- - GRC — Tome IV, Maîtriser les réglementations
  - ../index.md
- - Partie XI — Les données personnelles
  - index.md
---

Néoforma utilise un service d'envoi de SMS. Ce service loue ses serveurs à un hébergeur allemand, filiale d'un groupe américain, et confie son support de nuit à une équipe au Maroc. Un SMS de rappel traverse ainsi quatre sociétés et trois systèmes juridiques. Le patient, lui, pense que l'hôpital lui a écrit.

## 71.1 Le contrat de sous-traitance, clause par clause

L'article 28 impose un contrat écrit. On relit surtout six points.

**Les instructions.** Le prestataire n'agit que sur vos instructions. S'il se réserve le droit d'utiliser les données « pour améliorer ses services », il devient responsable d'un usage que vous n'avez pas choisi. On demande lequel, ou l'on raye. **La sécurité.** Une annexe précise, pas « les meilleurs standards du marché ». **Les sous-traitants ultérieurs.** La liste, le préavis avant tout changement, et votre droit de vous y opposer. **L'aide.** Pour répondre aux personnes, réaliser l'analyse d'impact, traiter une violation. **Le délai d'alerte.** La loi dit « dans les meilleurs délais » ; on écrit un nombre d'heures, 24 ou 48, pour garder le temps de respecter vos propres 72 heures. **La fin.** Retour, suppression, attestation, y compris pour les sauvegardes.

Le modèle de clauses publié par la Commission européenne pour cette relation fait gagner du temps. Il ne dispense pas de remplir les annexes. C'est là que se trouve la protection réelle.

## 71.2 Qu'est-ce qu'un transfert ?

Il y a transfert quand des données soumises au RGPD sont envoyées, ou rendues **accessibles**, à un organisme établi hors de l'Espace économique européen. Le second cas est le plus oublié. Un technicien qui consulte depuis un pays tiers des données stockées à Paris réalise un transfert.

La question « où sont les serveurs ? » ne suffit donc pas. On demande : d'où peut-on y accéder, qui assiste la nuit, et de quel droit relève la société mère ?

## 71.3 Trois voies pour transférer

```mermaid
flowchart TB
    T["Données accessibles<br/>hors de l'EEE"] --> A{"Le pays bénéficie-t-il<br/>d'une décision d'adéquation ?"}
    A -- "Oui" --> OK["Transfert possible<br/>vérifier le périmètre"]
    A -- "Non" --> G{"Garantie appropriée ?"}
    G -- "Clauses types ou<br/>règles internes" --> E["Évaluer la loi du pays<br/>et compléter par des mesures"]
    G -- "Non" --> D["Dérogations de l'article 49<br/>occasionnelles et limitées"]
    E --> Q{"Protection réelle ?"}
    Q -- "Oui" --> OK2["Transfert documenté"]
    Q -- "Non" --> N["On ne transfère pas"]
```


**L'adéquation.** La Commission a reconnu que le pays protège suffisamment les données. C'est le cas du Royaume-Uni, de la Suisse ou du Japon. Pour les **États-Unis**, la décision de 2023 ne vaut que pour les entreprises inscrites au *Data Privacy Framework*. On vérifie l'inscription sur la liste officielle, ainsi que la catégorie couverte. Le Tribunal de l'Union a validé ce cadre le 3 septembre 2025. Un pourvoi est pendant devant la Cour de justice[^c71-dpf].

Deux accords précédents ont été annulés, en 2015 et en 2020. Une organisation prudente prépare donc une solution de repli : clauses types déjà signées, ou chiffrement dont elle garde la clé.

**Les clauses contractuelles types** sont un modèle de la Commission, avec plusieurs modules selon les rôles. On ne les modifie pas. On choisit le bon module et l'on remplit les annexes. Il faut y joindre une **évaluation du transfert** : la loi du pays permet-elle aux autorités d'accéder aux données au-delà de ce qui est admis en Europe ? Si oui, quelles mesures l'empêchent ?

**Les dérogations** couvrent des situations ponctuelles, comme la réservation d'un hôtel à l'étranger pour un client qui le demande. Elles ne servent pas à faire tourner un service quotidien.

## 71.4 Le chiffrement résout-il la question ?

Cela dépend de qui détient la clé. Si le prestataire peut déchiffrer pour faire fonctionner le service, une autorité étrangère peut lui demander les données en clair. Si vous gardez seul la clé, la protection est réelle, et beaucoup de fonctions du service cessent de marcher : recherche, tri, analyse. On choisit alors donnée par donnée. Les sauvegardes se chiffrent très bien ainsi. Une messagerie, beaucoup moins.

## 71.5 Le tableau que l'on présente à la direction

Marine recense 23 prestataires qui touchent des données personnelles. Elle ne produit pas 23 dossiers. Elle donne quatre colonnes : prestataire, pays d'accès, garantie, ce que l'on ferait si la garantie tombait. Pour dix-neuf, la dernière colonne est simple. Pour quatre, elle est vide. C'est de ces quatre-là que l'on parle.

[^c71-dpf]: WilmerHale, [European Court of Justice to Review Challenge to EU-U.S. Data Privacy Framework](https://www.wilmerhale.com/en/insights/blogs/wilmerhale-privacy-and-cybersecurity-law-blog/20251201-european-court-of-justice-to-review-challenge-to-eu-us-data-privacy-framework), décembre 2025 ; aucun arrêt de la Cour relevé au 2 janvier 2027.
