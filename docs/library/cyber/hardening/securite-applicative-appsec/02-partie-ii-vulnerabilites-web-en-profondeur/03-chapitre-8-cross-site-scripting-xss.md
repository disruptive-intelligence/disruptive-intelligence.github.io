---
title: Chapitre 8 — Cross-Site Scripting (XSS)
source: Cyber/05 Hardening/Applications/Sécurité applicative (AppSec).md
note: Sécurité applicative (AppSec)
up:
- - Sécurité applicative (AppSec)
  - ../index.md
- - Partie II — Vulnérabilités web en profondeur
  - index.md
---

Les 3 types : **Reflected** (dans la réponse immédiate — l'URL contient le payload, la page le reflète), **Stored** (persisté en base — le payload est stocké et exécuté à chaque affichage), **DOM-based** (manipulé côté client par JavaScript sans passer par le serveur). Le mécanisme : injection de JavaScript dans le contexte du navigateur de la victime. Les impacts : vol de cookies/session (si pas HttpOnly), keylogging, phishing, redirection, defacement, crypto-mining.

Les **contextes d'injection** (chaque contexte a ses caractères dangereux) : HTML body (`<script>alert(1)</script>` → HTML encoding), attributs HTML (`" onmouseover="alert(1)` → attribute encoding), JavaScript (`'; alert(1)//` → JS encoding), CSS (`expression()`, `url()` → CSS encoding), URL (`javascript:alert(1)` → URL encoding). L'output encoding doit être **contextuel** — un encodage HTML dans un contexte JavaScript ne protège pas.

Défense en profondeur : output encoding contextuel (la fondation) + CSP stricte avec nonces (défense en profondeur — même si un XSS passe l'encoding, la CSP bloque l'exécution du script) + HttpOnly cookies (le XSS ne peut pas voler le cookie de session) + input validation (couche supplémentaire). Détection : violations CSP loggées (Content-Security-Policy-Report-Only puis enforcement), patterns XSS dans les logs WAF.

## Le bon affichage dépend de l'endroit

Un patient écrit `Marie <3` dans un message. L'application doit afficher ces caractères, pas les supprimer. Au moment de les placer dans la page, elle transforme `<` en une forme que le navigateur comprend comme du texte. Dans du JavaScript ou une adresse, la transformation serait différente. C'est pourquoi un nettoyage unique à l'entrée ne suffit pas.

React, Django et d'autres outils réalisent souvent cette transformation automatiquement. La faille revient lorsque le développeur la désactive avec `dangerouslySetInnerHTML`, `mark_safe` ou une fonction du même genre. Pour un simple texte, laissez le mécanisme par défaut. Si l'utilisateur peut réellement écrire du HTML, utilisez une bibliothèque de nettoyage maintenue et limitez les balises.

## Même sans vol de cookie, l'attaque compte

`HttpOnly` empêche JavaScript de lire le cookie. Mais le script malveillant se trouve déjà dans la page ouverte. Il peut lire le dossier affiché ou envoyer une action que le serveur attribuera au médecin. Le cookie n'a pas été volé, et le dommage existe tout de même.

Après une découverte, l'équipe cherche donc où le contenu a été enregistré, qui a ouvert la page et quelles actions ont suivi. Elle retire le contenu, corrige l'affichage et ajoute un test avec l'exemple réel, rendu inoffensif. Changer seulement les cookies laisserait le même message frapper le prochain lecteur.

---
