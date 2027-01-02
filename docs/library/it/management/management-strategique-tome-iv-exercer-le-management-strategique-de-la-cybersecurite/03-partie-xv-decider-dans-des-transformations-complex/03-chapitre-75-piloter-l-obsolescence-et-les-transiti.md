---
title: Chapitre 75 — Piloter l'obsolescence et les transitions de long terme
source: IT/10 Management & stratégie/Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité.md
note: Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité
up:
- - Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité
  - ../index.md
- - Partie XV — Décider dans des transformations complexes
  - index.md
---

## 75.1 La pompe de 2039

M40. HELIOMED vend cette année des pompes PX-40 prévues pour durer **douze ans**. Yann Prigent vous pose une question simple : *« Les signatures qui protègent leurs mises à jour seront-elles encore sûres dans douze ans ? »*

Aucun ordinateur quantique capable de les casser n'existe publiquement aujourd'hui. Personne ne sait quand il y en aura un. Un nouveau composant pour la pompe coûterait 1,8 M€ de développement.

Attendez-vous d'en savoir plus ?

## 75.2 L'informatique vieillit de plusieurs façons

L'**obsolescence** ne se résume pas à l'ancienneté. Un système peut cesser d'être **corrigé** par son éditeur, d'être **compris** par quelqu'un, d'être **compatible** avec les autres, ou d'être **adapté** à la menace. Un logiciel de vingt ans, corrigé et connu de trois personnes, se porte mieux qu'un outil de quatre ans que personne n'ose toucher.

Les organisations découvrent leurs fins de vie une par une, dans l'urgence. Un **registre patrimonial** les rend visibles.

| Système | Fin du support | Qui le comprend | Remplacement | Coût annuel du maintien | Date limite de décision |
|---|---|---|---|---:|---|
| Automates de la ligne 2 | Dans 3 ans | 2 personnes | 18 mois | 14 k€ | **Dans 18 mois** |
| Gestion des stocks | Passée depuis 2 ans | 1 personne | 12 mois | 37 k€ | Dépassée |
| Passerelle HelioLink, 1ʳᵉ génération | Dans 4 ans | 6 personnes | 24 mois | 20 k€ | Dans 2 ans |
| Signature des mises à jour de la PX-40 | Incertaine | 3 personnes | 30 mois | — | **À déterminer** |

La dernière colonne est la plus importante. **Date limite de décision = fin de vie − durée de remplacement.** Elle arrive toujours bien plus tôt qu'on ne l'imagine. Pour les stocks, elle est passée, et l'entreprise paie 37 k€ par an le droit de ne pas y penser.

## 75.3 Une transition longue : le post-quantique

Un ordinateur quantique assez puissant casserait les méthodes cryptographiques à clé publique les plus répandues, comme RSA et les courbes elliptiques. Des remplaçants existent : le NIST américain a publié ses trois premières normes en août 2024. Les détails techniques sont dans [Cryptographie appliquée et post-quantique](../../../../cyber/cryptographie/cryptographie-appliquee-et-post-quantique/index.md).

Pour un dirigeant, l'essentiel tient dans une comparaison proposée par Michele Mosca. Notez **X**, le temps pendant lequel l'information ou l'appareil doit rester sûr. **Y**, le temps qu'il faudra pour migrer. **Z**, le temps avant que la menace se réalise. **Si X + Y dépasse Z, vous êtes déjà en retard**[^c75-mosca].

Pour la PX-40 : X = 12 ans, Y = 2,5 ans. Total : 14,5 ans. Z est inconnu. Une pompe vendue aujourd'hui sera encore en service en 2039.

Or les autorités donnent des repères. L'ANSSI annonce vouloir exiger une résistance quantique pour l'entrée en qualification des produits de sécurité à partir de 2027, et juge déraisonnable d'acheter après 2030 des produits qui en seraient dépourvus. La feuille de route européenne vise 2030 pour les usages les plus exposés et 2035 pour la plupart des autres[^c75-anssi]. Le NIST a publié en octobre 2026 son rapport définitif sur la transition, qui conduit à abandonner progressivement les anciens algorithmes autour des mêmes échéances[^c75-nist].

On n'a donc pas besoin de connaître Z. Vers 2030, un hôpital demandera probablement une preuve. Le risque commercial précédera peut-être le risque technique.

