---
title: Chapitre 70 — Conduire une trajectoire Zero Trust
source: IT/10 Management & stratégie/Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité.md
note: Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité
up:
- - Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité
  - ../index.md
- - Partie XIV — Faire évoluer les pratiques de sécurité
  - index.md
---

## 70.1 Une présentation à six cent mille euros

M38. Un éditeur propose au comité de direction *« la plateforme Zero Trust complète »*, pour 600 k€ sur trois ans. Pierre Vasseur est séduit : *« Ne faire confiance à personne, c'est bien l'idée, non ? »*

Claire vous regarde. Que répondez-vous, en deux minutes ?

## 70.2 Une idée, pas un produit

Pendant longtemps, on a protégé l'entreprise comme un château. Une fois à l'intérieur, on circulait. L'approche dite **Zero Trust** retire ce privilège du lieu : être connecté au réseau interne ne donne droit à rien. Chaque demande d'accès est examinée selon l'identité, l'état de l'appareil, la ressource visée et le contexte. Le document de référence du NIST précise qu'il s'agit d'un ensemble de concepts, et non d'une architecture unique[^c70-nist].

Le nom est malheureux. On ne supprime pas la confiance : on cesse de l'accorder **par défaut**, et on la vérifie. Dit tel quel à des salariés, « zéro confiance » produit exactement l'effet que l'on imagine.

L'ANSSI a publié ses propres repères. Elle inscrit ce modèle dans la **défense en profondeur**, recommande une transformation progressive et met en garde contre l'idée d'abandonner les protections existantes. Elle conseille aussi de laisser les postes d'administration en dehors de ce modèle[^c70-anssi].

Votre réponse à Pierre : *« C'est une bonne direction. Ce n'est pas quelque chose que l'on achète une fois. Dites-moi ce que vous voulez rendre possible, et je vous dirai par où commencer. »*

## 70.3 Chaque étape doit servir à quelque chose

Une trajectoire de trois ans sans résultat avant la fin reproduit le programme de paie du chapitre 61. On découpe en étapes, et chacune porte **un résultat utile au métier** et **une condition pour continuer**.

| Étape | Ce que l'on construit | Résultat pour le métier | Condition pour passer à la suite |
|---|---|---|---|
| **1. Identités** | Une identité par personne, seconde vérification, départs traités en un jour | Neuf mots de passe de moins ; accès d'un prestataire en 5 min | 99 % enrôlés ; moins de 10 blocages légitimes par mois |
| **2. Appareils** | Savoir quels appareils se connectent, et dans quel état | Un technicien travaille depuis un hôpital comme au bureau | 95 % des appareils connus ; solution pour les autres |
| **3. Trois applications** | Accès direct et contrôlé, sans ouvrir tout le réseau | Fin du réseau privé virtuel pour 600 personnes | Aucune perte de délai pour les équipes de nuit |
| **4. Partenaires** | Accès par application, selon leur propre identité | Un hôpital allemand raccordé en une semaine | Dix partenaires, sans compte local |
| **5. Ce qui reste** | Cloisonnement des anciens systèmes | L'usine protégée d'un incident de bureau | — |

Regardez la deuxième étape : « solution pour les autres ». Cent quarante appareils ne seront jamais conformes, dont des bancs d'essai et des automates. Les ignorer mènerait à une exception générale, c'est-à-dire à rien.

Regardez aussi l'ordre. Il commence par les identités, parce que chaque étape suivante en dépend. On ne peut pas décider selon l'identité d'une personne quand on ne sait pas qui est qui.

## 70.4 Écarter les achats sans usage

Devant une offre, trois questions suffisent souvent.

**Quelle étape sert-elle ?** Si la réponse est « toutes », elle n'en sert aucune.
**Que possédons-nous déjà ?** Un relevé montre qu'HELIOMED utilise 40 % des fonctions de sécurité incluses dans ses licences actuelles.
**Qui s'en servira lundi ?** Un nom, et du temps dans sa semaine.

Sur les sept modules de la plateforme, un seul répond aux trois questions. Il coûte 48 k€ par an. L'éditeur a proposé une remise de 30 % pour les sept. Payer 420 k€ au lieu de 600 pour un besoin qui en vaut 144 reste une dépense inutile de 276 k€.

Un argument contraire existe. Une plateforme intégrée évite d'assembler des outils qui ne se parlent pas, et l'assemblage coûte cher en compétences rares. C'est vrai, et cela peut justifier un fournisseur principal. Demandez alors un prix **par étape**, avec le droit de s'arrêter.

## 70.5 Mesurer la direction

Comment savoir si l'on avance ? Les modèles de maturité donnent une note par domaine. Celui de l'agence américaine CISA distingue quatre niveaux, de *traditionnel* à *optimal*. Ils servent à se repérer. Ils servent moins bien comme objectif : viser « niveau 3 partout » conduit à dépenser là où c'est inutile.

Préférez deux questions, posées chaque trimestre.

- **Avec un compte volé ce soir, jusqu'où irait-on ?** On compte les systèmes atteignables. Au départ : 212. Après l'étape 1 : 90. Après l'étape 3 : 14.
- **Un nouveau technicien peut-il travailler dès son premier matin ?** On mesure en heures.

La première suit la protection, la seconde l'utilité. Si la première s'améliore et que la seconde se dégrade, on est en train de bâtir une forteresse.

