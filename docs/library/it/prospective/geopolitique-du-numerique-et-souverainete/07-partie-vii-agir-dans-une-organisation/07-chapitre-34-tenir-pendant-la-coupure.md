---
title: Chapitre 34 — Tenir pendant la coupure
source: IT/09 Technologies & prospective/Géopolitique du numérique et souveraineté.md
note: Géopolitique du numérique et souveraineté
up:
- - Géopolitique du numérique et souveraineté
  - ../index.md
- - Partie VII — Agir dans une organisation
  - index.md
---

## 34.1 Le mode dégradé

Le **mode dégradé** décrit comment l'activité continue, moins bien, sans l'outil habituel. Les hôpitaux connaissent cela : quand l'informatique tombe, on reprend le papier. Cela marche parce que les fiches sont imprimées, rangées et que l'on s'y exerce.

Chez Hélianthe, chaque activité vitale a une feuille unique : que fait-on la première heure, le premier jour, la première semaine ? Pour la surveillance des pompes, la réponse est rassurante : les pompes fonctionnent sans réseau et sonnent sur place. Il faut seulement prévenir les hôpitaux que la supervision à distance est arrêtée, ce qui suppose d'avoir **la liste des numéros de téléphone ailleurs que dans le service coupé**.

## 34.2 La trousse de survie

Voici ce qu'une organisation devrait détenir hors de son fournisseur principal.

- [ ] Un annuaire imprimé : équipe de crise, clients critiques, fournisseurs, banque, assureur, autorités
- [ ] Un canal de communication chez un autre fournisseur, avec les comptes déjà créés
- [ ] Un compte administrateur de secours, qui ne dépend pas de l'annuaire principal
- [ ] Le nom de domaine chez un bureau d'enregistrement distinct, avec un accès connu de deux personnes
- [ ] Une sauvegarde récente, lisible sans le fournisseur, et les clés qui vont avec
- [ ] Les contrats et les plans de sortie, en version imprimée ou sur un support séparé
- [ ] Un moyen de payer les salaires si l'outil de gestion ne répond plus

Le nom de domaine mérite une explication. Si l'adresse `helianthe.example` vous appartient et que vous en contrôlez les réglages, vous pouvez diriger le courrier vers un autre service en quelques heures. Si elle est gérée par le fournisseur coupé, vous perdez aussi votre adresse.

## 34.3 Les stocks et la seconde source

Pour le matériel, on tient avec des pièces. Le stock a longtemps été considéré comme un gaspillage, et le **juste-à-temps** comme un idéal. Les pénuries de 2021 et l'affaire Nexperia ont changé les calculs.

Tout stocker ruinerait l'entreprise. On vise les pièces **bon marché, sans équivalent et longues à obtenir**. Les deux transistors à 4 centimes du chapitre 10 remplissent les trois conditions : un an d'avance coûte à Hélianthe moins de 5 000 euros, pour une ligne de production qui rapporte cent fois plus par jour. Le microcontrôleur, plus cher, justifie quatre mois de stock et une **seconde source**, c'est-à-dire un autre modèle déjà qualifié. La qualification prend huit mois et se fait à froid, jamais pendant la pénurie.

## 34.4 S'exercer

Un **exercice sur table** réunit la direction pendant deux heures autour d'un scénario : *il est 8 h 10, plus personne n'accède à sa messagerie, le fournisseur invoque une décision administrative.* On ne touche à aucune machine. On parle, et l'on découvre que le numéro du responsable de la banque était dans la messagerie. L'annexe F fournit un scénario prêt à l'emploi et son corrigé.

> **À retenir.** Tenir trois semaines demande un mode dégradé écrit, une trousse de survie hors du fournisseur principal et un nom de domaine maîtrisé. On stocke les pièces bon marché, uniques et longues à obtenir. Un exercice de deux heures par an révèle presque tout.

---
