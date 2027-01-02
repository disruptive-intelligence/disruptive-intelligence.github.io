---
title: Partie VII — Tenir pendant la crise
source: Cyber/08 Gouvernance & résilience/Résilience/Résilience au rançongiciel.md
note: Résilience au rançongiciel
up:
- - Résilience au rançongiciel
  - index.md
---

## Chapitre 28 — Travailler sans informatique

La reprise prend des jours. Pendant ce temps, l'activité vitale continue, ou l'entreprise s'arrête. Cette partie-là ne relève pas de la technique, et c'est pourtant celle qui sauve.

### 28.1 Le mode dégradé se fabrique

On croit volontiers que les gens se débrouilleront. Ils le feront, avec un courage admirable et des résultats inégaux, si rien n'est prêt. Au HSE irlandais, les soignants sont repassés au papier du jour au lendemain, puis il a fallu ressaisir dans les logiciels tout ce qui avait été écrit à la main pendant l'arrêt.

Un mode dégradé se compose de quatre objets simples. Un **formulaire** papier, imprimé en quantité. Une **donnée de départ** : la liste des clients, des tournées, des patients attendus, extraite automatiquement et imprimée ou déposée sur un support autonome. Une **règle de décision** pour ce que l'on ne peut plus vérifier. Une **méthode de rattrapage**, qui dit comment les feuilles seront ressaisies.

Le deuxième est le plus négligé et le plus utile. Une extraction quotidienne d'un planning, envoyée sur un ordinateur portable hors du domaine, coûte une demi-journée de travail et permet de tenir une semaine.

### 28.2 Les seuils

Tout mode dégradé a une durée de vie. Le papier fonctionne trois jours, puis les piles s'entassent. Le stock tampon s'épuise le cinquième. La trésorerie souffre au bout de trois semaines, quand les factures ne partent plus. On écrit ces seuils pour chaque activité vitale : ils disent à la cellule de crise quelles décisions l'attendent, et à quel moment.

### 28.3 Communiquer sans messagerie

Si la messagerie est touchée, ou si l'on craint que l'attaquant la lise, il faut un autre canal. On le choisit avant : une messagerie chiffrée sur téléphones, avec des groupes déjà créés, ou un second service hébergé, sous un autre nom de domaine. On imprime les numéros de téléphone. L'annuaire des employés est généralement hébergé sur l'intranet.

À la British Library, la première réunion de crise s'est tenue par un appel vidéo sur WhatsApp, faute de courriel.[^bl28] Ce n'est ni glorieux ni honteux. C'est ce qui arrive quand le canal de secours n'est pas désigné.

### 28.4 La production industrielle

Un atelier peut souvent tourner sans l'informatique de gestion, à condition que les deux mondes soient séparés. On identifie ce que l'usine demande chaque jour au réseau de bureau : ordres de fabrication, étiquettes, recettes, heure, authentification. Pour chacun, on prévoit de quoi tenir. Une règle de sécurité domine toutes les autres : si l'on perd la vue ou la maîtrise d'un procédé dangereux, on l'arrête proprement, selon une procédure que les opérateurs ont répétée.

