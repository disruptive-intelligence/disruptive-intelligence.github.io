---
title: Chapitre 1 — Le travail quotidien sur les alertes
source: Cyber/06 Détection & réponse/Détection & SOC/Traiter les alertes de sécurité au quotidien.md
note: Traiter les alertes de sécurité au quotidien
up:
- - Traiter les alertes de sécurité au quotidien
  - ../index.md
- - Partie I — Comprendre l'alerte
  - index.md
---

## Ce qu'on attend de l'analyste

Une alerte n'est pas un incident. C'est une **question** posée par un outil : « j'ai vu ceci, est-ce normal ? ». Le travail consiste à y répondre, avec des preuves, en un temps raisonnable.

Pour chaque alerte, il faut produire quatre choses :

1. **un verdict** : menace réelle, activité légitime, erreur de l'outil, ou indéterminé ;
2. **une portée** : une machine, un compte, plusieurs, tout le parc ;
3. **une action** : rien, nettoyer, isoler, réinitialiser un compte, escalader ;
4. **une trace** : un ticket qu'un collègue comprend sans poser de question.

## D'où viennent les intrusions

Les cas de ce cours ne sont pas choisis au hasard. Ils suivent ce que l'on observe réellement en entrée d'intrusion.

![Graphique en barres des techniques d'accès initial : exécution par l'utilisateur 30 %, comptes valides 20 %, copier-coller malveillant 13 %, hameçonnage 11 %, téléchargement à la visite d'un site 6 %, exploitation d'une application exposée 5 %, autres 1 %](../../../../assets/traiter-les-alertes-de-securite-au-quotidien-acces-initiaux.webp)

*Techniques d'accès initial dans les notifications de Microsoft Defender Experts, juillet 2025 à juin 2026. Les valeurs publiées totalisent 86 %. Figure : Disruptive Intelligence, données Microsoft.[^c1-mddr]*

Trois lectures utiles au quotidien :

- **L'utilisateur exécute quelque chose** dans près d'un cas sur trois : fausse mise à jour, faux logiciel, pièce jointe. D'où les chapitres 14, 16, 20 et 23.
- **Un compte valide** suffit dans un cas sur cinq : aucun malware à trouver, l'alerte vient de l'identité. D'où la partie VI.
- **Le copier-coller malveillant** (ClickFix) mène à un malware dans 96,3 % des cas.[^c1-mddr] D'où le chapitre 26.

## Les deux erreurs opposées

| Erreur | Ce qu'on entend | Conséquence |
|---|---|---|
| **Clore trop vite** | « L'antivirus l'a bloqué, c'est réglé. » | Le fichier est bloqué, mais ce qui l'a déposé tourne toujours. |
| **Dramatiser** | « On isole tout et on réinstalle. » | Preuves détruites, utilisateurs bloqués, équipe épuisée. |

La méthode de la partie II sert à tenir entre les deux.

[^c1-mddr]: Microsoft, [Microsoft Digital Defense Report 2026](https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/msc/documents/presentations/CSR/Microsoft-Digital-Defense-Report-2026-v1.1.pdf), p. 44 et suivantes
