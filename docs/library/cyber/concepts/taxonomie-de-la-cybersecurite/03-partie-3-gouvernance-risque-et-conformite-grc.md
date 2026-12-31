---
title: Partie 3 — Gouvernance, risque et conformité (GRC)
source: Cyber/11 Concepts/Cartes & familles/Taxonomie de la cybersécurité.md
note: Taxonomie de la cybersécurité
up:
- - Taxonomie de la cybersécurité
  - index.md
---

> La GRC répond à : *qui décide, sur quelles bases, et comment prouve-t-on qu'on maîtrise ?* C'est la fonction *Govern* placée au centre du NIST CSF 2.0. Sans gouvernance, la technique est aveugle.


## Chapitre 29 — PSSI, politiques, standards et procédures

**Définition.** La documentation de sécurité s'organise en *niveaux* allant du général au précis.

- **PSSI** (Politique de Sécurité des SI) : document fondateur exprimant les *objectifs* et la *volonté* de l'organisation. Le « pourquoi ».
- **Politiques** : règles de haut niveau par domaine (mots de passe, accès, sauvegarde).
- **Standards** : exigences concrètes et obligatoires (« longueur minimale 14 caractères », « TLS 1.2+ »). Le « quoi ».
- **Procédures** : étapes détaillées pour appliquer un standard. Le « comment ».
- **Guides/recommandations** : conseils non obligatoires.

Une bonne règle se reconnaît à une personne qui l'a comprise sans avoir à demander d'explication. « Les accès doivent être gérés de façon appropriée » ne dit rien. « Le compte d'une personne qui part est fermé le jour de son départ » se vérifie. Relisez vos politiques avec cette question : comment prouverais-je demain matin que cette phrase est respectée ?

🧭 **Taxonomie** — Pyramide documentaire : PSSI → politiques → standards → procédures. Plus on descend, plus c'est précis et opérationnel.

⚠️ **Erreur fréquente** — Écrire des politiques que personne n'applique ni ne contrôle (« sécurité-papier »). Un document non appliqué crée un faux sentiment de sécurité.

🎯 **À retenir** — La PSSI fixe le cap ; les standards et procédures le rendent applicable et vérifiable.


## Chapitre 30 — Analyse de risque

**Définition.** Démarche structurée pour *identifier, estimer et hiérarchiser* les risques, afin de décider lesquels traiter en priorité.

**Étapes type.** Identifier les actifs → identifier menaces et vulnérabilités → estimer vraisemblance et impact → évaluer le niveau de risque → décider du traitement. Méthodes connues : EBIOS Risk Manager (France/ANSSI), ISO 27005, FAIR (quantitatif, en valeur monétaire).

**Quatre traitements possibles du risque :**

