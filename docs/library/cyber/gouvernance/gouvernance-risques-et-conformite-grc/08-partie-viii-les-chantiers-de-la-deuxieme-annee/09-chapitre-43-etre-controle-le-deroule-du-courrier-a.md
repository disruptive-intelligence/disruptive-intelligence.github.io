---
title: 'Chapitre 43 — Être contrôlé : le déroulé, du courrier à la décision'
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Gouvernance, risques et conformité (GRC).md
note: Gouvernance, risques et conformité (GRC)
up:
- - Gouvernance, risques et conformité (GRC)
  - ../index.md
- - Partie VIII — Les chantiers de la deuxième année
  - index.md
---

## 43.1 D'où vient un contrôle

On imagine souvent une visite surprise à l'aube. La réalité est plus variée. Un contrôle de la **CNIL** peut venir de son programme annuel, d'une plainte, d'une violation notifiée, d'un article de presse ou du suivi d'une mise en demeure. En 2025, la cybersécurité des collectivités figurait parmi les thèmes prioritaires. Dix d'entre elles ont été sanctionnées en novembre 2026, avec des amendes de 3 000 à 20 000 €, pour des mots de passe trop faibles, des comptes partagés entre prestataires ou des journaux jamais exploités[^c43-coll].

L'**ANSSI** contrôlera les entités essentielles et importantes selon la loi Résilience. Les décrets ne sont pas parus, et l'agence annonce une montée en charge progressive. Les pouvoirs sont en revanche déjà écrits dans la loi, ce qui permet de s'y préparer.

## 43.2 Les formes et les pouvoirs

| | CNIL | ANSSI (loi Résilience) |
|---|---|---|
| Formes | Sur place, en ligne, sur pièces, sur convocation | Inspection sur place ou à distance, audit régulier ou ciblé, scan de sécurité, demande d'informations |
| Qui est visé | Tout organisme qui traite des données personnelles | Entité essentielle : à tout moment. Entité importante : sur la base d'éléments indiquant un manquement |
| Accès | Locaux professionnels, documents, programmes, données | Locaux professionnels, documents, copies, systèmes d'information |
| Entretiens | Oui, avec procès-verbal | Oui, avec procès-verbal que la personne relit, commente et signe |
| Secret professionnel | Ne peut en principe être opposé, sauf exceptions comme les échanges avec un avocat | N'est pas opposable |
| En cas d'obstacle | Délit puni d'un an d'emprisonnement et de 15 000 € d'amende | Amende prononcée par la commission des sanctions |

Pour un contrôle sur place, la CNIL informe le procureur de la République 24 heures avant, et présente sa décision à l'organisme au début de la visite. Pour une audition, la convocation arrive au moins huit jours avant, et la personne peut venir avec un conseil. En ligne, les agents peuvent utiliser une identité d'emprunt pour voir un service comme le voit un utilisateur[^c43-cnil].

Le coût d'un contrôle de l'ANSSI est en principe supporté par l'agence. L'entité paie en revanche l'audit réalisé, à la demande de l'autorité, par un prestataire qualifié qu'elle choisit.

## 43.3 Préparer la visite avant qu'elle soit annoncée

Cinq documents doivent pouvoir être présentés en moins d'une heure : la PSSI signée, l'analyse de risques et son plan de traitement, le registre des traitements, le registre des incidents et des violations, la liste des sous-traitants avec leurs contrats. On y ajoute le tableau des écarts connus, avec une date et un responsable pour chacun.

On désigne aussi les rôles. L'accueil sait qui appeler et où installer les agents. Une personne les accompagne, et elle est la seule à coordonner les réponses. Un technicien montre les systèmes. Une dernière personne tient la liste de tout ce qui est demandé, montré et copié. Cette liste évite de se demander trois mois plus tard quel fichier a été transmis.

## 43.4 Pendant

La conduite à tenir est simple à énoncer et difficile à suivre sous tension.

- On vérifie la qualité des agents et l'objet du contrôle, calmement.
- On répond à la question posée, par des faits. « Je vérifie et je vous réponds avant ce soir » est une bonne réponse.
- On montre le système réel. Une démonstration sur un environnement de test sera découverte.
- On ne modifie rien. Corriger un réglage pendant que l'agent est dans la pièce voisine détruit la confiance, et peut constituer une entrave.
- On lit le procès-verbal en entier avant de le signer, et l'on y fait inscrire ses observations. Il servira de base à toute la suite.

Signaler soi-même un écart que l'on connaît, avec le plan qui le traite, produit presque toujours un meilleur effet que d'espérer qu'il passera inaperçu.

## 43.5 Après

La plupart des contrôles ne conduisent pas à une amende. La CNIL peut clore le dossier, adresser un rappel aux obligations, mettre en demeure de corriger dans un délai, ou engager une procédure de sanction. En 2025, elle a prononcé 259 décisions, dont 143 mises en demeure et 83 sanctions. Parmi ces sanctions, 67 relevaient de la **procédure simplifiée**, réservée aux dossiers sans difficulté particulière et plafonnée à 20 000 €[^c43-bilan].

Pour l'ANSSI, la loi prévoit un avertissement ou une injonction, avec un délai de mise en conformité compris en principe entre un et douze mois. L'affaire peut être close si l'entité corrige. Sinon, elle est transmise à la commission des sanctions, indépendante de l'agence. Celle-ci tient compte de la gravité, de la bonne foi et des ressources de l'entité.

Le courrier reçu se traite comme un projet : un responsable, un plan daté, une preuve par point, une réponse avant l'échéance. Si un délai est impossible à tenir, on le dit tôt, avec les raisons et une date réaliste.

En novembre 2026, la CNIL a sanctionné une société de 5 M€ parce qu'elle conservait en clair les mots de passe de ses clients et que plusieurs salariés partageaient les mêmes identifiants[^c43-mdp]. Ces deux points figurent dans toutes les listes de bonnes pratiques depuis vingt ans. La première préparation à un contrôle consiste donc à relire les bases, et à vérifier qu'elles tiennent (Ch.37).

[^c43-coll]: CNIL, [Sanctions](https://www.cnil.fr/fr/thematique/cnil/sanctions), page thématique ; Clairmont Novus, [la CNIL sanctionne une société et dix collectivités](https://www.clairmont-novus.law/publications/actualites/securite-des-donnees-la-cnil-sanctionne-une-societe-et-dix-collectivites), 2026.
[^c43-cnil]: CNIL, [Comment se passe un contrôle de la CNIL ?](https://cnil.fr/fr/comment-se-passe-un-controle-de-la-cnil)
[^c43-bilan]: CNIL, [Sanctions et mesures correctrices : bilan 2025](https://cnil.fr/fr/bilan-sanctions-2025).
[^c43-mdp]: Clairmont Novus, article cité, à propos de la délibération SAN-2026-016 du 12 novembre 2026.

---
