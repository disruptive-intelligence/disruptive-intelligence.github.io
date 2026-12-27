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

## 34.1 Les photos (EXIF)

- Une photo peut contenir les **coordonnées GPS** de prise de vue, la date, l'heure et le modèle d'appareil.
- **Les réseaux sociaux** (Facebook, Instagram, X) les retirent de l'image publiée, mais **eux** les ont reçues.
- **Conservées** : email, partage de fichier, WhatsApp en mode « document ».
- **Les enlever à l'envoi** :
    - iPhone : dans la feuille de partage, **Options** > désactiver **Position** ;
    - Android (Google Photos) : Paramètres > Partage > **Supprimer la position géographique** ;
    - à la source : retirer la localisation à l'appareil photo.
- Une photo **sans** métadonnées peut quand même être localisée par ce qu'on y voit : voir le cours *OSINT*.

## 34.2 Les documents

- **Word, Excel, PowerPoint** : auteur, organisation, commentaires, **modifications suivies**, feuilles et lignes masquées.
    - Fichier > Informations > Vérifier la présence de problèmes > **Inspecter le document**.
- **PDF** : auteur, logiciel, annotations, calques, texte caché.
- **Windows** : clic droit > Propriétés > Détails > *Supprimer les propriétés et informations personnelles*.
- **Mac** : Aperçu > Outils > Afficher l'inspecteur permet de **voir** les métadonnées et de retirer la position GPS d'une photo.

## 34.3 Le faux caviardage

- Un **rectangle noir posé sur le texte** ne supprime rien : le texte se copie-colle dessous.
- **La bonne méthode** : supprimer ou remplacer le texte dans l'original, puis réexporter, ou utiliser l'outil de **biffure** d'un logiciel PDF.
- **Le test** : ouvrir le PDF final, tout sélectionner (Ctrl+A), copier, coller dans un éditeur de texte. Si le nom apparaît, il est encore là.

## 34.4 Le contexte

- Une photo d'intérieur montre le niveau de vie, les équipements, l'agencement.
- Une capture montre les applications, l'heure, l'opérateur, les notifications.
- Un **nom de fichier** parle aussi : `CV_Lina_v7_pour_concurrent.pdf`.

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