- **Réduire** (mettre des contrôles),
- **Transférer** (assurance, sous-traitance),
- **Éviter** (renoncer à l'activité risquée),
- **Accepter** (assumer le risque résiduel, formellement).

L'analyse échoue rarement par manque de méthode. Elle échoue parce que l'on a réuni uniquement des informaticiens, ou parce que tous les risques finissent « modérés ». Obligez le groupe à classer : lequel de ces deux événements vous empêcherait de dormir ? La discussion qui suit révèle des désaccords utiles. Une carte où trois risques sont nettement en tête vaut mieux qu'une carte parfaitement équilibrée.

🧭 **Taxonomie** — Cœur de la GRC ; fait le pont entre risque technique et risque métier (chapitre 10). Alimente l'homologation (chapitre 31).

🎯 **À retenir** — On ne traite jamais tous les risques ; on les *priorise* en fonction de vraisemblance × impact, puis on choisit consciemment réduire/transférer/éviter/accepter.


## Chapitre 31 — Homologation et acceptation du risque

**Définition.**

- **Homologation** (accreditation/authorization to operate) : décision *formelle*, prise par une autorité responsable, autorisant un système à fonctionner *en connaissance des risques résiduels*.
- **Acceptation du risque** : reconnaissance explicite et tracée qu'un risque résiduel est assumé par un responsable identifié.

**Principe.** La sécurité parfaite n'existe pas ; il reste toujours un risque résiduel. L'homologation force une *décision consciente et responsable* plutôt qu'un risque subi par défaut. Elle a un propriétaire et une date de revue.

Un risque accepté doit pouvoir être compris par la personne qui signe. Évitez « exposition résiduelle liée à l'obsolescence du composant ». Écrivez : « Si quelqu'un attaque ce serveur, nous perdrons la facturation pendant une semaine ; nous acceptons ce risque jusqu'au 30 juin, date de son remplacement. » La signature change alors de nature, et il n'est pas rare que le budget apparaisse au moment de la demander.

⚠️ **Erreur fréquente** — Laisser le risque résiduel « non décidé » : personne ne l'assume, donc personne ne le surveille. L'acceptation doit être nominative et datée.

🧭 **Taxonomie** — Aboutissement de l'analyse de risque ; relève de la gouvernance (qui *signe*).

🎯 **À retenir** — Accepter un risque est une décision légitime — à condition qu'elle soit explicite, tracée et portée par une autorité.


## Chapitre 32 — Gestion des vulnérabilités

**Définition.** Processus *continu* d'identification, d'évaluation, de priorisation et de correction des vulnérabilités du parc.

**Cycle.** Découverte (scanners, veille CVE, pentest) → évaluation (gravité via CVSS, exploitabilité via EPSS, exposition réelle) → priorisation → remédiation (patch, contournement) → vérification → reporting. Notions clés : **CVE** (identifiant de vulnérabilité), **CVSS** (score de gravité 0–10), **EPSS** (probabilité d'exploitation), **KEV** (catalogue des vulnérabilités activement exploitées de la CISA).

Le nombre de failles publiées explose, et aucune équipe ne peut suivre la liste entière. La bonne nouvelle est que l'immense majorité ne sera jamais exploitée. Trois tas suffisent : ce qui se corrige aujourd'hui, parce que quelqu'un l'exploite et que nous sommes exposés ; ce qui suivra le cycle normal ; ce que l'on note sans agir. Le cours sur la gestion des vulnérabilités détaille cette répartition.

Trois outils aident à former ces tas. Le catalogue KEV de la CISA dit si une faille est déjà exploitée. L'EPSS, dont la cinquième version est parue en 2026, estime la probabilité qu'elle le soit bientôt.[^epss5] Votre inventaire dit enfin si vous êtes concernés et si la machine est exposée, et aucun organisme ne répondra à cette dernière question pour vous. La CISA a suivi cette logique dans sa directive de juin 2026 : les délais imposés aux agences fédérales américaines y dépendent du risque et non du seul score.[^bod2604]

![Arbre complet : exploitation, automatisable, impact technique, mission, puis la décision en couleur](../../../assets/taxonomie-de-la-cybersecurite-ssvc-arbre-cisa.webp)

*L’arbre complet de la CISA. Il se lit de gauche à droite ; à chaque feuille, une action. « Act » n’apparaît que si l’exploitation est active. Figure : CISA, [*SSVC Guide*](https://www.cisa.gov/sites/default/files/publications/cisa-ssvc-guide%20508c.pdf), figure 1.*

⚠️ **Erreur fréquente** — Prioriser uniquement par CVSS. Une vulnérabilité « critique » non exposée et non exploitée est moins urgente qu'une « moyenne » exposée sur Internet et activement exploitée (présente dans le KEV). Croiser gravité, exploitabilité et exposition.

🧭 **Taxonomie** — Processus GRC opérationnel relié à la gestion des actifs (chapitre 33) et à la supervision continue (chapitre 27).

🎯 **À retenir** — Patcher tout est impossible ; patcher *intelligemment* (gravité × exploitabilité × exposition) est la compétence clé.


## Chapitre 33 — Gestion des actifs

**Définition.** Inventorier et maintenir à jour la connaissance de *tout* ce qu'on possède : matériels, logiciels, services cloud, données, comptes.

**Principe.** « On ne protège que ce qu'on connaît. » Un actif inconnu (shadow IT, serveur oublié) n'est ni patché, ni surveillé, ni sauvegardé — donc une porte d'entrée idéale. La gestion d'actifs alimente toutes les autres fonctions (vulnérabilités, surveillance, sauvegarde).

🔧 **Exemple concret** — Un vieux serveur de test, oublié de l'inventaire, exposé sur Internet et non patché : porte d'entrée classique des intrusions réelles.

Croisez plusieurs listes imparfaites au lieu d'en chercher une parfaite. L'antivirus connaît des postes, l'annuaire en connaît d'autres, la comptabilité a payé des machines que personne ne trouve. Les écarts sont la partie intéressante. Une machine présente sur le réseau et absente partout ailleurs mérite une visite le jour même.

🧭 **Taxonomie** — Fonction *Identify* du NIST CSF, prérequis de presque tout le reste. Inclut le **CMDB** et de plus en plus le **CAASM** (gestion de la surface d'attaque).

🎯 **À retenir** — L'inventaire d'actifs n'est pas un sujet « ennuyeux » : c'est la fondation de toute la sécurité. L'inconnu est l'ennemi.


## Chapitre 34 — Classification de l'information

**Définition.** Attribuer à chaque donnée un *niveau de sensibilité* (par ex. public / interne / confidentiel / secret) qui détermine les protections requises.

**Principe.** Toutes les données ne se valent pas. La classification permet d'appliquer des contrôles *proportionnés* : chiffrement, restrictions d'accès (besoin d'en connaître), règles de conservation et de destruction, marquage. Elle est le préalable à la DLP (chapitre 285).

Quatre niveaux suffisent, et trois valent souvent mieux. Si l'employé hésite, il choisira le plus élevé par prudence, et la mention perdra tout sens. Donnez des exemples de votre maison : « le planning des salles est interne, le fichier des salaires est confidentiel ». Associez surtout à chaque niveau un geste concret, comme « ne s'envoie pas à l'extérieur », sinon l'étiquette n'est qu'une couleur.

🧭 **Taxonomie** — Relie le besoin d'en connaître (chapitre 13), la confidentialité (chapitre 5) et la protection des données. Base de la gouvernance de la donnée.

🎯 **À retenir** — Sans classification, on protège tout pareil — donc on sur-protège l'inutile et on sous-protège l'essentiel.


## Chapitre 35 — Gestion des exceptions

**Définition.** Processus formel pour *autoriser temporairement* un écart à une règle de sécurité, quand l'application stricte est impossible, avec validation, justification, mesures compensatoires et date d'expiration.

**Principe.** Les exceptions existent toujours (système legacy inpatchable, contrainte métier). Le danger n'est pas l'exception elle-même, mais l'exception *non tracée, non limitée dans le temps, non compensée*. Une bonne gestion les recense, les justifie et les revoit.

Une demande d'exception est une information précieuse. Si dix équipes réclament la même, la règle est probablement mauvaise ou l'outil inadapté. Tenez un registre court et relisez-le chaque trimestre. Une exception qui expire doit se fermer d'elle-même, et c'est à celui qui en a besoin de redemander. Le silence joue alors en faveur de la sécurité.

⚠️ **Erreur fréquente** — L'exception « provisoire » qui dure des années sans revue. Toute exception doit avoir une échéance et un propriétaire.

🧭 **Taxonomie** — Soupape de la GRC ; étroitement liée à l'acceptation du risque (chapitre 31) et aux mesures compensatoires (chapitre 8).

🎯 **À retenir** — Une exception acceptable est une exception *connue, justifiée, compensée et datée*.


## Chapitre 36 — Audit et contrôle

**Définition.**

- **Contrôle interne** : vérifications *continues* intégrées aux processus (le « premier niveau »).
- **Audit** : évaluation *indépendante et périodique* de la conformité et de l'efficacité des contrôles (interne ou externe).

**Principe.** « Faire confiance, mais vérifier. » L'audit fournit une assurance objective que les politiques sont réellement appliquées et efficaces. Il produit des constats, des écarts (gaps) et des plans d'action. Les **trois lignes de défense** : opérationnels (1), fonctions risque/conformité (2), audit interne (3).

Préparer un audit en fabriquant des documents la semaine précédente ne trompe que l'entreprise elle-même. L'auditeur le plus utile est celui à qui l'on montre les problèmes. Un écart reconnu, accompagné d'un responsable et d'une date, est beaucoup mieux reçu qu'une perfection suspecte. Demandez-lui aussi ce qu'il voit ailleurs, dans la limite de la confidentialité : il connaît des solutions que vous n'avez pas essayées.

🧭 **Taxonomie** — Contrôle *détectif* au niveau organisationnel ; pilier de la conformité (ISO 27001, SOC 2…).

🎯 **À retenir** — Sans audit, on ne sait pas si la sécurité documentée existe vraiment. L'audit transforme la croyance en preuve.


## Chapitre 37 — Sensibilisation

**Définition.** Programme visant à élever le niveau de vigilance et de compétence des utilisateurs face aux menaces (phishing, mots de passe, ingénierie sociale, manipulation de données).

**Principe.** L'humain est à la fois la cible privilégiée (phishing, social engineering — Partie 9) et un capteur précieux (un employé formé *signale* une attaque). La sensibilisation transforme le « maillon faible » en première ligne de détection. Formes : formations, simulations de phishing, communication régulière, culture du signalement *sans punition*.

La formation annuelle d'une heure est oubliée avant la fin du mois. Une histoire réelle de trois minutes, racontée en réunion d'équipe par la personne qui a failli se tromper, reste en mémoire. Mesurez le délai avant le premier signalement plutôt que le nombre de clics. Si quelqu'un prévient au bout de quatre minutes, l'attaque échouera, même si dix autres ont cliqué.

⚠️ **Erreur fréquente** — Punir l'utilisateur qui « clique » : il cessera de signaler, ce qui aggrave le risque. On cultive le signalement, on ne le réprime pas.

🧭 **Taxonomie** — Contrôle transversal, à la fois préventif et détectif ; indispensable contre toute la Partie 9.

🎯 **À retenir** — Un utilisateur formé est un capteur de sécurité supplémentaire. La sensibilisation est un investissement à très fort rendement.


## Chapitre 38 — Sécurité des tiers et supply chain

**Définition.** Gérer les risques introduits par les *fournisseurs, prestataires et dépendances* externes — qui ont souvent un accès ou une influence sur votre SI.

**Principe.** Votre sécurité ne vaut que celle de votre maillon le plus faible, y compris externe. Un fournisseur compromis (logiciel, infogérant, composant) devient un vecteur d'attaque (supply chain attack). Mesures : évaluation des fournisseurs, clauses contractuelles de sécurité, droit d'audit, limitation des accès, surveillance.

🔧 **Exemple concret** — Une mise à jour logicielle d'un éditeur de confiance, compromise à la source, distribue une porte dérobée à tous ses clients (cf. dependency confusion, build system compromise — Partie 10).

Tous les fournisseurs ne méritent pas la même attention. Le fleuriste et l'infogérant ne présentent pas le même risque. Classez-les en répondant à deux questions : peuvent-ils entrer chez nous ? Pouvons-nous travailler sans eux ? Les quelques noms qui posent problème sur les deux points justifient une visite, un vrai questionnaire et un plan de rupture. Les autres se contentent d'une clause.

🧭 **Taxonomie** — Risque transverse relié à la supply chain logicielle (chapitre 81, Partie 10) et à la gestion des tiers. Sujet en forte croissance.

🎯 **À retenir** — Vous héritez du risque de vos fournisseurs. La confiance contractuelle ne remplace pas la vérification.


## Chapitre 39 — Gestion de crise cyber

**Définition.** Dispositif *organisationnel* (et pas seulement technique) pour piloter une crise majeure : décision, coordination, communication, continuité, sous forte pression et incertitude.

**Composants.** Cellule de crise (rôles définis à l'avance), procédures d'escalade, moyens de communication *de secours* (hors du SI potentiellement compromis), plan de communication interne/externe/réglementaire, articulation avec le PRA/PCA. Préparée *à froid* par des exercices (tabletop, chapitre 304).

Au premier exercice, il se produit presque toujours la même chose : l'annuaire de crise se trouve sur le serveur indisponible. C'est une excellente nouvelle, car on le découvre pendant un exercice. Imprimez les numéros, choisissez un lieu et un outil de discussion indépendants, et désignez un remplaçant pour chaque rôle. Prévoyez aussi les repas et les relèves : une crise dure souvent des semaines, et la fatigue provoque des erreurs que l'attaquant n'aurait pas pu obtenir.

⚠️ **Erreur fréquente** — Improviser la crise le jour J, communiquer via les outils compromis, ou découvrir que personne ne sait qui décide. La crise se prépare *avant*.

🧭 **Taxonomie** — Niveau de pilotage au-dessus de la réponse à incident technique (Partie 11) ; relié au PRA/PCA (chapitre 267) et à la communication de crise (chapitre 268).

🎯 **À retenir** — La crise cyber se gère avec une cellule, des rôles et des canaux préparés à l'avance — jamais en improvisation.

---

> Parties 4 & 5 : Taxonomie des surfaces d'attaque · Taxonomie des vulnérabilités
>
> Rappel du fil rouge : **actif → menace → vulnérabilité → risque → attaque → impact → détection → réponse → remédiation**. La Partie 4 répond à *« par où peut-on m'attaquer ? »* (les surfaces). La Partie 5 répond à *« quelle faiblesse est exploitée ? »* (les vulnérabilités). Les attaques elles-mêmes viendront dans les parties suivantes.

[^epss5]: Empirical Security, [EPSS V5 Is Here](https://research.empiricalsecurity.com/research/epss-v5-is-here), mai 2026.
[^bod2604]: CISA, [BOD 26-04: Prioritizing Security Updates Based on Risk](https://www.cisa.gov/news-events/directives/bod-26-04-prioritizing-security-updates-based-risk), 10 juin 2026, tableau 1.

---
