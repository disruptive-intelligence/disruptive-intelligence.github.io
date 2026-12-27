---
title: Annexe I — Que faire si... (situations courantes)
source: Cyber/11 Concepts/Au quotidien/Cybersécurité du quotidien.md
note: Cybersécurité du quotidien
up:
- - Cybersécurité du quotidien
  - ../index.md
- - Annexes
  - index.md
---

*Format court : situation → gravité → actions. À consulter en cas d'incident, sans relire tout le cours.*

## J'ai cliqué sur un lien suspect mais je n'ai rien saisi

**Gravité : faible.** Un clic suffit rarement à compromettre un appareil à jour.

1. Fermer l'onglet. Ne rien saisir, ne rien télécharger, refuser les notifications.
2. Un fichier s'est téléchargé ? Le supprimer **sans l'ouvrir**.
3. Lancer une analyse antivirus par sécurité.
4. S'attendre à d'autres messages : le clic a pu montrer que votre adresse est active.

## J'ai copié-collé une commande demandée par un site

*(« je ne suis pas un robot »)*

**Gravité : critique.** C'est la technique *ClickFix* : un voleur de mots de passe est probablement installé.

1. Couper le réseau de l'ordinateur.
2. Depuis un **autre** appareil : changer l'email maître, puis tous les mots de passe enregistrés dans le navigateur, et fermer toutes les sessions.
3. Prévenir la banque, et l'employeur si l'ordinateur sert au travail.
4. Réinstaller le système : une analyse antivirus ne suffit pas à garantir le nettoyage.

## J'ai saisi mon mot de passe sur un site suspect

**Gravité : élevée.**

1. Le changer sur le vrai site.
2. Le changer partout où il était réutilisé.
3. Fermer les sessions, activer le MFA.
4. Vérifier les réglages : email de récupération, transferts, filtres.
5. Si un code a aussi été saisi : agir dans la minute, l'attaquant est peut-être déjà connecté.

## J'ai donné un code SMS à quelqu'un qui m'appelait

**Gravité : critique.** Une opération a probablement été validée à votre place.

1. Raccrocher, appeler la banque sur le vrai numéro : opposition, blocage, demande de rappel des virements.
2. Relever les opérations anormales.
3. Contester par écrit au plus vite (au plus tard 13 mois, art. L133-24 du Code monétaire et financier).
4. Porter plainte, en décrivant précisément l'appel.
5. Remboursement refusé : voir Ch.17.2 et Ch.44.3.

## J'ai donné ma carte ou mon code à un « coursier » de la banque

**Gravité : critique.**

1. Opposition immédiate.
2. **17** si la personne est encore proche, puis plainte.
3. Garder l'enveloppe, le numéro d'appel, les images de vidéosurveillance s'il y en a.

## J'ai envoyé une photo de ma CNI / passeport

**Gravité : élevée à critique** selon le destinataire.

1. Garder la preuve de l'envoi et l'identité du destinataire.
2. Destinataire frauduleux : porter plainte.
3. Demander conseil sur le renouvellement du titre.
4. Surveiller : comptes ouverts (**FICOBA**, sur impots.gouv.fr), incidents (**FICP** et **FCC**, Banque de France), courriers inconnus.
5. La prochaine fois : justificatif à usage unique (cf. Ch.31.2).

## Un organisme m'annonce une fuite de mes données

**Gravité : variable** selon les données.

1. Vérifier l'annonce sur le site officiel, sans cliquer.
2. Identifier les données touchées et appliquer le tableau du Ch.31.3.
3. Se méfier pendant des mois de tout message qui les cite.

## J'ai perdu mon téléphone

**Gravité : élevée si non préparé, faible si préparé.**

1. Verrouiller et localiser à distance depuis un autre appareil.
2. Bloquer la SIM.
3. Prévenir la banque.
4. Changer le mot de passe de l'email maître, fermer les sessions.
5. En cas de vol : plainte avec l'IMEI. Voir Ch.42.

## Je reçois une menace de sextorsion

**Gravité : forte pression, mais des solutions existent.**

1. Ne pas payer, ne plus répondre.
2. Conserver les preuves : captures, identifiant et adresse du profil. **Puis** bloquer.
3. Masquer sa liste d'amis, prévenir un proche.
4. Signaler à la plateforme et sur PHAROS ; bloquer l'image avec StopNCII (adultes) ou Take It Down (mineurs).
5. Porter plainte (THESEE ou commissariat).
6. Mineur ou jeune adulte : **3018**. Détresse : **3114** ou **15**.

## Une opération bancaire inconnue apparaît sur mon compte

**Gravité : élevée.**

1. Opposition si la carte est concernée ; opposition au prélèvement sinon.
2. Contestation écrite et demande de remboursement (art. L133-18 et L133-24 du Code monétaire et financier).
3. Carte toujours en main et utilisée en ligne : signalement sur **Perceval**.
4. Refus : réclamation, médiateur, association de consommateurs.

## Je pense être surveillé(e) par un proche

**Gravité : variable, parfois critique. NE PAS AGIR SEULE** si le contexte est violent : supprimer l'outil prévient l'agresseur.

1. Danger immédiat : **17**, **112**, **114** par SMS.
2. Violence ou crainte : **3919** (écoute, 24 h/24) ou **116 006**, depuis un appareil sûr.
3. Sinon, suivre le Ch.38.4.
4. Ne pas confronter la personne avant d'avoir mis l'essentiel en sécurité.

## J'ai mis un fichier pro / sensible dans une IA publique (ChatGPT, Gemini, etc.)

**Gravité : variable.**

1. Supprimer la conversation, le fichier et tout lien de partage. Cela limite, sans garantir l'effacement.
2. Désactiver l'utilisation des conversations pour l'entraînement.
3. Prévenir la DSI, le RSSI ou le DPO : pour des données personnelles, l'organisation peut avoir **72 heures** pour notifier la CNIL.
4. Mot de passe ou clé dans le fichier : les changer immédiatement. Voir Ch.27.

## J'ai reçu une notification MFA que je n'ai pas déclenchée

**Gravité : critique.** Quelqu'un a probablement votre mot de passe.

1. **Refuser.**
2. Changer le mot de passe du compte, depuis le site officiel.
3. Vérifier sessions et réglages.
4. Chercher l'origine : mot de passe réutilisé ? (Have I Been Pwned)

## Mon compte WhatsApp ou Signal envoie des messages sans moi

**Gravité : élevée.**

1. Ouvrir **Appareils liés** et tout déconnecter.
2. Plus d'accès : réinstaller l'application et se réenregistrer avec son numéro.
3. Activer le PIN ou la vérification en deux étapes.
4. Prévenir ses contacts par un autre canal.

## Mon SIM ne capte plus subitement et je reçois des SMS de mon opérateur

**Gravité : critique** si l'opérateur confirme un changement de SIM (*SIM swap*).

1. Appeler l'opérateur depuis un autre téléphone : bloquer la nouvelle SIM, récupérer le numéro.
2. Prévenir la banque.
3. Changer les mots de passe critiques depuis un appareil sûr.
4. Porter plainte.
5. Remplacer partout les codes par SMS par une passkey ou une application.

---

<a id="annexe-j"></a>