Deux usages n'ont pas la même urgence. La **confidentialité** est menacée dès maintenant : on peut enregistrer aujourd'hui des échanges chiffrés pour les lire plus tard. Les **signatures** ne sont menacées que le jour où la machine existera, sauf pour ce qui ne pourra plus être mis à jour à ce moment-là. Une pompe dont la clé de vérification est gravée dans un composant appartient à cette seconde catégorie.

## 75.4 Préparer n'est pas s'engager

Deux excès se répondent. *« C'est de la science-fiction, attendons »* : on fabriquera jusqu'en 2030 des appareils impossibles à adapter. *« Migrons tout »* : on dépensera beaucoup pour des solutions encore jeunes, qu'il faudra peut-être reprendre.

On les sépare avec une distinction : que peut-on faire qui soit **utile quoi qu'il arrive**, et qu'est-ce qui est **irréversible** ?

| | Exemples chez HELIOMED | Coût | Quand |
|---|---|---:|---|
| **Utile dans tous les cas** | Savoir où l'on utilise la cryptographie ; pouvoir changer un algorithme par simple mise à jour ; clause dans chaque nouveau contrat | 60 k€ | Maintenant |
| **Expérience limitée** | Essayer une double signature, ancienne et nouvelle, sur dix pompes de laboratoire | 45 k€ | Dans l'année |
| **Irréversible, daté** | Composant de la prochaine version de la pompe, avec assez de mémoire | Intégré au renouvellement prévu, **+120 k€** | Lors de la prochaine conception, dans 14 mois |
| **Irréversible, à différer** | Remplacement des 6 400 pompes en service | Plusieurs millions | Décision dans 3 ans, avec les informations d'alors |

La troisième ligne est la vraie découverte. Le nouveau composant isolé coûterait 1,8 M€. Placé dans une conception déjà prévue, il en coûte 120 k€. **Les transitions longues se greffent sur les renouvellements ordinaires.** Celui qui connaît le calendrier des remplacements économise l'essentiel.

Cette façon de faire crée une **option** (chapitre 14) : on dépense un peu pour garder le droit de décider plus tard. Une option a une date d'expiration. La conception de la prochaine pompe sera figée dans quatorze mois. Après, ce ne sera plus 120 k€.

L'ANSSI recommande par ailleurs l'**hybridation** : combiner un algorithme éprouvé et un algorithme nouveau, de sorte que la protection tienne tant que l'un des deux résiste.

## 75.5 Les fournisseurs et les contrats

Vous ne changerez pas seul la cryptographie de vos équipements : elle se trouve dans des produits achetés. Le levier est le **renouvellement des contrats**. Trois phrases suffisent dans un appel d'offres.

- Fournissez la liste des mécanismes cryptographiques utilisés, et celle des composants qui ne peuvent pas être mis à jour.
- Indiquez à quelle date et à quel prix vous proposerez une version résistante.
- Engagez-vous à la fournir pendant la durée du contrat, ou à nous laisser partir.

Un fournisseur qui répond *« nous suivons le sujet »* ne le suit pas.

```mermaid
flowchart TD
    I["Où utilise-t-on ce qui va vieillir ?"] --> D{"Peut-on le changer<br/>par une mise à jour ?"}
    D -- oui --> P["Préparer le changement,<br/>choisir la date plus tard"]
    D -- non --> R{"Un renouvellement<br/>est-il déjà prévu ?"}
    R -- oui --> G["Y greffer l'exigence maintenant"]
    R -- non --> C{"Durée de vie + migration<br/>dépassent-elles l'échéance ?"}
    C -- oui --> A["Dossier de décision<br/>dans l'année"]
    C -- non --> W["Inscrire au registre,<br/>revoir chaque année"]
    P --> W
    G --> W
```


*L'inventaire est utile s'il mène à ces questions. Un inventaire complet et sans décision est un second registre oublié.*

## 75.6 Une méthode : la revue patrimoniale

Une demi-journée par an, avec les responsables de l'exploitation, du produit, des achats et de la finance. On relit le registre. Pour chaque ligne dont la date limite tombe dans les deux ans : *remplacer, prolonger avec un coût affiché, ou arrêter le service*. On inscrit un montant annuel de **renouvellement** au budget, comme on entretient un bâtiment.

Ce montant est la partie difficile. Le renouvellement n'apporte aucune fonction nouvelle, donc personne ne le réclame. Affichez en face le coût annuel du maintien, qui augmente, et le nombre de personnes qui savent encore.

