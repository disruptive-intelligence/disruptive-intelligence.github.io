---
title: Chapitre 17 — Évaluer un fournisseur ou un sous-traitant
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Due diligence.md
note: Due diligence
up:
- - Due diligence
  - ../index.md
- - Partie III — Connaître ses tiers
  - index.md
---

Avec un fournisseur, on craint rarement un complot. On craint qu'il ne livre pas, qu'il disparaisse, qu'il emploie des gens dans des conditions inacceptables, ou qu'il laisse entrer un pirate.

## 17.1 Peut-il tenir ?

La solidité financière se lit d'abord dans les comptes des trois derniers exercices : évolution du chiffre d'affaires, rentabilité, trésorerie, dettes. Le cours [FININT — investigation financière](../../../osint/finint-investigation-financiere/index.md) explique cette lecture. Un acheteur retiendra surtout deux signes : des capitaux propres négatifs, et des délais de paiement aux fournisseurs qui s'allongent. Lorsque les comptes sont déposés sous option de confidentialité, on les demande directement.

La **dépendance** se mesure dans les deux sens. S'il réalise plus d'un tiers de son activité avec nous, notre départ peut le condamner, et le pousser à accepter n'importe quoi pour rester. S'il est le seul au monde à fabriquer la pièce, c'est nous qui dépendons de lui. On demande enfin qui sont ses propres fournisseurs critiques, car la fragilité se trouve souvent un étage plus bas.

## 17.2 L'obligation de vigilance sociale

Tout donneur d'ordre qui signe un contrat d'au moins **5 000 € hors taxes** pour un travail ou une prestation de service doit se faire remettre l'**attestation de vigilance** de l'Urssaf, puis en réclamer une nouvelle **tous les six mois** jusqu'à la fin du contrat. Il en vérifie l'authenticité en ligne.[^urssaf] La preuve d'immatriculation s'y ajoute, ainsi que la liste des salariés étrangers soumis à autorisation de travail le cas échéant. Pour une entreprise établie hors de France, d'autres documents sont exigés, notamment ceux relatifs au détachement.

L'enjeu est direct. Faute de vérification, le donneur d'ordre peut devoir payer solidairement les cotisations, impôts et salaires éludés par un sous-traitant qui dissimule du travail. La loi du 25 juin 2026 a en outre créé une obligation propre au maître d'ouvrage à l'égard des sous-traitants qu'il accepte, ce que la jurisprudence n'imposait pas jusque-là.[^mo2026] C'est la vérification la plus simple de tout ce cours, et l'une des plus oubliées.

## 17.3 Est-il sûr ?

Dès qu'un fournisseur accède au réseau, héberge des données ou livre un logiciel, la sécurité entre dans l'évaluation. Le chapitre 38 y est consacré. On retiendra ici une seule question, qui en remplace vingt : **que se passe-t-il chez nous s'il est compromis demain matin ?** La réponse donne le niveau de vérification.

## 17.4 La fraude au faux fournisseur

Une part des ennuis ne vient pas du fournisseur mais de quelqu'un qui se fait passer pour lui. Un courriel annonce un changement de coordonnées bancaires, le service comptable met la fiche à jour, et la facture suivante part chez l'escroc. La parade tient en une règle : **aucun changement de compte bancaire n'est enregistré sans rappel** au numéro déjà connu, par une seconde personne. Le cours [Cybersécurité du quotidien](../../../concepts/cybersecurite-du-quotidien/index.md) décrit ces scénarios et la conduite à tenir.

## 17.5 Le cas de l'acheteur public

Une collectivité, un hôpital ou un ministère ne choisit pas librement ses fournisseurs. Il doit respecter l'égalité entre les candidats, et ne peut écarter une entreprise que pour les motifs prévus par le code de la commande publique : condamnations définitives pour certaines infractions, impôts et cotisations impayés, conflit d'intérêts, manquements graves dans un marché précédent. Un article de presse ne suffit pas.

La vérification existe pourtant. Elle passe par les certificats exigés de l'attributaire, l'examen des **offres anormalement basses**, l'obligation de répondre lorsqu'on interroge un candidat, et l'agrément des sous-traitants. L'acheteur public surveille aussi les ententes : des offres rédigées avec les mêmes fautes d'orthographe, des prix qui s'écartent d'un pourcentage constant, des candidats qui se retirent à tour de rôle. L'AFA et la direction des achats de l'État ont publié un guide propre à l'achat public, actualisé en septembre 2026.

La conséquence pour une entreprise candidate est claire. Une condamnation pour corruption ne coûte pas seulement une amende : elle peut fermer l'accès à la commande publique.

## 17.6 Dons, parrainages et associations

Verser de l'argent à une association paraît sans danger. C'est l'un des chemins les plus discrets de la corruption, parce qu'il n'y a pas de livraison à contrôler. Le guide de l'AFA cite une entreprise qui a négocié 795 millions de dollars avec les autorités américaines et néerlandaises, pour des dons et des parrainages versés à des organismes liés à un responsable public étranger.[^afa-guide-7]

On vérifie donc l'existence de l'association, ses dirigeants, ses comptes, et l'usage prévu de la somme. On demande qui a suggéré ce bénéficiaire, et quelle décision ce responsable doit prendre bientôt. On verse sur le compte de l'organisme, jamais d'une personne, et l'on demande un compte rendu.

[^urssaf]: Service public, [*Attestation de vigilance*](https://entreprendre.service-public.gouv.fr/vosdroits/F31422), consulté en décembre 2026.
[^mo2026]: Ministère de l'Économie, direction des affaires juridiques, [présentation de la loi du 25 juin 2026](https://www.economie.gouv.fr/daj/loi-relative-la-lutte-contre-les-fraudes-sociales-et-fiscales-un-nouveau-levier-pour-freiner-le-travail-dissimule). L'entrée en vigueur dépend d'un décret, au plus tard fin décembre 2026 : date exacte à vérifier sur Légifrance.
[^afa-guide-7]: Agence française anticorruption, [*Évaluation des tiers au regard du risque de corruption en entreprise*](https://www.agence-francaise-anticorruption.gouv.fr/toutes-les-ressources/guide-evaluation-des-tiers-au-regard-du-risque-de-corruption-en-entreprise), fiches pratiques, 8 septembre 2026.
