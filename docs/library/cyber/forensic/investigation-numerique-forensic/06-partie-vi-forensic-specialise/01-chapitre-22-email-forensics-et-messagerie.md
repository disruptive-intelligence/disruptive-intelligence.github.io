---
title: Chapitre 22 — Email forensics et messagerie
source: Cyber/04 Forensic/Investigation numérique (forensic).md
note: Investigation numérique (forensic)
up:
- - Investigation numérique (forensic)
  - ../index.md
- - Partie VI — Forensic spécialisé
  - index.md
---

L'email reste un vecteur d'intrusion majeur (phishing, spearphishing), à côté des exploits et de l'hameçonnage par téléphone. Son examen cherche à répondre à trois questions : d'où vient vraiment le message, que contient-il, et qui d'autre l'a reçu ? Il suit toujours le même ordre :

1. **Obtenir l'original**, au format EML ou MSG. Un message transféré perd ses en-têtes.
2. **Lire les `Received` de bas en haut.** Seules les lignes ajoutées par vos propres serveurs sont sûres ; celles d'avant peuvent être inventées.
3. **Lire `Authentication-Results`** pour SPF, DKIM et DMARC, tel qu'écrit par votre passerelle.
4. **Comparer** l'expéditeur affiché, l'adresse de retour (`Return-Path`) et l'adresse de réponse (`Reply-To`).
5. **Dater le domaine** : enregistré il y a trois jours, il parle de lui-même.
6. **Extraire** la pièce jointe et les liens, sans les ouvrir (Ch.18).
7. **Chercher les autres destinataires** du même message dans toute l'organisation.

> **SPF, DKIM et DMARC valides ne veulent pas dire « légitime ».** Ils prouvent que le message vient bien du domaine affiché. Un attaquant qui a acheté un nom ressemblant passe les trois contrôles. Et un message envoyé depuis la **vraie** boîte compromise d'un partenaire les passe aussi.

**Formats et outils :**

| Format | Origine | Ouvrir avec |
|---|---|---|
| **PST / OST** | Outlook (archive, cache local) | `pffexport` (libpff), Autopsy, outils commerciaux |
| **EML / MSG** | Message isolé | Éditeur de texte pour EML, `msgconvert` ou oletools pour MSG |
| **MBOX** | Thunderbird, export Gmail | `mbox-viewer`, Python (`mailbox`) |
| **Export Purview** | Microsoft 365 | Recherche eDiscovery, avec conservation légale |

Un OST contient parfois des messages supprimés du serveur : c'est une source à ne pas négliger quand la boîte en ligne a été nettoyée. Sur des dizaines de milliers de messages, on indexe d'abord, puis on cherche par mots, dates et participants.

**Compromission de boîte (BEC).** Quand la boîte elle-même a été prise, l'enquête se déplace du message vers la configuration. On vérifie les règles de réception, les délégations, le transfert automatique et les applications autorisées. On cherche aussi les messages envoyés puis supprimés, dans le dossier *Éléments récupérables*.

**Messageries instantanées.** Elles sont devenues une source aussi importante que l'email, mais chaque application range ses données à sa façon.

| Application | Où sont les données | Difficulté |
|---|---|---|
| **Teams** | Serveur : Purview. Poste : bases IndexedDB du moteur WebView2, dans `%LOCALAPPDATA%\Packages\MSTeams_8wekyb3d8bbwe\` | Lisibles hors ligne avec un analyseur LevelDB |
| **Slack** | Serveur : export selon l'offre. Poste : IndexedDB | Messages privés soumis à conditions |
| **WhatsApp** | Mobile : `msgstore.db`. Poste : bases locales chiffrées | Acquisition du mobile (Ch.23) |
| **Signal** | Bases SQLite chiffrées, clé protégée par le système | Appareil déverrouillé requis |

Beaucoup de guides cherchent encore des bases SQLite pour Teams : le client actuel n'en utilise plus, et ses messages se lisent en clair dans IndexedDB.[^fo-teams]

## 22.1 Fil rouge — MUSIC BOX : l'email de spearphishing

> **🔬 MUSIC BOX — Épisode 19**
>
> L'email de spearphishing est retrouvé dans la boîte PST du Dr. Mallet. Headers : envoyé depuis un serveur compromis en Europe de l'Est (IP dans les Received). Domaine : `novapharma-partners.com` (typosquatting du domaine légitime `novapharma-partner.com`). SPF : pass (le domaine de typosquatting avait un SPF configuré — l'attaquant a préparé son infrastructure). Pièce jointe : `Rapport_collaboration_Q3.docx`. Analyse olevba : macro VBA obfusquée qui télécharge le RAT depuis un site WordPress compromis via certutil. SPF valide ne disait donc rien de la légitimité, seulement que l'attaquant possédait le domaine. Le document portait la marque d'Internet : Office aurait dû bloquer la macro. Le Dr. Mallet explique avoir suivi la consigne du message, « enregistrez sur le partage puis activez le contenu », ce qui a retiré cette protection. Le vecteur initial est identifié et documenté.

[^fo-teams]: [Analyse forensique du nouveau client Teams](https://ceur-ws.org/Vol-4198/paper14.pdf), actes CEUR-WS, volume 4198.

---
