---
title: Chapitre 15 — Analyser un e-mail
source: Cyber/06 Détection & réponse/Détection & SOC/Traiter les alertes de sécurité au quotidien.md
note: Traiter les alertes de sécurité au quotidien
up:
- - Traiter les alertes de sécurité au quotidien
  - ../index.md
- - Partie III — Analyser sans sandbox ni rétro-ingénierie
  - index.md
---

## Récupérer le message, pas une capture

Un message **transféré** perd ses en-têtes d'origine. Demander l'envoi **en pièce jointe** (`.eml` ou `.msg`), ou l'extraire depuis la console de messagerie.

Dans Outlook classique : ouvrir le message, *Fichier* > *Propriétés* > *En-têtes Internet*. Dans Outlook sur le web : menu *Autres actions* du message, puis afficher la source.

## Regarder dans cet ordre

![Schéma d'un e-mail piégé et de ses éléments : adresse d'expédition, objet, corps du message, lien et pièce jointe](../../../../assets/traiter-les-alertes-de-securite-au-quotidien-anatomie-email.webp)

*Les points à contrôler dans un message. Figure : NIST, Technical Note 2276, figure 1 (recadrée), https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.2276.pdf*

1. **Contexte** : l'utilisateur attendait-il ce message ?
2. **Expéditeur réel** : l'adresse, pas le nom affiché.
3. **Répondre à** : différent de l'expéditeur ?
4. **Authentification** : SPF, DKIM, DMARC.
5. **Demande** : urgence, argent, mot de passe, code, secret.
6. **Lien** : destination réelle (chapitre 17).
7. **Pièce jointe** : type réel (chapitre 16).

## Lire les en-têtes

![En-têtes d'un message fictif, annotés : expéditeur affiché, adresse de réponse différente, chemin d'envoi, puis résultats SPF, DKIM et DMARC](../../../../assets/traiter-les-alertes-de-securite-au-quotidien-entetes-email.webp)

*En-têtes annotés (message fictif). Figure : Disruptive Intelligence.*

| Champ | Ce qu'il dit | Fiabilité |
|---|---|---|
| `From` | L'adresse que voit l'utilisateur | Falsifiable |
| `Reply-To` | Où ira la réponse | Choisi par l'expéditeur |
| `Return-Path` | L'adresse d'enveloppe, contrôlée par SPF | Falsifiable, mais vérifiable |
| `Received` | Le trajet. Se lit **de bas en haut** | Seules les lignes ajoutées par **ses propres serveurs** sont sûres |
| `Authentication-Results` | Verdicts SPF, DKIM, DMARC | Fiable s'il vient de sa propre messagerie |
| `Message-ID` | L'identifiant du message | Utile pour le retrouver partout |

| Mécanisme | Question posée | `fail` signifie |
|---|---|---|
| **SPF** | Ce serveur a-t-il le droit d'envoyer pour ce domaine ? | Serveur non autorisé, ou message transféré |
| **DKIM** | Le message est-il signé et intact ? | Modifié en route, ou signature fausse |
| **DMARC** | L'un des deux correspond-il au domaine **affiché** ? | L'expéditeur visible n'est pas prouvé |

!!! warning "« Tout est en pass » ne veut pas dire « sain »"
    Un attaquant qui possède `entreprise-support.example` configure SPF, DKIM et DMARC correctement. Un compte légitime **piraté** passe aussi tous les contrôles. L'authentification prouve **d'où** vient le message, pas ses intentions.

Détail des mécanismes : [SPF, DKIM, DMARC](../../../notions/spf-dkim-dmarc.md).

## Les en-têtes propres à Microsoft 365

L'en-tête `X-Forefront-Antispam-Report` résume la décision du filtre.[^c15-hdr]

| Champ | Sens |
|---|---|
| `CIP` | IP qui a remis le message |
| `SCL` | Niveau de confiance de spam. Sert surtout à Exchange sur site : dans le cloud, il ne décide plus du classement |
| `SFV:SPM` | Classé spam par le filtre |
| `SFV:NSPM` | Classé non spam |
| `SFV:SKQ` | Sorti de quarantaine et remis à l'utilisateur |

Le champ `compauth`, dans `Authentication-Results`, donne l'authentification composite et un code de raison.

## Classer le message

| Type | Signes | Suite |
|---|---|---|
| **Publicité, spam** | Désinscription, aucune demande sensible | Classer, clore |
| **Phishing** | Lien vers une page de connexion | Chapitres 31 et 32 |
| **Malware** | Archive, document, mot de passe donné dans le texte | Chapitres 16 et 33 |
| **Arnaque au virement** | Aucun lien, aucune pièce jointe, une demande d'argent ou de changement de RIB | Prévenir la comptabilité **par téléphone** |
| **Faux support, rappel** | Un numéro à appeler | Chapitre 28 |
| **Compte légitime compromis** | Contact connu, ton inhabituel, authentification correcte | Prévenir le contact par un autre canal |

[^c15-hdr]: Microsoft, [Anti-spam message headers](https://learn.microsoft.com/en-us/defender-office-365/message-headers-eop-mdo)
