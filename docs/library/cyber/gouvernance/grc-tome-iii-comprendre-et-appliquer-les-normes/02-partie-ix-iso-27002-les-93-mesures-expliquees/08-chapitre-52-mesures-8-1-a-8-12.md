---
title: Chapitre 52 — Mesures 8.1 à 8.12
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome III, Comprendre et appliquer les normes.md
note: GRC — Tome III, Comprendre et appliquer les normes
up:
- - GRC — Tome III, Comprendre et appliquer les normes
  - ../index.md
- - Partie IX — ISO 27002, les 93 mesures expliquées
  - index.md
---

postes, droits, configurations, données

On entre dans le thème technique. Ces douze premières mesures protègent ce que les gens utilisent et ce que les attaquants cherchent.

## 52.1 Les postes et les comptes puissants : 8.1 à 8.5

**8.1 Terminaux des utilisateurs.** Le but est qu'un ordinateur ou un téléphone perdu, ou infecté, ne livre pas l'entreprise. Chiffrement, verrouillage, correctifs, gestion centralisée, séparation du privé et du professionnel sur un téléphone personnel. *Preuve :* l'état du parc, et le nombre d'appareils qui accèdent à la messagerie sans être gérés. *Erreur fréquente :* ne regarder que les appareils gérés. Le problème est dans les autres.

**8.2 Droits d'accès privilégiés.** Le but est de rendre rares et visibles les comptes capables de tout casser. Comptes séparés pour l'administration, droits accordés pour une durée limitée, sessions tracées, revue fréquente. *Preuve :* la liste nominative des administrateurs, courte et justifiée. *Erreur fréquente :* lire ses courriels avec un compte d'administrateur du domaine. C'est encore l'un des chemins les plus courts vers une compromission totale.

**8.3 Restriction d'accès à l'information.** Le but est que l'application applique la règle, et pas seulement l'organigramme. Un médecin voit ses patients, pas ceux de l'étage. *Preuve :* un essai en direct avec un compte ordinaire. *Erreur fréquente :* masquer un bouton à l'écran alors que l'adresse directe du document reste ouverte.

**8.4 Accès au code source.** Le but est d'éviter le vol du code et, pire, sa modification discrète. On limite l'écriture, on impose une relecture, on trace. *Preuve :* les règles du dépôt, avec l'historique des approbations. *Erreur fréquente :* laisser un jeton de déploiement permanent connu de toute l'équipe.

**8.5 Authentification sécurisée.** Le but est de s'assurer que la personne est la bonne, avec une force adaptée à l'enjeu. Authentification multifacteur partout où c'est possible, en priorité pour l'accès distant, la messagerie et l'administration. Les méthodes qui résistent au hameçonnage, comme les clés de sécurité, sont réservées d'abord aux administrateurs. *Preuve :* le taux d'activation et la liste des exceptions. *Erreur fréquente :* protéger la porte principale et oublier un vieux protocole qui accepte encore un simple mot de passe.

## 52.2 La tenue des systèmes : 8.6 à 8.9

**8.6 Dimensionnement.** Le but est de ne pas tomber en panne par manque de place, de puissance, de licences ou de personnes. *Preuve :* des seuils d'alerte et une décision prise avant la saturation. *Erreur fréquente :* le disque des journaux qui se remplit. Selon le réglage, le système s'arrête ou cesse d'enregistrer. Les deux sont mauvais.

**8.7 Protection contre les logiciels malveillants.** Le but est d'empêcher, de détecter et de nettoyer. Un EDR ou un antivirus géré, le blocage des macros et des exécutables inconnus, et des utilisateurs avertis. *Preuve :* la couverture réelle du parc et une alerte traitée. *Erreur fréquente :* annoncer 98 % de couverture en comptant à partir de la console de l'outil. Une machine sans agent n'y apparaît pas. Il faut partir de l'inventaire.

**8.8 Vulnérabilités techniques.** Le but est de connaître ses failles et de corriger les plus dangereuses à temps. Veille, scan, priorités fondées sur l'exploitation réelle, délais, exceptions (chapitres 18 et 19). *Preuve :* trois failles critiques suivies de l'annonce à la correction. *Erreur fréquente :* un rapport de 9 000 lignes envoyé chaque lundi à une équipe de trois personnes.

**8.9 Gestion des configurations.** Le but est que chaque système soit installé selon un modèle sûr, et qu'il y reste. On définit un modèle par type de machine, on le déploie automatiquement, on détecte les écarts. *Preuve :* un modèle, et la mesure de la dérive sur dix serveurs. *Erreur fréquente :* un excellent guide de durcissement appliqué au moment de l'installation et jamais revérifié.

## 52.3 La donnée elle-même : 8.10 à 8.12

Ces trois mesures sont récentes. Elles partent d'une idée simple : la donnée que l'on n'a plus ne peut pas fuir.

**8.10 Suppression.** Le but est d'effacer ce dont on n'a plus besoin, dans les applications, les sauvegardes, chez les prestataires. *Preuve :* une purge exécutée, avec le nombre d'enregistrements. *Erreur fréquente :* supprimer dans l'application et garder la même donnée dans un entrepôt d'analyse. Le chapitre 12 traite de la durée de vie.

**8.11 Masquage.** Le but est de montrer moins quand on n'a pas besoin de tout. On masque, on remplace par un pseudonyme, on rend anonyme. Le support voit les quatre derniers chiffres, l'environnement de test reçoit des noms inventés. Un pseudonyme reste une donnée personnelle, car on peut remonter à la personne. L'anonymat suppose que plus personne ne le puisse. *Preuve :* un écran réel du support. *Erreur fréquente :* appeler « anonyme » un fichier où l'on a retiré le nom et laissé la date de naissance, le code postal et la profession.

**8.12 Prévention des fuites.** Le but est de détecter ou d'empêcher la sortie de données sensibles, par messagerie, web, clé, impression. On commence par peu de règles, en mode observation, sur les données que l'on sait reconnaître. *Preuve :* une alerte pertinente traitée avec le métier. *Erreur fréquente :* bloquer dès le premier jour, paralyser la comptabilité et devoir tout couper. L'outil suppose d'informer les salariés et, selon le cas, de consulter le comité social et économique.

> **📋 COMPLIANCE — la base de test**
>
> Un développeur corrige un bogue d'affichage. Il travaille sur une copie de la production, « parce que c'est plus réaliste ». Elle contient 40 000 dossiers, sur un portable qui part en week-end avec lui. Il n'a rien enfreint, car aucune règle n'existe. Marine ne convoque personne. Elle finance un outil qui fabrique de faux patients crédibles. Deux mois plus tard, l'équipe demande elle-même la suppression des copies. Elles prenaient trop de place.
