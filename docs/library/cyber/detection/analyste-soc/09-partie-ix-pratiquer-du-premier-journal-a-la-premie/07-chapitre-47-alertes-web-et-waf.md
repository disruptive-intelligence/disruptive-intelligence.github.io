---
title: Chapitre 47 — Alertes web et WAF
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - 'Partie IX — Pratiquer : du premier journal à la première règle'
  - index.md
---

*Un site exposé reçoit des attaques toute la journée, tous les jours, depuis le monde entier. Les signaler toutes n'a aucun intérêt. Le travail consiste à trouver celle qui a marché.*

## 47.1 Ce que dit une alerte de WAF

Le **WAF** lit les requêtes avant l'application. Beaucoup utilisent les règles **OWASP CRS**, qui fonctionnent par **score** : chaque signe ajoute des points, et la requête est bloquée à partir d'un seuil, 5 par défaut[^s47-crs]. Une seule bizarrerie ne bloque donc rien ; c'est l'accumulation qui compte. Le numéro de la règle indique la famille d'attaque :

| Règle CRS | Famille |
|---|---|
| **913xxx** | Outil de balayage |
| **930xxx** | Accès à des fichiers (`../`) |
| **932xxx** | Exécution de commande |
| **933xxx** | Injection PHP |
| **941xxx** | Script injecté dans une page (XSS) |
| **942xxx** | Injection SQL |
| **949110** | Le total : seuil atteint, requête bloquée |

La règle 949110 ne dit **pas** quelle attaque a eu lieu. Il faut lire les autres règles de la même requête. C'est l'erreur de lecture la plus fréquente : on voit « 949110 » dans l'alerte, on la cherche sur Internet, et l'on n'apprend rien sur ce que l'attaquant essayait de faire.

## 47.2 L'enquête en six questions

Une alerte de WAF décrit une requête. L'enquête, elle, porte sur tout ce qui l'entoure, et tient en six questions :

1. **Bloqué ou seulement signalé ?** Beaucoup de WAF tournent en mode observation.
2. **Même adresse, autres requêtes ?** Une requête bloquée en cache souvent dix qui sont passées.
3. **Que répond le serveur ?** Code et **taille** : une réponse soudain très grande est suspecte.
4. **L'application est-elle concernée ?** Une attaque WordPress sur un site Java est sans effet.
5. **Et derrière ?** Le serveur web a-t-il lancé un interpréteur ? contacté Internet ?
6. **Un fichier est-il apparu** dans le dossier du site ?

La deuxième est de loin la plus utile. Une requête bloquée est, par définition, une attaque qui n'a pas marché ; ce sont les autres, celles qui n'ont déclenché aucune alerte, qu'il faut aller chercher. Le chapitre 52 en donne une illustration complète.

Le code de réponse aide à trier, à condition de ne pas lui faire dire plus qu'il ne dit :

| Code | Lecture prudente |
|---|---|
| `200` | Répondu. Pas forcément réussi : certaines erreurs renvoient aussi 200 |
| `301`, `302` | Redirection : après une connexion, souvent une **réussite** |
| `401`, `403` | Refusé |
| `404` | Absent : en série, c'est un balayage |
| `500` | L'application a planté : l'entrée l'a peut-être atteinte |

## 47.3 Le signe le plus sûr

S'il ne fallait garder qu'une seule détection pour les serveurs web, ce serait celle-ci. Un serveur web sert des pages. Il n'a presque jamais de raison de lancer un interpréteur de commandes :

| Parent | Enfant suspect |
|---|---|
| `w3wp.exe` (IIS) | `cmd.exe`, `powershell.exe` |
| `httpd`, `apache2`, `nginx`, `php-fpm` | `sh`, `bash`, `curl`, `wget` |
| `java` (Tomcat) | `sh`, `cmd.exe` |

Quand cela arrive, la requête a non seulement traversé le WAF, mais elle a réussi à faire **exécuter** quelque chose. On ne parle plus d'une tentative. La recherche, pour un serveur IIS sous Windows :

```text
index=sysmon EventCode=1 ParentImage="*\\w3wp.exe" (Image="*\\cmd.exe" OR Image="*\\powershell.exe")
| table _time host User ParentCommandLine CommandLine
```


Certaines applications anciennes lancent réellement des scripts de cette façon. Elles sont rares, faciles à recenser une fois pour toutes, et l'exception peut être très étroite.

## 47.4 Faux positifs courants

Un WAF lit du texte sans le comprendre, et se trompe donc régulièrement. Les cas les plus courants sont :

- un rédacteur qui enregistre un article **sur** le SQL ;
- un scanner de vulnérabilités autorisé ;
- un robot de moteur de recherche ;
- une application qui envoie du contenu codé.

L'exception vise **une règle, une adresse de page, un paramètre**. Jamais une adresse IP entière, jamais toute la règle. Exclure l'adresse du bureau de la rédaction paraît raisonnable, jusqu'au jour où l'un de ses postes est infecté.

[^s47-crs]: OWASP CRS, [Anomaly Scoring](https://coreruleset.org/docs/2-how-crs-works/2-1-anomaly_scoring/).

---
