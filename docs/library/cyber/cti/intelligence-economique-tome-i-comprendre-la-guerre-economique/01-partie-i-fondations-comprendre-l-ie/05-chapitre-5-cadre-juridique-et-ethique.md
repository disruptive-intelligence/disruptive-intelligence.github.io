---
title: Chapitre 5 — Cadre juridique et éthique
source: Cyber/01 CTI & renseignement/Influence & intelligence économique/Intelligence économique — Tome I, Comprendre la guerre économique.md
note: Intelligence économique — Tome I, Comprendre la guerre économique
up:
- - Intelligence économique — Tome I, Comprendre la guerre économique
  - ../index.md
- - 'Partie I — Fondations : comprendre l''IE'
  - index.md
---

La frontière entre l'IE et l'espionnage n'est pas une affaire de degré, mais de droit et de méthode. Ce chapitre dit ce qui est permis, ce qui ne l'est pas, et ce que la déontologie ajoute à la loi. Il vaut mieux le lire avant de collecter la première information qu'après.

## 5.1 Ce qui est légal en IE

Le terrain de l'IE légale est bien plus vaste qu'on ne l'imagine, et l'essentiel de ce qu'une entreprise a besoin de savoir s'y trouve.

La **collecte en sources ouvertes** (OSINT) est légale : registres publics, presse, brevets, publications scientifiques, appels d'offres, réseaux sociaux publics. Légal ne veut pas dire sans règle, puisque le droit d'auteur, les conditions d'utilisation des sites et le RGPD s'appliquent (5.4). L'**analyse** de ces matériaux l'est également. Croiser les brevets, les recrutements, les publications et les comptes publiés d'un concurrent n'a rien d'une intrusion, même si le résultat lui déplaît.

Le **debriefing de salons et de conférences** est légal lui aussi. On peut écouter, observer, poser des questions ouvertes dans un cadre professionnel, à condition de se présenter sous sa vraie identité.

Les deux autres piliers ont leur propre périmètre. La **protection du patrimoine** recouvre la classification, les accords de confidentialité, la prévention des fuites de données et la sécurité des déplacements. L'**influence** passe par le lobbying déclaré, inscrit au répertoire de la HATVP ou au registre de transparence de l'UE. La **contre-influence** utilise le droit de réponse, la communication stratégique et la mobilisation d'alliés.

## 5.2 Ce qui ne l'est pas

Il n'existe pas en droit français d'infraction unique d'« espionnage industriel ». Les faits se poursuivent par plusieurs textes, et il est utile de savoir lequel s'applique à quoi, autant pour ne pas franchir la ligne que pour porter plainte quand un autre l'a franchie.

Une première série de textes punit la manière dont l'information a été **prise** : l'accès frauduleux à un système d'information, le vol de documents, l'abus de confiance d'un salarié, l'écoute de propos privés, l'interception de correspondances. Une deuxième punit le fait d'avoir **acheté** quelqu'un, qu'il s'agisse d'un agent public ou du salarié d'une entreprise privée. Une troisième, plus lourde, s'applique quand une **puissance étrangère** ou une zone protégée est en jeu.

| Comportement | Texte |
|---|---|
| Accès ou maintien frauduleux dans un système, extraction de données | Code pénal, 323-1 à 323-3 |
| Vol de documents, abus de confiance | Code pénal, 311-1 et 314-1 |
| Écoute ou enregistrement de propos privés | Code pénal, 226-1 |
| Interception de correspondances | Code pénal, 226-15 |
| Recel de documents volés | Code pénal, 321-1 |
| Révélation d'un secret de fabrication par un salarié | Code du travail, L.1227-1 |
| Corruption active et passive d'un agent public | Code pénal, 433-1 et 432-11 |
| Trafic d'influence | Code pénal, 433-1, 433-2 et 432-11 |
| Corruption entre personnes privées (acheter un salarié) | Code pénal, 445-1 et 445-2 |
| Usurpation de l'identité d'un **tiers réel** pour troubler ou nuire | Code pénal, 226-4-1 |
| Livraison d'informations à une puissance étrangère | Code pénal, 411-6 à 411-8 |
| Entrée ou captation dans une zone à régime restrictif | Code pénal, 413-7 et R.413-5-1 |

Trois points prêtent à confusion.

Les **fausses identités**, d'abord. Inventer un personnage n'est pas toujours l'infraction d'usurpation, qui vise un tiers réel. Mais mentir pour obtenir un secret expose à l'escroquerie et à la concurrence déloyale, et rend l'information inutilisable devant un juge. Contrairement à certaines pratiques tolérées en OSINT technique, l'IE impose donc la transparence dans les interactions humaines. Règle du cours : **identité réelle dans tout contact humain**.

Le **secret des affaires**, ensuite. Sa violation engage la **responsabilité civile** (loi du 30 juillet 2018). Il n'existe pas de délit propre de violation du secret des affaires : le pénal passe par les textes du tableau.