**Là où la méthode se retourne.** Tout n'a pas besoin d'être renouvelé : un vieux système isolé, stable et compris peut attendre. Le post-quantique peut aussi servir d'argument pour acheter des produits dont on n'a pas l'usage, alors que des serveurs sans correction depuis deux ans sont attaqués aujourd'hui. Traitez d'abord ce qui brûle. Chez Atelier Martin, la question quantique se réglera sans le patron, par les mises à jour de son ordinateur et de sa banque. Sa vraie obsolescence est la machine de neuf ans, et le seul réparateur de la région, qui en a soixante-trois.

## 75.7 Exercice : les compteurs

Une régie d'électricité va acheter 30 000 compteurs communicants, à 90 € pièce, pour quinze ans. Ils envoient des relevés toutes les demi-heures. Leur mémoire ne permet pas de nouvel algorithme. Une version adaptable coûte 104 €, et sera livrée avec cinq mois de retard. La pose dure deux ans.

**À produire :** le surcoût, l'application de la comparaison X + Y, et votre recommandation.

??? success "Corrigé"

    *Surcoût.* 14 € × 30 000 = **420 k€**, sur 2,7 M€, soit environ 16 %.

    *Comparaison.* X = 15 ans. Y : un remplacement prendrait deux ans, plus l'appel d'offres, disons trois. X + Y = 18 ans, soit 2045. Cela dépasse nettement les repères de 2030 et 2035. Remplacer plus tard coûterait au moins 2,7 M€, plus une seconde pose.

    *Recommandation.* Prendre la version adaptable. Payer 420 k€ aujourd'hui pour éviter une probabilité, même de 20 %, de tout refaire est raisonnable : 20 % × 2,7 M€ = 540 k€, sans la pose. Demander une preuve que la mise à jour fonctionne, **sur cent compteurs**, avant la livraison complète.

    *Et la confidentialité ?* Des relevés toutes les demi-heures disent quand les habitants sont chez eux. Leur intérêt pour un curieux dans quinze ans est faible. Le risque principal concerne les ordres envoyés au compteur, donc la signature.

    Acheter 5 000 compteurs actuels pour les besoins urgents, puis attendre, est une solution mixte acceptable.

    **Erreur fréquente.** Fonder la décision sur une date d'arrivée de l'ordinateur quantique.

## 75.8 À retenir

L'obsolescence touche le support, la compréhension, la compatibilité et la menace. La date limite de décision précède la fin de vie de toute la durée du remplacement. Pour le post-quantique, on compare la durée de vie et le temps de migration aux échéances connues. On fait tout de suite ce qui est utile dans tous les cas, on greffe l'irréversible sur un renouvellement prévu, on diffère le reste avec une date.

**Question de transfert.** Quel équipement achetez-vous cette année qui fonctionnera encore en 2035 ? Peut-on y changer un algorithme ?

**Pour continuer.** Chapitre 14 sur les options, chapitre 34 pour les clauses, chapitre 72 pour l'usine. Voir aussi [Certificats numériques et PKI en entreprise](../../../../cyber/cryptographie/certificats-numeriques-et-pki-en-entreprise/index.md).

**Bibliographie commentée.** *Autorité :* les avis et la foire aux questions de l'ANSSI, à relire chaque année, car ils évoluent. *Normes :* FIPS 203, 204 et 205 du NIST, 2024. *Limite :* toutes les dates d'arrivée d'un ordinateur quantique utile sont des opinions d'experts, très dispersées.

[^c75-mosca]: M. Mosca, « Cybersecurity in an Era with Quantum Computers: Will We Be Ready? », [*IEEE Security & Privacy*, vol. 16, n° 5, 2018, p. 38-41](https://doi.org/10.1109/MSP.2018.3761723).
[^c75-anssi]: ANSSI, [foire aux questions sur la cryptographie post-quantique](https://cyber.gouv.fr/enjeux-technologiques/cryptographie-post-quantique/faq-pqc/). Nous n'avons pu en consulter que des extraits : vérifiez les échéances sur la page. L'agence y précise que ces préconisations n'ont pas, à ce stade, de valeur réglementaire contraignante.
[^c75-nist]: NIST, [IR 8547, *Transition to Post-Quantum Cryptography Standards*](https://csrc.nist.gov/news/2026/transition-to-pqc-standards-nist-ir-8547), version finale, octobre 2026.

---
