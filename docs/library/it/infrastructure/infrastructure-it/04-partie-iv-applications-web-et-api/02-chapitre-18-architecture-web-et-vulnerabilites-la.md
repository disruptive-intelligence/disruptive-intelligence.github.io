---
title: 'Chapitre 18 — Architecture web et vulnérabilités : la vue d''ensemble'
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Infrastructure IT.md
note: Infrastructure IT
up:
- - Infrastructure IT
  - ../index.md
- - Partie IV — Applications, web et API
  - index.md
---

*Vue d'ensemble — le cours Sécurité applicative (AppSec) de la bibliothèque traite chaque vulnérabilité en profondeur.*

L'architecture **3 tiers** : frontend (navigateur — HTML, CSS, JavaScript), backend (serveur applicatif — logique métier), base de données (stockage persistant). Les langages et frameworks : PHP (Laravel, Symfony, WordPress), Python (Django, Flask, FastAPI), Java (Spring Boot), Node.js (Express, Next.js), .NET/C# (ASP.NET Core), Go (Gin, Fiber), Ruby (Rails).

Sessions et cookies : HTTP est stateless → le serveur crée une session et envoie un cookie (Set-Cookie: session_id=abc123). Le navigateur renvoie ce cookie à chaque requête. Les flags de sécurité : **Secure** (cookie transmis uniquement en HTTPS), **HttpOnly** (cookie inaccessible au JavaScript → protection XSS), **SameSite** (strict/lax/none → protection CSRF).

LIGNE:**OWASP Top 10** — la référence, dans son édition 2025 :[^top10] A01 Broken Access Control (accès à ce qui ne nous appartient pas, SSRF compris → vérification systématique des droits), A02 Security Misconfiguration (réglages par défaut, mode debug actif → durcissement), A03 Software Supply Chain Failures (dépendances vulnérables ou piégées, chaîne de construction → inventaire et contrôle des composants), A04 Cryptographic Failures (données mal protégées → TLS partout, chiffrement au repos), A05 Injection (SQL, commandes, LDAP, XSS → requêtes paramétrées, encodage), A06 Insecure Design (failles de conception → threat modeling), A07 Authentication Failures (connexion et sessions faibles → MFA, limitation des essais), A08 Software or Data Integrity Failures (données ou mises à jour acceptées sans vérification → signatures), A09 Security Logging and Alerting Failures (journaux absents ou sans alerte → journalisation de sécurité), A10 Mishandling of Exceptional Conditions (erreurs mal traitées, qui laissent passer au lieu de refuser → échec sûr). Beaucoup de documents citent encore la liste de 2021, dont les numéros sont différents : indiquez toujours l'année. (IDOR, privesc → vérification d'autorisation systématique), A02 Cryptographic Failures (données non chiffrées → TLS partout, chiffrement au repos), A03 Injection (SQL, OS, LDAP → requêtes paramétrées), A04 Insecure Design (failles de conception → threat modeling), A05 Security Misconfiguration (config par défaut, debug activé → hardening), A06 Vulnerable Components (dépendances avec CVE → SCA), A07 Auth & Identification Failures (auth faible → MFA, rate limiting), A08 Software & Data Integrity (désérialisation, supply chain → vérification d'intégrité), A09 Logging & Monitoring Failures (pas de logs → logging de sécurité), A10 SSRF (requêtes serveur vers cible contrôlée → whitelist d'URLs).

## Ce que l'infrastructure peut faire pour l'application

Quand une application contient une faille, l'équipe qui gère les serveurs se sent parfois impuissante. Elle peut pourtant changer beaucoup de choses. Un compte de service sans privilèges, un dossier web en lecture seule, une base qui n'accepte que le serveur d'application et une sortie réseau limitée transforment une prise de contrôle en incident local.

La sortie réseau est la plus négligée. On filtre soigneusement ce qui entre et on laisse le serveur appeler n'importe quelle adresse. Or la plupart des attaques ont besoin que le serveur vienne chercher la suite du programme. Un serveur web qui n'a le droit de contacter que sa base, son service de paiement et son dépôt de mises à jour prive l'attaquant de cette étape, et produit une alerte très claire quand il essaie.

## Le cas des services de métadonnées

Dans le cloud, une machine peut interroger une adresse locale spéciale pour connaître sa configuration et obtenir des identifiants temporaires. Si l'application va chercher une adresse fournie par l'utilisateur sans contrôle, un attaquant peut lui faire lire cette adresse spéciale et récupérer ces identifiants. Une faille web devient alors un accès au compte cloud.

L'application doit contrôler les adresses qu'elle appelle. Mais l'infrastructure ajoute une seconde protection : imposer la version récente du service, qui demande d'abord un jeton que ce type de faille permet rarement d'obtenir, et donner à la machine un rôle très limité. On retrouve ici l'idée centrale du cours : on ne parie pas sur une seule barrière.

## Les composants que personne n'a choisis

Un site WordPress apporte ses extensions, qui apportent leurs bibliothèques. Un logiciel métier installe son propre serveur web, dans une version vieille de six ans. L'outil de mise à jour du système ne voit rien de tout cela, puisqu'il ne gère que ce qu'il a installé. L'inventaire doit donc descendre jusqu'aux applications, et chaque application doit avoir une personne qui reçoit les annonces de sécurité de son éditeur.

[^top10]: OWASP, [Top 10:2025](https://owasp.org/Top10/2025/).

---
