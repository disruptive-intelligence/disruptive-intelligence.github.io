---
title: Chapitre 42 — Colonial Pipeline 2021 — récupération FBI
source: Cyber/02 OSINT/Finance & cryptoactifs/OSINT & cryptoactifs.md
note: OSINT & cryptoactifs
up:
- - OSINT & cryptoactifs
  - ../index.md
- - Partie VIII — Cas historiques emblématiques
  - index.md
---

Le cas **Colonial Pipeline** est emblématique pour deux raisons : impact géopolitique majeur (perturbation infrastructure US critique), et **récupération significative** des fonds par le FBI dans des délais courts.

## 42.1 Les faits

**Colonial Pipeline** : opérateur de pipelines de carburant US, fournit ~45% du fuel de la côte Est des États-Unis.

**Mai 2021** :

- 7 mai 2021 : Colonial Pipeline découvre compromission par ransomware.
- Vecteur : compte VPN avec mot de passe fuité (sans MFA).
- Auteur : groupe **DarkSide** (RaaS d’origine russophone).
- Décision : Colonial paie **75 BTC** (~4,4 M USD au cours du moment).
- Paiement effectué le 8 mai 2021.
- Décryption key reçue, mais **lente** — Colonial restaure depuis backups en parallèle.

**Impact** :

- Pipeline arrêté plusieurs jours.
- Pénuries de carburant côte Est.
- Réaction politique : Joe Biden émet executive order sur cybersécurité (12 mai 2021).
- Pression sur DarkSide qui annonce sa dissolution officielle (probable rebranding).

## 42.2 La récupération — juin 2021

**Annonce DOJ — 7 juin 2021** :

- **63,7 BTC saisis** (sur 75 payés).
- Valeur au moment de la saisie : ~2,3 M USD (Bitcoin avait baissé entre mai et juin).
- FBI a obtenu accès à la clé privée du wallet contenant ces fonds.

**Méthode** (selon DOJ press release et analyse publique) :

**Étape 1 — Tracking immédiat post-paiement**. FBI suit les BTC payés via Chainalysis dès la transaction.

**Étape 2 — Identification d’un wallet de réception**. Les fonds atterrissent finalement (via plusieurs hops) sur une adresse spécifique contrôlée par un membre de DarkSide.

**Étape 3 — Obtention de la clé privée**. C’est l’élément le plus opaque publiquement. DOJ indique avoir **obtenu la clé privée**. Modalités jamais entièrement explicitées :

- Hypothèse 1 : cloud storage compromis (similaire à Bitfinex).
- Hypothèse 2 : opération sur infrastructure DarkSide (qui était pressurée par autorités à ce moment).
- Hypothèse 3 : informations d’un insider DarkSide (members défectant).
- Hypothèse 4 : exploitation de vulnérabilités dans wallet ou infrastructure.

**Étape 4 — Saisie**. FBI signe transaction avec la clé obtenue, transférant 63,7 BTC vers wallet US gouvernement.

**Étape 5 — Annonce**. DOJ rend public ~30 jours après le paiement initial.

## 42.3 Pourquoi 63,7 sur 75 ?

Différence de 11,3 BTC (~15%). Explications probables :

- Partage de la rançon : 63,7 BTC représentent presque exactement 85 % de 75 BTC. C’est la part habituelle de l’**affilié**, celui qui a mené l’attaque. Les 11,3 BTC restants (15 %) correspondent à celle des **développeurs** de DarkSide, partie vers une autre adresse.
- Les autorités ont donc vraisemblablement saisi la part de l’affilié, et non celle du groupe. Ce partage visible sur la blockchain est un bon exemple de ce qu’un simple pourcentage peut révéler.

## 42.4 Méthodes mobilisées

**Tracking on-chain rapide** :

- Réaction en jours (vs Bitfinex en années).
- Outils : Chainalysis utilisé activement.

**Coopération sectorielle** :

- Colonial coopère pleinement avec FBI dès le départ.
- Information sur transaction de paiement immédiate.

**Coordination LEA** :

- FBI Cyber Division.
- Intelligence agencies multiples.

**Pression sur DarkSide** :

- L’attention politique post-Colonial déstabilise le groupe.
- Possible facilitation du tracking par opportunités opérationnelles.

## 42.5 Leçons

**Pour les victimes** :

- **Coopérer immédiatement** avec FBI / autorités améliore probabilité de récupération partielle.
- Pas garanti, mais sans coopération = aucune chance.

**Pour les enquêteurs** :

- **Réaction rapide** = avantage. Les premiers jours / semaines sont critiques.
- **Pression médiatique / politique** peut faciliter coopération internationale.

**Pour les criminels (perspective des autorités)** :

- **Cibler infrastructure critique** = attention politique disproportionnée. DarkSide a été un moment, jamais retrouvé sa stature.

## 42.6 Suite — DarkSide → BlackMatter → ALPHV

**DarkSide** se dissout officiellement après Colonial Pipeline. Mais **rebranding probable** :

- **BlackMatter** apparaît juillet 2021. Patterns techniques similaires à DarkSide. Le groupe annonce lui-même son arrêt en novembre 2021, sous la pression des autorités.
- **ALPHV / BlackCat** apparaît novembre 2021. Son infrastructure est perturbée par le FBI en décembre 2023. Le groupe disparaît en mars 2024 après l’attaque de Change Healthcare, en gardant la part de son affilié.

Cycle classique du RaaS : démantèlement → rebranding → re-démantèlement. L’écosystème est résilient mais pressurized.

## Une rapidité préparée avant la crise

Colonial Pipeline a prévenu rapidement les autorités et conservé les informations du paiement. Le FBI connaissait déjà le groupe et savait lire ses adresses. Quelques semaines plus tard, il disposait de la clé d’une adresse. L’opération paraît spectaculaire, mais elle repose sur des gestes préparés : un contact, une procédure et une équipe disponible.

La récupération n’efface pas le coût de l’arrêt. Des automobilistes ont manqué de carburant, l’entreprise a travaillé dans l’urgence et l’argent récupéré avait perdu de la valeur. Présenter seulement les 63,7 bitcoins comme une victoire donnerait une image incomplète. Un tableau honnête additionne la rançon, l’interruption, la remise en service, les frais et les sommes retrouvées.

Une prudence demeure sur la clé. Le ministère de la Justice n’a pas expliqué publiquement comment il l’avait obtenue. Les hypothèses techniques peuvent être discutées, mais aucune ne doit devenir un fait parce qu’elle est souvent répétée. L’expression « moyen non rendu public » suffit.

-----
