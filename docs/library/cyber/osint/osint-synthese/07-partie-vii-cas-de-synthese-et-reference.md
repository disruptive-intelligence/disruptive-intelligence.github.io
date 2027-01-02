---
title: Partie VII — Cas de synthèse et référence
source: Cyber/02 OSINT/Méthode & enquête/OSINT — synthèse.md
note: OSINT — synthèse
up:
- - OSINT — synthèse
  - index.md
---

---


## Chapitre 26 — Cas complet : synthèse Opération MIRAGE

Synthèse du fil rouge, du mandat du cabinet Legrand & Associés au rapport remis à ce seul cabinet.

**Ce qui est établi ou presque.**

- Delaunay contrôle Delta Consulting (Malte) et, par elle, Verde Holdings (Chypre) : **très probable**.
- Un flux de Delta vers Verde est documenté par une fuite (B2).
- Une SCI familiale possède un mas à Goult, estimé 1,8 M€. Patrimoine visible de 3 à 4 M€, pour une épargne estimée entre 400 et 700 k€.
- La campagne contre Berthier est coordonnée : **très probable**. Photos et vidéo sont fabriquées : **presque certain**.

**Ce qui ne l'est pas.**

- L'origine des fonds de Delta : TechnoVert est une hypothèse à peine plus probable que non.
- L'explication du patrimoine : emprunt, héritage et revenus du conjoint restent possibles.
- Le blanchiment en crypto : aucun élément.
- Le commanditaire de la campagne : non déterminable en source ouverte.

**Confiance dans l'analyse : modérée.** Les registres sont solides, mais les comptes, les factures et les données des plateformes manquent.

**Livrables.** Rapport de 47 pages, constatations cotées, ACH, graphe, chronologie, annexes hachées, TLP:AMBER+STRICT. S'y ajoute la liste des demandes à faire par la justice : factures de Delta, titulaire du compte Binance, connexions des comptes X et Telegram. Le client décide d'une plainte. L'analyste ne contacte ni Berthier, ni la presse, ni les autorités.

---


## Chapitre 27 — Cas complet : investigation GEOINT

Une vidéo virale prétend montrer un événement dans un pays.

1. **Indices** : enseignes en arabe, plaques au format jordanien, signalétique incohérente avec le pays annoncé, végétation méditerranéenne.
2. **Hypothèses** : trois villes possibles.
3. **Vérification** : Street View et Mapillary, carrefour identique sur plusieurs détails fixes.
4. **Date** : ombres avec SunCalc, vers 14 h 30 à la mi-mars **ou** fin septembre. La végétation et les archives météo retiennent mars.
5. **Authenticité** : aucune version antérieure trouvée, un lieu réel retrouvé dans ses détails.

**Conclusion.** Vidéo très probablement authentique, lieu différent de celui annoncé. La légende ment, pas l'image.

---


## Chapitre 28 — Cas complet : dé-anonymisation d'un compte pseudonyme

**Le cas.** Un pseudonyme, `labo_verites`, harcèle une chercheuse et publie son adresse. L'avocat de la victime mandate l'analyste.

1. **Préserver** avant de signaler : messages, identifiant numérique du compte, constat pour les plus graves.
2. **Relier les comptes** : même pseudonyme sur un forum, mêmes griefs, une phrase identique. Lien probable.
3. **S'arrêter là.** Ni reconnaissance faciale, ni liste de collègues « qui pourraient coller » : dans une liste que l'on a soi-même choisie, il y a toujours un meilleur candidat, même si l'auteur n'y est pas.
4. **Passer la main** : la justice demande IP et numéro à la plateforme, avant que ces données soient effacées.

**Le mandat à refuser.** Identifier l'auteur de révélations pour l'entreprise qu'il accuse. S'il est lanceur d'alerte, divulguer son identité peut valoir 2 ans de prison et 30 000 €.[^lanceur] Proposez plutôt de vérifier les allégations.