[^bl28]: British Library, [rapport cité au chapitre 1](https://cdn.sanity.io/files/v5dwkion/production/99206a2d1e9f07b35712b78f7d75fbb09560c08d.pdf), section 1.

---


## Chapitre 29 — Les quarante-huit premières heures, côté reprise

Le cours [Réponse à incident](../../detection/reponse-a-incident/index.md) décrit la conduite générale d'une crise. On se place ici à la table de la personne chargée de la reprise, qui n'enquête pas et ne parle pas à la presse. Son travail consiste à préparer la suite pendant que les autres éteignent.

### 29.1 Première heure : protéger ce qui reste

Trois choses se sauvent dans les premières minutes ou se perdent. La **sauvegarde**, que l'on isole immédiatement. Un **contrôleur de domaine** encore sain, que l'on débranche. Les **hôtes de virtualisation** non atteints, que l'on coupe du réseau sans les éteindre.

On suspend aussi toutes les tâches automatiques qui pourraient aggraver la situation : réplications entre sites, rotation des sauvegardes, expiration des anciennes copies.

### 29.2 Première journée : faire l'inventaire du possible

Avant de promettre une date, on répond à cinq questions, par des vérifications et non par des souvenirs :

1. Quelles copies existent encore, et de quand datent-elles ?
2. Ont-elles été ouvertes et lues, **hors du réseau** ?
3. Avons-nous leur clé de chiffrement ?
4. De quel matériel disposons-nous, compte tenu de ce que l'enquête retient ?
5. Qui est disponible, et pour combien de nuits ?

Le résultat tient sur une page, avec trois colonnes : confirmé, perdu, inconnu. On la met à jour toutes les six heures. La direction la lira davantage que n'importe quel rapport.

### 29.3 Deuxième jour : choisir le scénario

La direction arbitre entre les trois ambitions du chapitre 5, sur la base d'une estimation de durée et de risque pour chacune. On lui présente des conséquences, sans jargon. « En cinq jours, la collecte et le laboratoire repartent sur un réseau provisoire, avec un risque réel de rechute. En douze jours, ils repartent sur un système assaini. Pendant la différence, les procédures papier tiennent, au prix de 40 000 euros par jour. »

### 29.4 Deux équipes, deux rythmes

L'équipe d'enquête veut conserver, l'équipe de reprise veut effacer. Ce conflit est normal et se règle par une convention : aucun système n'est réinstallé avant qu'une copie de son disque ait été faite, sauf décision écrite. Pour les hyperviseurs et les serveurs critiques, on copie d'abord les journaux et la configuration, ce qui prend quelques minutes et suffit souvent.

On organise les tours de garde dès le premier soir. L'expérience est constante : l'équipe qui a travaillé trente heures d'affilée commet, à la trente et unième, l'erreur qui coûtera deux jours.

> **Fil rouge, épisode 12**
>
> À 9 heures, Soline remet sa page. Confirmé : annuaire intact, sauvegardes du 13 novembre lues et vérifiées, supervision des cuves en service. Perdu : 226 machines virtuelles et neuf hôtes. Inconnu : les postes de travail, l'étendue du vol de données.
>
> La directrice générale pose une seule question : « Le lait ? » Les camions roulent, le laboratoire travaille avec ses fiches, 900 000 litres seront collectés aujourd'hui. Elle répond : « Alors prenez le temps de faire ça bien. » C'est le scénario 2.

---


## Chapitre 30 — Payer ou ne pas payer

La question arrive toujours, même dans les organisations qui avaient juré le contraire. On la traite mieux si on l'a discutée avant, à froid, en conseil d'administration.

### 30.1 Ce que l'on achète

Une rançon achète deux promesses, faites par des criminels. La première est une **clé**. Elle arrive généralement, et l'on a vu avec le HSE ce qu'elle vaut : une clé qui fonctionnait, fournie gratuitement, et 130 jours de travail. Le déchiffrement est lent, laisse des fichiers abîmés et ne retire aucune porte dérobée. Il faut reconstruire de toute façon.

La seconde est le **silence**, c'est-à-dire l'effacement des données volées. Rien ne permet de le vérifier. La fuite, en octobre 2026, des conversations internes du groupe Silent Ransom a révélé des noms de victimes et des montants présumés de règlement, y compris pour des incidents jamais rendus publics.[^cov30] Au troisième trimestre 2026, près de 80 % des affaires de vol de données sans chiffrement suivies par Coveware se sont conclues sans paiement.

### 30.2 Ce que l'on risque

Payer finance l'attaque suivante. Cela peut aussi enfreindre des sanctions internationales, si le groupe ou ses membres y figurent, ce que l'on ignore parfois. Et cela signale une entreprise qui paie.

L'ANSSI recommande de ne pas payer. En France, aucune loi générale ne l'interdit à une entreprise. Le Royaume-Uni s'apprête à le faire pour le secteur public et les infrastructures critiques : le gouvernement a annoncé en décembre 2026 que l'interdiction figurerait dans son projet de loi sur la sécurité nationale, avec une obligation de déclaration pour les moyennes et grandes entreprises.[^uk30] Le texte n'est pas encore adopté.

### 30.3 Le cas où l'on hésite

Certaines organisations paient parce qu'elles n'ont plus rien : aucune sauvegarde, une activité qui protège des vies, une trésorerie de quinze jours. Il serait indécent de leur faire la leçon. Ce cours existe pour que l'on ne se trouve jamais dans cette position. Si la question se pose malgré tout, elle est tranchée par la direction, avec un avocat, l'assureur et la police, jamais par l'informatique et jamais dans l'urgence de la première nuit.

[^cov30]: Coveware by Veeam, [rapport du troisième trimestre 2026](https://www.veeam.com/analyst-reports/coveware-q3-2026-economics-cyber-extortion_wp.pdf), article 2.
[^uk30]: LexisNexis, [*Cabinet Office outlines ransomware payment ban and mandatory reporting plans*](https://www.lexisnexis.co.uk/legal/news/cabinet-office-outlines-ransomware-payment-ban-mandatory-reporting-plans), 3 décembre 2026.

---


## Chapitre 31 — Droit, assurance, partenaires

### 31.1 Les délais qui courent

Certaines horloges démarrent le premier matin. Le détail figure dans [Gouvernance, risques et conformité (GRC)](../gouvernance-risques-et-conformite-grc/index.md) et dans [Réponse à incident](../../detection/reponse-a-incident/index.md). On retient ici celles qui gênent la reprise si on les oublie.

| Délai | Quoi | Auprès de qui |
|---|---|---|
| **24 heures**, puis 72 heures, puis un mois | Incident important, pour les entités soumises à NIS 2 et à la loi Résilience | ANSSI |
| **72 heures** | Violation de données personnelles, si elle présente un risque pour les personnes | CNIL |
| **72 heures** | Dépôt de plainte d'une entreprise ou d'un professionnel assuré, condition de l'indemnisation | Police, gendarmerie |
| Celui du contrat | Déclaration de sinistre | Assureur |

La troisième ligne est propre à la France. Depuis avril 2023, l'article L. 12-10-1 du code des assurances subordonne l'indemnisation d'une cyberattaque à une plainte déposée au plus tard soixante-douze heures après que la victime en a eu connaissance. La règle vise les personnes morales et les professionnels, pas les particuliers. Une pré-plainte ne suffit pas.[^lopmi]

La loi Résilience a été publiée le 24 décembre 2026 et ses décrets sont attendus en 2027. Elle transpose la directive NIS 2, qui cite explicitement la continuité des activités, la gestion des sauvegardes, la reprise et la gestion de crise parmi les mesures obligatoires.[^nis] Le règlement européen DORA va plus loin pour le secteur financier : les systèmes qui servent à restaurer doivent être **physiquement et logiquement séparés** des systèmes d'origine.[^dora] C'est la définition d'un environnement de reprise isolé, inscrite dans le droit.

### 31.2 L'assurance

Un contrat se lit avant l'incident, et en entier. On y cherche la liste des prestataires imposés, car les frais d'un autre peuvent ne pas être remboursés. On vérifie les conditions de sécurité que l'on a déclaré respecter : une double authentification cochée « oui » dans un questionnaire et absente sur un seul serveur a déjà servi de motif de refus. On regarde enfin la durée d'interruption couverte et la franchise.

L'assureur demande des preuves. On tient dès la première heure un registre des dépenses, des heures travaillées et des pertes d'activité.

### 31.3 Les partenaires

Une entreprise attaquée est une menace pour ses voisins. Les clients et les fournisseurs coupent les liaisons, ce qui est sage, et demandent des garanties avant de les rétablir. On prépare un document d'une page : ce qui s'est passé, ce qui a été fait, ce qui est vérifié, qui contacter. Une attestation d'un prestataire extérieur accélère les choses.

Le mouvement se fait aussi en sens inverse. Quel fournisseur, s'il s'arrêtait un mois, vous arrêterait ? L'affaire Jaguar Land Rover a montré la fragilité d'une chaîne entière. Un second fournisseur identifié, même plus cher, fait partie du plan de reprise.

[^lopmi]: Loi n° 2023-22 du 24 janvier 2023, article 5. Voir l'analyse de [Dalloz Actualité](https://www.dalloz-actualite.fr/flash/l-assurance-des-risques-de-cyberattaques-fait-son-entree-dans-code-des-assurances).
[^nis]: [Directive (UE) 2022/2555](https://eur-lex.europa.eu/eli/dir/2022/2555/oj), article 21, paragraphe 2, point c.
[^dora]: [Règlement (UE) 2022/2554](https://eur-lex.europa.eu/eli/reg/2022/2554/oj), article 12, paragraphe 3.

---


## Chapitre 32 — Les personnes

Une reprise est un effort physique et moral. Les récits publics le mentionnent tous, généralement à la dernière page.

### 32.1 Ce qui épuise

La durée, d'abord. Une équipe informatique tient une semaine sur l'adrénaline. La reconstruction en demande six ou dix. Le sentiment de culpabilité, ensuite, chez ceux qui avaient signalé le problème comme chez ceux qui ne l'avaient pas vu. La pression, enfin : tout le monde attend, chacun passe la tête par la porte pour demander « c'est pour quand ? ».

La British Library a inscrit le bien-être des équipes parmi ses seize leçons.[^bl32] Une cyberattaque bouleverse les personnes dont les données sont volées et celles dont le travail s'arrête.

### 32.2 Ce qui aide

On nomme une personne chargée de la **logistique** : repas, transport, hôtel, relève, garde d'enfants. Elle vaut deux ingénieurs. On place quelqu'un **devant la porte** de l'équipe technique, pour recevoir toutes les questions et rendre compte à heures fixes. On interdit les nuits consécutives. On autorise, puis on impose, le repos.

On dit aussi très tôt que l'on cherchera des causes, et non des coupables. Une administratrice qui craint pour son poste cachera l'erreur qui expliquerait tout.

### 32.3 Les dépendances humaines

Dans la plupart des organisations, une ou deux personnes connaissent seules un système vital. On les repère en se demandant qui l'on appellerait en premier, puis en imaginant que cette personne est en vacances à l'étranger. Le remède n'est pas de lui demander d'écrire un document, ce qu'elle n'aura jamais le temps de faire. On la fait accompagner par un collègue lors du prochain exercice, pendant qu'elle se tait et le regarde faire.

> **Fil rouge, épisode 13**
>
> Le huitième jour, à 15 heures, Soline trouve l'un de ses administrateurs endormi, la tête sur un clavier, avec trois cents lignes de la lettre « m » à l'écran. Elle l'envoie dormir quarante-huit heures. Le planning glisse d'un jour.
>
> Le palier vital est revenu le quatrième jour, le progiciel le neuvième, l'ensemble le dix-neuvième. Le plan d'avant annonçait vingt-quatre heures. L'estimation d'avril disait dix-sept à vingt-cinq jours, à condition que les sauvegardes survivent.
>
> Elles ont survécu. Pas un litre n'a été jeté.

[^bl32]: British Library, [rapport cité au chapitre 1](https://cdn.sanity.io/files/v5dwkion/production/99206a2d1e9f07b35712b78f7d75fbb09560c08d.pdf), section 6.

---
