---
title: Chapitre 4 — OWASP Top 10 (2025), API Top 10, ASVS et Top 10 LLM
source: Cyber/05 Hardening/Applications/Sécurité applicative (AppSec).md
note: Sécurité applicative (AppSec)
up:
- - Sécurité applicative (AppSec)
  - ../index.md
- - Partie I — Fondations
  - index.md
---

L'**OWASP Top 10 2025** comme référentiel de base (les 10 catégories avec les changements par rapport à 2021). L'**OWASP API Security Top 10 2023** (vulnérabilités spécifiques aux APIs — BOLA/Broken Object Level Authorization, Broken Authentication, BOPLA/Broken Object Property Level Authorization, Unrestricted Resource Consumption, BFLA/Broken Function Level Authorization, Unrestricted Access to Sensitive Business Flows, SSRF, Security Misconfiguration, Improper Inventory Management, Unsafe Consumption of APIs). L'**OWASP ASVS 5.0** (Application Security Verification Standard — trois niveaux cumulatifs, du socle de base aux applications les plus sensibles — la feuille de route concrète pour atteindre un niveau de sécurité cible). L'**OWASP Top 10 for LLM Applications 2026** (prompt injection, divulgation d'informations sensibles, autonomie excessive, chaîne d'approvisionnement, empoisonnement des données et du modèle, consommation sans limite, désinformation, exposition du contexte caché, faiblesses des vecteurs, mauvais traitement des sorties).[^llm26] La numérotation de 2025 a presque entièrement changé : citez toujours l'année avec le numéro.

L'articulation : le Top 10 est le diagnostic, l'ASVS est la feuille de route, le Top 10 API est le focus pour les architectures modernes, le Top 10 LLM couvre le nouveau terrain IA.

## La liste 2025 n'est plus celle de 2021

Le contrôle des accès garde la première place et englobe maintenant la SSRF. Les mauvaises configurations arrivent en deuxième position. La troisième catégorie couvre toute la chaîne d'approvisionnement du logiciel, au-delà des bibliothèques anciennes. L'édition ajoute enfin une catégorie sur les situations exceptionnelles : erreurs mal traitées, service indisponible, réponse inattendue.[^top10]

Ce classement ne donne pas la probabilité d'une attaque contre votre application. SecureHealth peut avoir une excellente protection contre l'injection et une forte faiblesse de partage de documents, même si l'injection paraît plus connue. La liste aide à ne pas oublier un sujet ; l'architecture et les données décident des priorités.

## Passer du Top 10 à un vrai contrôle

« Être conforme à l'OWASP » reste trop vague. L'ASVS fournit des exigences que l'on peut vérifier. Choisissez une version et un niveau, puis notez pour chaque exigence : respectée, absente ou sans objet, avec une preuve. « Le code est relu » n'est pas une preuve. Un test qui essaie de lire le dossier d'une autre personne en est une.

SecureHealth ne commence pas les 350 exigences en même temps. Elle prend d'abord les accès, la connexion et les données de santé. Trois mois plus tard, elle étend le contrôle au dépôt de fichiers et aux échanges entre services. Un petit ensemble vérifié à chaque livraison vaut mieux qu'un tableau complet abandonné après l'audit.

[^llm26]: OWASP GenAI Security Project, [Top 10 for LLM Applications 2026](https://github.com/GenAI-Security-Project/GenAI-LLM-Top10), publié le 4 août 2026.
[^top10]: OWASP, [Top 10:2025](https://owasp.org/Top10/2025/).

---