[^lanceur]: Le Club des juristes, [Lanceurs d'alerte : qui protège ceux qui nous alertent ?](https://www.leclubdesjuristes.com/droit/lanceurs-dalerte-qui-protege-ceux-qui-nous-alertent-17842/).

---


## Chapitre 29 — Cas complet : vérification d'une campagne de désinformation

Un réseau de comptes sur X et Telegram diffuse de fausses informations sur une entreprise cotée.

1. **Détection** : 12 comptes créés le même jour, avatars générés.
2. **Réseau** : partages mutuels, écarts de quelques minutes, répétés sur plusieurs jours.
3. **Infrastructure** : 3 domaines du même jour, avec un traceur commun.
4. **Attribution** : une adresse de l'ancien WHOIS mène à un prestataire de communication. Son client reste inconnu.
5. **Suites** : signalement aux plateformes, et à l'AMF, car une fausse information sur un titre coté peut être une manipulation de marché.

---


## Chapitre 30 — Exercice : un dossier en quatre remises

Cet exercice fictif se fait seul, en deux heures environ. Les pièces arrivent en quatre fois. **Après chaque remise, écrivez votre conclusion, sa probabilité et la confiance que vous accordez à l'analyse**, puis seulement ouvrez la suivante. Gardez vos versions : l'exercice porte autant sur vos révisions que sur la dernière réponse.

**Le mandat.** Ostral Participations veut savoir si sa responsable des achats, Irène Castel, détient un intérêt dans un fournisseur, Brévent SAS, qu'elle n'aurait pas déclaré. La vie privée est hors mandat.

**Première remise.**

| Pièce | Contenu |
|---|---|
| P1 | Statuts de Brévent SAS, 2019 : Paul Arnaud 60 %, Irène Castel 40 % |
| P2 | Journal local, 12 mai 2024 : « La responsable des achats possède 40 % de son fournisseur » |
| P3 | Blog, 14 mai 2024 : même information, mêmes phrases |

**Deuxième remise.**

| Pièce | Contenu |
|---|---|
| P4 | Profil professionnel : Irène Castel entre chez Ostral en septembre 2021 |
| P5 | Communiqué d'Ostral : premier contrat avec Brévent en janvier 2023 |
| P6 | Registre : Isabelle Castel, née en 1961, gère la société qui loue ses locaux à Brévent |

**Troisième remise.**

| Pièce | Contenu |
|---|---|
| P7 | Statuts mis à jour, déposés en juillet 2022 : Irène Castel a cédé ses 40 % à Paul Arnaud en juin 2022 |

**Quatrième remise.**

| Pièce | Contenu |
|---|---|
| P8 | Photo d'un salon, octobre 2023 : Irène Castel et Paul Arnaud côte à côte. Légende de l'organisateur, Lumen Conseil |
| P9 | Message public d'un proche sur la santé d'Irène Castel |
| P10 | Journal local, 3 juin 2024 : rectificatif, « les parts avaient été cédées en 2022 » |

**À rendre.** Une page : réponse au mandat, tableau des constatations cotées, ce qui reste ignoré, demandes à faire au client. Ajoutez la liste de ce que vous avez changé entre les quatre versions.

??? success "Corrigé"
    **Après la première remise.** Irène Castel était associée en 2019 : établi. Qu'elle le soit encore en 2024 repose sur un article. Le blog le recopie et ne compte pas comme une seconde source. Conclusion prudente : *une chance sur deux*, confiance faible. Il faut demander les statuts à jour.

    **Après la deuxième.** Les dates deviennent utiles : elle était chez Ostral avant le premier contrat. Isabelle Castel porte le même nom, et rien d'autre ne la relie au dossier. Un lien de parenté est une question à poser au client, pas une constatation.

    **Après la troisième.** La pièce est disculpante et change la réponse. La cession précède le premier contrat de sept mois environ. Un intérêt au capital pendant les contrats devient **peu probable**, confiance modérée. Il reste une période, de septembre 2021 à juin 2022, où elle était à la fois salariée d'Ostral et associée de Brévent. Aucun contrat n'existait alors. Savoir si elle devait le déclarer dépend du règlement interne.

    **Après la quatrième.** La photo montre deux personnes qui se connaissent, ce que l'on savait. P9 est hors mandat : on ne la cite pas et on ne la conserve pas. Le rectificatif confirme P7 sans rien y ajouter, puisqu'il s'appuie sans doute sur les mêmes statuts.

    **Réponse au mandat.** Aucune participation trouvée pendant les contrats. Les sources ouvertes ne montrent ni un prix de cession impayé, ni une promesse de rachat, ni une rémunération. Le client peut demander à Irène Castel sa déclaration d'intérêts et l'acte de cession.

    **Si vous aviez déjà envoyé une note après la première remise**, il faut la corriger par écrit, auprès des mêmes destinataires, en disant ce qui change et pourquoi.

Pour un second entraînement, plus long, reprenez le dossier MIRAGE depuis son mandat, sans relire le chapitre 26.

---
