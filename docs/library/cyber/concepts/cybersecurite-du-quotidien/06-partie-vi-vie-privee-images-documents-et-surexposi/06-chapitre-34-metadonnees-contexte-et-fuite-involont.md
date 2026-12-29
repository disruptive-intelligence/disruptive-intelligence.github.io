---
title: Chapitre 34 — Métadonnées, contexte et fuite involontaire
source: Cyber/11 Concepts/Au quotidien/Cybersécurité du quotidien.md
note: Cybersécurité du quotidien
up:
- - Cybersécurité du quotidien
  - ../index.md
- - Partie VI — VIE privée, images, documents et surexposition
  - index.md
---

*Ce que le fichier dit de vous sans que vous le sachiez.*

Un fichier contient deux choses : ce que l'on voit, et ce qui l'accompagne. La seconde partie voyage sans prévenir, et elle est parfois plus instructive que la première.

## 34.1 Les photos (EXIF)

Les **EXIF** des photos : coordonnées GPS (l'endroit exact où la photo a été prise — latitude/longitude au mètre près), date et heure, modèle de l'appareil, parfois le nom du propriétaire. La plupart des réseaux sociaux (Facebook, Instagram, X) retirent les EXIF de l'image publiée, même si **eux** les ont reçues — mais l'envoi par email, par messagerie en mode « document » (WhatsApp permet d'envoyer des photos en pièce jointe/document, ce qui conserve les EXIF), ou par partage de fichier (Google Drive, WeTransfer) les conserve.

Pour les enlever à l'envoi, les deux systèmes proposent un réglage :

- iPhone : dans la feuille de partage, **Options** > désactiver **Position** ;
- Android (Google Photos) : Paramètres > Partage > **Supprimer la position géographique**.

On peut aussi traiter la question à la source, en retirant la localisation à l'appareil photo. On y perd le classement de ses souvenirs par lieu ; à chacun de voir. Et une photo **sans** métadonnées peut quand même être localisée par ce qu'on y voit : une enseigne, une montagne, la forme d'un lampadaire. Le cours *OSINT* montre comment.

## 34.2 Les documents

Les **métadonnées des documents** : un fichier Word contient le nom de l'auteur, l'organisation, la date de création, l'historique des modifications, et parfois les commentaires et les révisions « supprimées » (qui sont en réalité masquées mais toujours présentes dans le fichier). Un classeur Excel peut garder des feuilles et des lignes masquées. Un PDF peut contenir l'historique des annotations, le nom du logiciel qui l'a créé, et des calques masqués.

Le nettoyage dépend du logiciel et du système :

- **Word, Excel, PowerPoint** : Fichier > Informations > Vérifier la présence de problèmes > **Inspecter le document**.
- **Windows** : clic droit > Propriétés > Détails > *Supprimer les propriétés et informations personnelles*.
- **Mac** : Aperçu > Outils > Afficher l'inspecteur permet de **voir** les métadonnées et de retirer la position GPS d'une photo.

L'inspection de Word est la plus utile des trois. C'est elle qui trouve les modifications suivies, c'est-à-dire la phrase que l'on avait écrite avant de se raviser.

## 34.3 Le faux caviardage

Un **rectangle noir posé sur le texte** ne supprime rien : le texte est toujours dessous, et se copie-colle. Des organismes très sérieux s'y sont laissé prendre, parce que le document semble parfaitement propre à l'écran comme à l'impression.

La bonne méthode consiste à supprimer ou remplacer le texte dans l'original, puis à le réexporter, ou à utiliser l'outil de **biffure** d'un logiciel PDF, qui efface réellement le contenu.

Un test de dix secondes tranche : ouvrir le PDF final, tout sélectionner (Ctrl+A), copier, coller dans un éditeur de texte. Si le nom apparaît, il est encore là.

## 34.4 Le contexte

Même un fichier parfaitement nettoyé raconte quelque chose. Une photo d'intérieur révèle le niveau de vie, les habitudes, les équipements, l'agencement des pièces. Une capture d'écran montre les applications installées, l'heure, le réseau, et les notifications (un SMS bancaire, un message, un rappel de rendez-vous).

Le **nom du fichier** parle aussi : `CV_Lina_v7_pour_concurrent.pdf` dit exactement ce que l'on aurait préféré taire.

**Avant un envoi sensible** : inspecter, nettoyer, renommer, puis rouvrir la copie envoyée.

---

> ### 🟦 Réflexes — Fin de Partie VI
>
> **À configurer** :
> - Profils réseaux sociaux en privé par défaut, géolocalisation désactivée
> - Chaque compte utilisable par FranceConnect (impôts, Ameli, La Poste…) avec mot de passe unique et double authentification
> - France Identité si vous avez la carte d'identité au format carte bancaire
> - Mon espace santé vérifié et sécurisé
>
> **À éviter** :
> - Photocopie de carte d'identité quand un justificatif à usage unique est accepté
> - Pièce d'identité envoyée par email ou messagerie non chiffrée
> - Carte d'embarquement, badge, RIB ou ordonnance visibles sur une photo publiée
> - Rectangle noir posé sur un PDF : le texte reste dessous
> - Cliquer sur les liens des emails/SMS « impôts/Ameli/CAF/ANTS »
> - Coller des analyses ou ordonnances dans une IA grand public
>
> **À vérifier** :
> - Connexions récentes sur FranceConnect (franceconnect.gouv.fr)
> - Remboursements sur Ameli, tous les trois mois
> - Métadonnées avant l'envoi d'un document sensible
>
> **Si quelque chose arrive** :
> - Fuite chez un organisme → identifier les données touchées, puis tableau du Ch.31.3
> - Soin ou médicament inconnu sur Ameli → signaler à l'Assurance Maladie + plainte
> - Usurpation d'identité → plainte + banques + FICOBA + Banque de France (FICP, FCC) + renouvellement de la pièce
> - Phishing administratif → Signal Spam / 33700, ne jamais répondre

---