```mermaid
flowchart TD
    A["Étape : résultat métier écrit"] --> B["Construire, sur un périmètre réel"]
    B --> C{"La condition est-elle remplie ?"}
    C -- non --> D["Corriger, ou s'arrêter là"]
    C -- oui --> E{"L'étape suivante vaut-elle<br/>encore son prix ?"}
    D --> E
    E -- oui --> F["Engager l'étape suivante"]
    E -- non --> G["S'arrêter : ce qui est fait reste utile"]
    F --> A
```


*La sortie de droite est une vraie option. Une trajectoire bien découpée vaut quelque chose à chaque arrêt.*

## 70.6 Une méthode : la phrase d'étape

Pour chaque étape, complétez : *« Quand ce sera fait, **[quelqu'un]** pourra **[faire quelque chose]**, et **[un attaquant]** ne pourra plus **[faire autre chose]**. Nous continuerons si **[condition]**. »*

Une étape dont la première moitié reste vide sera vécue comme une contrainte. Une étape dont la seconde moitié reste vide est un projet de confort, ce qui n'a rien de honteux, mais se finance ailleurs.

**Là où la méthode se retourne.** Un centre de décision unique pour tous les accès devient une cible et un point de panne : prévoyez son arrêt. Le contrôle continu des appareils et des comportements produit beaucoup de données sur les salariés, et le chapitre 50 s'applique. L'abandon du réseau protégé avant que les applications ne sachent se défendre ouvre une brèche au lieu d'en fermer une. Chez Atelier Martin, « Zero Trust » n'a jamais été prononcé. Le Wi-Fi des clients a été séparé de celui des machines, et la comptabilité a déménagé vers un service en ligne avec une clé. L'idée y est tout entière.

## 70.7 Exercice : la trajectoire d'un cabinet

Un cabinet d'architectes de 220 personnes a trois agences. Les plans, très lourds, sont sur un serveur interne. Quarante indépendants ont chacun un compte. Le réseau privé virtuel tombe souvent. La direction dispose de 90 k€ par an. Un prestataire propose de « passer en Zero Trust » en six mois.

**À produire :** trois étapes avec la phrase complète, la condition d'arrêt et une chose que vous n'achetez pas.

??? success "Corrigé"

    1. « Quand ce sera fait, un **indépendant** pourra accéder aux seuls plans de son chantier en un jour, et un **ancien indépendant** ne pourra plus y revenir. Nous continuerons si les 40 comptes ont un responsable et une date de fin. »
    2. « Un **architecte** pourra ouvrir un plan depuis un chantier sans réseau privé virtuel, et **un appareil inconnu** ne pourra plus le télécharger. Nous continuerons si l'ouverture prend moins de 30 secondes. »
    3. « Une **agence** pourra travailler si le siège est en panne, et **un rançongiciel** ne pourra plus atteindre les trois sites à la fois. »

    *Arrêt :* si la deuxième étape échoue sur la durée d'ouverture des plans, on garde un accès réseau amélioré. Les fichiers très lourds imposent leur loi.

    *Non acheté :* l'analyse de comportement des utilisateurs. Personne n'aurait le temps de lire ses alertes.

    Commencer par la troisième étape est défendable si les sauvegardes sont mauvaises. Il faut alors le dire : ce n'est plus la même trajectoire.

    **Erreur fréquente.** Trois étapes qui portent des noms d'outils.

## 70.8 À retenir

Zero Trust désigne une direction : la position sur le réseau ne donne aucun droit. On commence par les identités. Chaque étape a un résultat pour le métier, un effet sur l'attaquant et une condition pour continuer. On vérifie ce que l'on possède avant d'acheter. Deux mesures suffisent : jusqu'où va un compte volé, et combien de temps attend un nouveau venu.

**Question de transfert.** Avec votre compte habituel, combien de systèmes pourriez-vous atteindre ce soir sans rien demander ?

**Pour continuer.** Chapitre 26 pour la trajectoire d'architecture, chapitre 35 pour les étapes utiles, chapitre 73 pour le cloud. Côté technique, [Architecture des systèmes d'information](../../../infrastructure/architecture-des-systemes-d-information/index.md).

**Bibliographie commentée.** *Référence :* NIST SP 800-207, 2020, clair et bref. *Guide officiel :* ANSSI, *Modèle Zero Trust – Les fondamentaux*, juin 2025. *Modèle de maturité :* CISA, *Zero Trust Maturity Model*, version 2.0, 2023. *Récit d'origine :* R. Ward et B. Beyer, « BeyondCorp: A New Approach to Enterprise Security », *;login:*, 2014, chez Google, dont les moyens ne sont pas les vôtres.

[^c70-nist]: S. Rose, O. Borchert, S. Mitchell et S. Connelly, [*Zero Trust Architecture*, NIST SP 800-207](https://doi.org/10.6028/NIST.SP.800-207), août 2020.
[^c70-anssi]: ANSSI, [*Modèle Zero Trust – Les fondamentaux*](https://cyber.gouv.fr/sites/default/files/document/anssi-fondamentaux-zero-trust-v1.0.pdf), juin 2025, et [avis scientifique et technique sur le modèle Zero Trust](https://cyber.gouv.fr/sites/default/files/2021/04/anssi-avis_scientifiques_et_techniques-modele_zero_trust.pdf), avril 2021.

---
