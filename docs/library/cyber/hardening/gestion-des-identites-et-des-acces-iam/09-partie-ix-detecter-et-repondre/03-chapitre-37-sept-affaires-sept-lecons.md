---
title: Chapitre 37 — Sept affaires, sept leçons
source: Cyber/05 Hardening/Identités & accès/Gestion des identités et des accès (IAM).md
note: Gestion des identités et des accès (IAM)
up:
- - Gestion des identités et des accès (IAM)
  - ../index.md
- - Partie IX — Détecter et répondre
  - index.md
---

Lire des incidents apprend plus que lire des recommandations. En voici sept, choisis parce que chacun révèle un maillon différent.

**Okta, 2023 : le guichet passe par le support.** Des attaquants accèdent au système d'assistance du fournisseur d'identité et y récupèrent des fichiers de diagnostic envoyés par des clients. Ces fichiers contenaient des cookies de session valides.[^okta23] La leçon concerne tout le monde : un fichier de diagnostic réseau est un secret, et se nettoie avant l'envoi. Certains clients avaient d'ailleurs détecté l'anomalie avant leur fournisseur.

**Microsoft, fin 2023 : le compte de test.** Le groupe Midnight Blizzard, rattaché à la Russie, a trouvé par pulvérisation le mot de passe d'un compte de test ancien, sans second facteur. De là, une vieille application de test, dotée de droits élevés sur l'environnement de production, lui a ouvert des boîtes de messagerie de dirigeants.[^midnight] L'éditeur qui conçoit ces outils avait oublié deux objets. Rien n'est jamais « seulement un test » si un chemin mène à la production.

**Snowflake, 2024 : le mot de passe vieux de quatre ans.** Environ 165 organisations clientes d'un entrepôt de données ont été exposées. Aucune faille du service : des identifiants volés par des logiciels espions, certains en **2020**, et toujours valables, sur des comptes sans second facteur ni restriction d'adresses.[^snowflake] Trois mesures élémentaires manquaient, et une seule aurait suffi.

**Marks & Spencer, 2025 : le prestataire au téléphone.** Le distributeur britannique a décrit une usurpation d'identité élaborée passant par un tiers. La vente en ligne s'est arrêtée des semaines, et l'entreprise a estimé l'effet sur son résultat à environ 300 millions de livres.[^mands] Le support externalisé fait partie du périmètre, et ses procédures doivent être testées comme les vôtres.

**Entra ID, 2025 : la faille du guichet lui-même.** Le chercheur Dirk-jan Mollema a découvert que certains jetons internes et non documentés permettaient de se faire passer pour n'importe quel utilisateur, dans **n'importe quelle organisation** cliente. Microsoft a corrigé en quelques jours et n'a trouvé aucune trace d'exploitation.[^cve-actor] On ne pouvait rien faire pour s'en protéger, ce qui rappelle l'utilité de journaux indépendants et d'un plan pour le cas où le fournisseur serait lui-même atteint.

**Salesloft, Gainsight et Klue, 2025 et 2026 : la procuration volée.** L'histoire est racontée au chapitre 13. Des centaines d'entreprises irréprochables ont perdu des données parce qu'un fournisseur gardait leurs jetons.

**France Travail, 2024 : le droit de trop.** Des comptes de conseillers d'un partenaire sont usurpés par manipulation. Ils ouvraient bien plus de dossiers que nécessaire.[^cnil-ft-2] L'authentification renforcée aurait rendu l'entrée plus difficile. Des habilitations justes auraient, elles, réduit les dégâts **même après** l'entrée.

En relisant cette liste, on remarque ce qui n'y figure pas. Presque aucune de ces attaques n'a demandé de prouesse technique. Elles ont exploité un oubli, une confiance ou une procédure.

[^okta23]: [Okta](https://sec.okta.com/articles/harfiles/), clôture de l'enquête sur l'incident d'octobre 2023.
[^midnight]: Microsoft, [« Midnight Blizzard: guidance for responders on nation-state attack »](https://www.microsoft.com/en-us/security/blog/2024/01/25/midnight-blizzard-guidance-for-responders-on-nation-state-attack/), 25 janvier 2024.
[^snowflake]: Mandiant, [« UNC5537 targets Snowflake customer instances »](https://cloud.google.com/blog/topics/threat-intelligence/unc5537-snowflake-data-theft-extortion), juin 2024.
[^mands]: BleepingComputer, [« M&S confirms social engineering led to massive ransomware attack »](https://www.bleepingcomputer.com/news/security/mands-confirms-social-engineering-led-to-massive-ransomware-attack/), juillet 2025.
[^cve-actor]: [SecurityWeek](https://www.securityweek.com/all-microsoft-entra-tenants-were-exposed-to-silent-compromise-via-invisible-actor-tokens-researcher/), sur la faille CVE-2025-55241 découverte par Dirk-jan Mollema, septembre 2025.
[^cnil-ft-2]: CNIL, [« Violation de données : sanction de 5 millions d'euros à l'encontre de France Travail »](https://cnil.fr/fr/violation-de-donnees-sanction-5millions-france-travail), janvier 2026.

---
