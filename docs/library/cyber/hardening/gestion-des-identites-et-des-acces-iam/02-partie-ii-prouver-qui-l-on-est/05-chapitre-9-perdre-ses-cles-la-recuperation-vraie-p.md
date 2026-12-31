---
title: 'Chapitre 9 — Perdre ses clés : la récupération, vraie porte d''entrée'
source: Cyber/05 Hardening/Identités & accès/Gestion des identités et des accès (IAM).md
note: Gestion des identités et des accès (IAM)
up:
- - Gestion des identités et des accès (IAM)
  - ../index.md
- - Partie II — Prouver qui l'on est
  - index.md
---

On passe des mois à choisir une authentification, et une demi-journée à écrire la procédure pour ceux qui ne peuvent plus s'en servir. Les attaquants l'ont remarqué.

## 9.1 Anatomie d'un appel

L'appelant se présente comme un salarié. Il connaît le nom, le poste, le matricule, le prénom du responsable, trouvés sur un réseau professionnel ou dans une fuite précédente. Il est pressé, embarrassé, sympathique. Il a changé de téléphone. Il a une présentation dans vingt minutes. L'agent du support est évalué sur sa rapidité et sur la satisfaction des appelants. Tout le pousse à aider.

Le groupe connu sous le nom de Scattered Spider a bâti sa réputation sur ce scénario, et la méthode s'est depuis répandue bien au-delà de lui. La plainte américaine citée au chapitre 1 montre la suite : une fois le compte ordinaire obtenu, les attaquants s'en servent pour atteindre les droits des administrateurs.

Il existe une version sans support. Microsoft a décrit en mai 2026 un groupe, Storm-2949, qui lance lui-même la procédure de **réinitialisation en libre-service** au nom de la victime, puis l'appelle en se faisant passer pour l'informatique et lui demande d'approuver les notifications « de vérification ». La victime approuve. L'attaquant change le mot de passe, supprime les méthodes enregistrées et inscrit la sienne.[^storm2949] Parmi les cibles figuraient des informaticiens et des dirigeants. L'intrusion a fini dans les coffres de clés et les bases de données du cloud.

## 9.2 Une procédure qui résiste à la pression

La première règle est de **ne jamais vérifier une identité avec des informations que l'on peut trouver**. Date de naissance, matricule, nom du responsable et adresse ne prouvent rien.

La deuxième est de **rappeler**, sur un numéro déjà enregistré dans le système des ressources humaines et jamais sur celui que donne l'appelant. Si le numéro vient de changer, c'est un signal, pas une difficulté administrative.

La troisième consiste à faire intervenir **une tierce personne** connue : le responsable hiérarchique, contacté par un canal interne, confirme en voyant la personne. Pour les comptes à privilèges, on exige davantage, soit une présence physique, soit deux validations. Certaines organisations utilisent désormais la vérification d'une pièce d'identité avec comparaison du visage pour les salariés à distance, une option crédible, à encadrer sur le plan des données personnelles.

La quatrième est de **ralentir volontairement** la suite. Après une réinitialisation, le compte reste sous surveillance vingt-quatre heures, ne peut ni enregistrer un second appareil ni modifier des coordonnées bancaires, et son titulaire reçoit un message sur tous ses canaux connus.

Enfin, l'agent qui refuse doit être **protégé**. S'il craint d'être réprimandé parce qu'un directeur a attendu, il cédera. Une consigne écrite, signée par la direction, qui l'autorise à dire non à n'importe qui, vaut plus qu'un logiciel.

## 9.3 Les droits du support lui-même

Un agent de premier niveau n'a pas besoin de pouvoir réinitialiser un administrateur. Séparer ces populations est une mesure gratuite et presque jamais en place. Le support dispose d'un rôle qui couvre les comptes ordinaires, et les comptes sensibles relèvent d'une petite équipe avec sa propre procédure. Toute réinitialisation d'un compte à privilèges déclenche une alerte de sécurité, même quand elle est légitime.

[^storm2949]: Microsoft, [« Storm-2949 turned a compromised identity into a cloud-wide breach »](https://www.microsoft.com/en-us/security/blog/2026/05/18/storm-2949-turned-compromised-identity-into-cloud-wide-breach/), 18 mai 2026.

---
