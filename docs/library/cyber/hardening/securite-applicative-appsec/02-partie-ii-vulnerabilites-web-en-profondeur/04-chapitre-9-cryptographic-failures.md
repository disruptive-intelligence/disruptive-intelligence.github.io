---
title: Chapitre 9 — Cryptographic Failures
source: Cyber/05 Hardening/Applications/Sécurité applicative (AppSec).md
note: Sécurité applicative (AppSec)
up:
- - Sécurité applicative (AppSec)
  - ../index.md
- - Partie II — Vulnérabilités web en profondeur
  - index.md
---

Le stockage des mots de passe : **bcrypt, scrypt, Argon2** — JAMAIS MD5/SHA1/SHA256 sans sel et sans itérations (une carte graphique teste des milliards de SHA-256 par seconde, contre très peu de calculs bcrypt ou Argon2 ; un mot de passe faible reste pourtant devinable dans tous les cas). Le **chiffrement des données** : AES-256-GCM pour le symétrique (le mode GCM fournit confidentialité + intégrité + authentification), RSA-2048+ ou ECC pour l'asymétrique. Les modes à éviter : ECB (chaque bloc est chiffré indépendamment → les patterns sont visibles).

La **gestion des clés** : rotation régulière, séparation des environnements (la clé de dev n'est pas la clé de prod), KMS (AWS KMS, HashiCorp Vault — les clés ne sont JAMAIS dans le code source). Le TLS (TLS 1.2 minimum, TLS 1.3 recommandé, cipher suites fortes, HSTS avec preload). Les erreurs courantes : secrets en clair dans le code, certificats auto-signés en production, algorithmes obsolètes (DES, RC4, MD5), sel fixe ou absent pour les mots de passe, clés privées dans les repos Git.

## Trois besoins, trois outils

Un mot de passe doit pouvoir être vérifié sans être récupéré : on le **hache** avec une fonction lente. Un numéro que le service doit relire est **chiffré** avec une clé. Un message dont on veut connaître l'origine est **signé**. Utiliser SHA-256 pour les trois mélange des problèmes différents. Avant de choisir un algorithme, écrivez donc ce que le système devra faire de la donnée.

Pour les mots de passe, laissez la bibliothèque créer le sel et choisir ses paramètres. Mesurez ensuite le temps sur votre serveur. Un calcul trop rapide aide l'attaquant ; un calcul trop lent permet de saturer la page de connexion. Lors d'une prochaine connexion réussie, l'application peut recalculer un ancien hash avec les nouveaux réglages.

## La clé est souvent le vrai point faible

Une base chiffrée et sa clé posées sur le même disque ressemblent à une porte fermée avec la clé dans la serrure. Un vol de sauvegarde donne les deux. Le service de clés réduit ce risque s'il exige un compte séparé, limite les usages et conserve un journal.

Préparez aussi le remplacement d'une clé avant l'incident. SecureHealth crée une nouvelle version, l'utilise pour les nouvelles données, rechiffre progressivement les anciennes, puis retire l'ancienne clé après vérification. Le test essentiel consiste à restaurer une sauvegarde avec les clés prévues. Une donnée très bien chiffrée que personne ne peut relire est aussi une perte.

---