Le **recel**, enfin. Utiliser un document volé est un délit, même si on ne l'a pas volé soi-même. Le document « tombé du camion » est un piège : celui qui le reçoit et s'en sert devient à son tour poursuivable.

## 5.3 Le secret des affaires

La directive européenne 2016/943, transposée en France par la loi du 30 juillet 2018 (articles L.151-1 et suivants du Code de commerce), protège les informations qui remplissent trois conditions cumulatives :

1. Elles sont **secrètes** : ni généralement connues, ni facilement accessibles pour les spécialistes du secteur.
2. Elles ont une **valeur commerciale**, réelle ou potentielle, parce qu'elles sont secrètes : un procédé de fabrication, une formulation, une liste de clients, une stratégie non publique.
3. Elles font l'objet de **mesures de protection raisonnables** : classification, marquage, contrôle d'accès, accord de confidentialité.

C'est sur la troisième que les dossiers échouent. Un document accessible à tous dans l'espace partagé, ou posé sur un bureau de l'open space, n'est pas protégé au sens de la loi, même si tout le monde dans l'entreprise le sait sensible.

La protection a aussi des limites. La **découverte indépendante** et l'**ingénierie inverse** d'un produit acquis licitement sont permises, sauf contrat contraire : un concurrent a le droit d'acheter votre produit et de le démonter. Le secret n'est pas opposable au **lanceur d'alerte**, à la liberté d'informer, ni aux salariés dans leurs échanges avec leurs représentants. L'action se prescrit par **5 ans**. Enfin, le juge peut faire céder le secret devant le **droit à la preuve**, si la pièce est indispensable et l'atteinte proportionnée (Ch.53).

La preuve est décisive : l'entreprise doit pouvoir démontrer qu'elle protégeait l'information, pas seulement affirmer qu'elle était confidentielle. L'**e-Soleau** de l'INPI y aide, en donnant une date certaine à un document. Elle coûte 15 € jusqu'à 50 Mo, se conserve 5 ans et se proroge jusqu'à 20 ans.[^ie-esoleau] C'est une **preuve de date**, pas un titre de propriété : elle montre que vous possédiez l'information tel jour, elle n'interdit rien à personne.

## 5.4 Le RGPD appliqué à l'IE

La veille et l'investigation IE traitent inévitablement des données personnelles : noms de dirigeants, profils LinkedIn, organigrammes, réseaux de relations. Une donnée publique reste une donnée personnelle, et le RGPD s'applique.

La **base légale** la plus courante est l'intérêt légitime (article 6.1.f). L'entreprise a un intérêt légitime à connaître son environnement concurrentiel et à protéger ses intérêts, à condition d'avoir écrit la mise en balance avec les droits des personnes. Cette page se rédige avant la mission, car c'est l'une des premières qu'un contrôleur demandera.

La **proportionnalité** commande tout le reste. On ne collecte que ce qui répond à la question posée : la vie familiale d'un ingénieur n'a rien à faire dans une fiche concurrent. On ne conserve que le temps nécessaire, en fixant une date de suppression par dossier, et on documente la finalité.

L'**information des personnes** est plus délicate. L'article 14 l'impose en principe quand les données viennent d'ailleurs que de la personne elle-même. Une exception existe si l'information compromettait gravement le but poursuivi ; il faut alors la justifier par écrit, au cas par cas.

Les **données sensibles** (opinions, santé, religion, orientation sexuelle) sont interdites sauf exception. C'est la faute classique des cartographies de parties prenantes, où l'on note sans y penser les opinions politiques d'un élu local ou d'un responsable associatif.

Le **DPO** doit être associé dès le cadrage. Une analyse d'impact s'impose si le suivi est systématique ou à grande échelle.

## 5.5 La déontologie de l'analyste IE

Au-delà du cadre légal, la déontologie impose cinq règles. Elles ne sont pas une décoration : elles déterminent si le dirigeant peut s'appuyer sur ce que l'analyste lui remet.

- **La transparence des méthodes** : la méthode est explicable et défendable, devant un client comme devant un juge.
- **La distinction entre fait, hypothèse et opinion** : on ne présente jamais une hypothèse comme un fait, même quand le lecteur aimerait une réponse nette.
- **La rigueur des sources** : cotation systématique, recoupement, recherche des biais.
- **Le refus de la manipulation** : l'influence convainc à visage découvert, la manipulation trompe sur l'identité ou sur les faits.
- **L'honnêteté sur l'incertitude** : dire « nous ne savons pas » quand c'est le cas.

**Le test du sous-traitant** permet de vérifier que ces règles tiennent. Beaucoup de dérapages passent par un prestataire, à qui l'on demande un résultat sans regarder comment il l'obtient. Une entreprise qui achète une information dont l'origine est inexplicable ne s'en protège pas : elle s'expose. Le contrat doit imposer les mêmes règles et la traçabilité des sources.

[^ie-esoleau]: INPI, [proroger une e-Soleau](https://www.inpi.fr/realiser-demarches/propriete-intellectuelle/proroger-une-e-soleau).
