---
title: Chapitre 31 — Métadonnées et nettoyage de fichiers
source: Cyber/01 CTI & renseignement/OPSEC/OPSEC & privacy.md
note: OPSEC & privacy
up:
- - OPSEC & privacy
  - ../index.md
- - Partie 6 — Communications, comptes et données
  - index.md
---

## 31.1 Métadonnées : ce que c’est

Les métadonnées sont les données qui décrivent les données. Souvent invisibles, presque toujours révélatrices. Elles s’agrègent silencieusement à chaque création de fichier, à chaque modification, à chaque transmission. Plus dangereuses parce que sous-estimées.

## 31.2 EXIF photo et métadonnées image étendues

Standard EXIF (Exchangeable Image File Format), embarqué dans la plupart des formats image (JPEG, TIFF, certains RAW) :

- **Coordonnées GPS** (latitude, longitude, altitude, parfois cap et vitesse au moment de la prise).
- **Date et heure** de prise, avec fuseau horaire.
- **Modèle d’appareil** et numéro de série de l’appareil (sur certains modèles haut de gamme, c’est un identifiant unique par appareil — un signal forensique fort).
- **Paramètres techniques** (ouverture, ISO, focale, exposition, balance des blancs).
- **Orientation** physique au moment de la prise (accéléromètre).

![Logiciel affichant latitude, longitude, altitude et heure d’une photo de chemin forestier](../../../../assets/opsec-privacy-exif-gps.webp)

*Un simple chemin en forêt, mais la photo contient la latitude, la longitude, l’altitude et l’heure. Image : Emilio Gómez Fernández, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:EXIF_Reveal_-_GPS_Info.png), [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.fr).*

**Métadonnées image étendues, souvent négligées** :

- **Profil ICC personnalisé** : si tu utilises un écran calibré ou un workflow professionnel, le profil ICC embarqué peut identifier ton matériel ou ton studio.
- **Vignettes** : mini-images embarquées dans la version finale. Si tu retouches une photo (par exemple pour caviarder un visage), la vignette peut conserver la version originale non retouchée. Plusieurs scandales journalistiques ont reposé sur cette erreur. ExifTool peut extraire les vignettes avec `exiftool -b -ThumbnailImage`.
- **XMP** (Extensible Metadata Platform) : couche métadonnées étendue, utilisée par Adobe et autres. Peut contenir auteur, copyright, historique de modifications, mots-clés ajoutés par le logiciel de gestion (Lightroom, Photo Mechanic).
- **Maker Notes** : zone propriétaire dans laquelle chaque constructeur (Canon, Nikon, Sony, Apple, Samsung) stocke des informations supplémentaires. Chez Apple, elle contient notamment l’orientation fine de l’appareil, le temps écoulé depuis son démarrage et des identifiants qui relient une photo à sa rafale ou à sa version animée.
- **CRS (Camera Raw Settings)** : pour les fichiers RAW retouchés, peut révéler la version du logiciel utilisé.

**Deux détails d’iPhone** :

- Partager une photo : dans la feuille de partage, **Options** > désactiver « Position ». À refaire à chaque envoi.
- **Live Photo** : l’image emporte 3 secondes de vidéo **et de son**. Une photo de document peut contenir une conversation.

**Ce que font les plateformes** : la plupart des réseaux sociaux et Signal retirent les EXIF à l’envoi d’une **photo**. WhatsApp et Telegram les conservent si l’image est envoyée **comme fichier**. Et la plateforme, elle, a reçu l’original.

**Cas réel** : John McAfee en 2012 — photo prise par un journaliste de *Vice* avec son iPhone, EXIF GPS intact, révèle au monde la localisation au Guatemala. Interpellé par la police guatémaltèque deux jours plus tard. Cf. Annexe 8.6.

**Cas moins connu** : plusieurs analystes d’OSINT ont géolocalisé des reportages de guerre en croisant l’angle du soleil dans la photo avec l’horodatage EXIF — sans même besoin du GPS, à condition que le téléphone n’ait pas modifié l’horloge.

## 31.3 PDF

- **Auteur**, **Producteur** (logiciel), **Créateur** (logiciel d’export), **Mots-clés**, **Sujet**.
- **Historique de révisions** : versions précédentes embarquées si non purgées.
- **Objets cachés** : commentaires invisibles, annotations, formulaires masqués.
- **XMP** (Extensible Metadata Platform) : couche métadonnées additionnelle.
- **JavaScript embarqué** : si présent, exécutable à l’ouverture.

## 31.4 Office (DOCX, XLSX, PPTX)

- **Auteur** initial et dernier modificateur.
- **Date de création**, dernière modification, dernière impression.
- **Commentaires** et suivi des modifications, parfois conservés sans en avoir conscience.
- **Texte caché** (formatage en blanc, sections masquées).
- **Vignettes** des slides PPTX.

Office propose un « Inspecter le document » qui retire la plupart, mais pas tout. Vérifier toujours après nettoyage. Un fichier `.docx` est une archive : le renommer en `.zip` montre les images d’origine, y compris les parties **rognées**, tant qu’elles n’ont pas été supprimées par « Compresser les images ».

## 31.5 Audio / vidéo

- **Tags ID3** sur MP3 : artiste, album, paroles, image cover.
- **Métadonnées MP4/MOV** : géolocalisation pour vidéos téléphoniques, gyroscope, codecs.
- **Traces de montage** : marqueurs invisibles laissés par certains logiciels.
- **Champs propres au constructeur** : modèle exact de l’iPhone, version d’iOS, position.
- **Bruit du réseau électrique** : le ronflement à 50 Hz présent dans un enregistrement varie dans le temps. Des laboratoires de police s’en servent pour dater un enregistrement.

## 31.6 Yellow dots : tracking imprimantes

**Le principe.** Beaucoup d’imprimantes laser **couleur** ajoutent sur chaque page des micro-points jaunes presque invisibles, qui codent le numéro de série, la date et l’heure.

![Le même texte imprimé, à droite sous un éclairage qui révèle des points jaunes](../../../../assets/opsec-privacy-points-jaunes.webp)

*Même feuille, deux éclairages. À droite, la lumière bleue fait apparaître les points jaunes (HP Color LaserJet 3700). Image : Florian Heise, Druckerchannel.de, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:HP_Color_Laserjet_3700_schutz_g.jpg), domaine public.*

**Le cas Reality Winner (2017), souvent mal raconté.** Cette prestataire de la NSA a envoyé un document imprimé à The Intercept. Les points étaient bien visibles sur la version publiée. Mais, d’après la déclaration sous serment du FBI, l’enquête a abouti autrement : la rédaction avait montré une copie à un tiers pour l’authentifier, le pli du papier trahissait une impression, les **journaux** de la NSA listaient six personnes ayant imprimé ce document, et une seule avait écrit au média depuis son poste de travail.

Deux leçons, donc : les points jaunes existent, et surtout **la journalisation interne suffit** à trouver qui a ouvert ou imprimé un document.

**Mécanisme** : la quasi-totalité des imprimantes couleur professionnelles intègrent depuis les années 2000 un système de marquage forensique. Les motifs varient selon le constructeur. Rarement documenté par eux, étudié par l’EFF et par l’université de Dresde (« Machine Identification Code »). Les imprimantes noir et blanc ne sont pas concernées par ce procédé.

![Motif de points répété sur une page, encadré en rouge](../../../../assets/opsec-privacy-points-jaunes-motif.webp)

*Sous ultraviolets, le même motif se répète sur toute la page : un petit fragment suffit à lire le code. Image : Heino Sauerbrey, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Machine_Identification_Code.png), [CC BY-SA 3.0 de](https://creativecommons.org/licenses/by-sa/3.0/de/deed.fr).*

**Défense** :

- Ne jamais publier ni transmettre l’image d’un document reçu. **Retaper** le texte, ou citer sans reproduire.
- À défaut, une numérisation en **noir et blanc pur** (pas en niveaux de gris) fait disparaître le jaune, mais pas les autres marques.
- **Marquage par destinataire** : une organisation peut donner à chacun une version légèrement différente (espaces, synonymes, fautes, ponctuation). Aucun outil ne l’enlève. Comparer deux exemplaires de sources différentes, ou paraphraser.
- Avant de montrer un document à l’institution pour l’authentifier : lui lire le contenu, ne pas envoyer le fichier.

## 31.7 Outils de nettoyage

- **MAT2** : Metadata Anonymisation Toolkit v2 (Tails inclut). Multi-format, automatique. `mat2 fichier.jpg` crée une copie `fichier.cleaned.jpg` : l’**original reste intact** à côté. C’est la copie qu’il faut transmettre. Sur un PDF, il convertit les pages en images.
- **ExifTool** : référence pour lire et écrire métadonnées. Plus puissant, plus complexe. `exiftool -all= fichier.jpg`. Deux pièges : il garde une copie de l’original (`fichier.jpg_original`), et **sur un PDF la suppression est réversible**, les anciennes valeurs restant dans le fichier. Pour un PDF : Dangerzone.
- **« Inspecter le document »** (Word, PowerPoint, Excel) : intégré, bon mais incomplet.
- **Acrobat Pro « Suppression d’informations cachées »** : payant mais efficace sur PDF.

## 31.8 Dangerzone

Cf. Ch 16. Méthode différente : reconversion complète du PDF dans un conteneur isolé, qui produit un PDF *nettoyé par reconstruction*. Plus radical que MAT2 (qui retire les métadonnées sur le fichier existant) parce qu’il *recrée* le fichier à partir de l’image rendue. Aucun objet caché, aucun JavaScript, aucune révision n’y survit. **Ce qui survit** : tout ce qui est visible à l’image, points jaunes, filigranes et marquages compris.

## 31.9 Zed!

Cf. Ch 12. Conteneur chiffré, secteur public francophone. Utile pour transmettre un dossier complet à un correspondant non technique en environnement français.

## 31.10 Redaction destructive vs masquage

Pour caviarder un nom dans un PDF :

- **Mauvaise méthode** : rectangle noir par-dessus le texte dans Acrobat → le texte est toujours là, sous le rectangle. Copier-coller révèle.
- **Bonne méthode** : redaction destructive (Acrobat Pro propose, ou re-générer le PDF depuis source). Le texte est réellement supprimé. Sans outil dédié : supprimer le passage dans le document source, le remplacer par « [supprimé] », puis produire un nouveau PDF passé par Dangerzone.
- **Le flou et la pixellisation ne protègent pas un texte court** : on teste toutes les valeurs possibles et on compare. Un aplat opaque, sur une image **aplatie**.
- **La longueur du rectangle parle** : elle réduit la liste des noms possibles. Remplacer par un bloc de taille fixe.

**Cas réels** :

- **Affaire Manafort, janvier 2019** : les avocats ont déposé un document dont les passages noircis se lisaient par simple copier-coller.
- **Dossiers Epstein, décembre 2025** : une partie des documents publiés par la justice américaine étaient caviardés de la même façon ; des noms de victimes ont aussi été oubliés dans les publications suivantes[^epstein].
- **aCropalypse, 2023** : l’outil de capture des Pixel et celui de Windows laissaient dans l’image rognée une partie de l’image d’origine. Corrigé, mais les anciennes images publiées restent récupérables.

## 31.11 Workflow avant publication

1. Travailler dans un environnement isolé si document sensible.
1. Avant export final : passer par Dangerzone (PDF) ou MAT2 (autres formats).
1. Vérifier visuellement : ouvrir le résultat dans un visualiseur différent, examiner les métadonnées.
1. Tester copier-coller du contenu : ce qui ne devrait pas y être ne doit pas y être.
1. Vérifier les vignettes embarquées et le **nom du fichier** (« Note_Dupont_v3.pdf »).
1. **Ne jamais publier directement depuis le logiciel de création**.

## 31.12 *Fil rouge* — Léa nettoie un PDF et découvre un nom

Léa s’apprête à publier un document de l’enquête. Avant publication, application du workflow :

- Lecture des métadonnées avec ExifTool : champ XMP « Author » contient le nom de la source. Erreur d’export.
- Vérification visuelle : tout est OK sur l’image.
- Vérification métadonnées : `exiftool -a -G1 fichier.pdf` (toutes les valeurs, avec leur origine) → le champ « Company » donne le nom exact du service de la source, et la date de création tombe un dimanche soir où peu de personnes travaillaient.
- Action : reconstruction via Dangerzone, vérification, publication.

Sans cette étape, la source aurait pu être identifiée par n’importe quel lecteur attentif.

[^epstein]: Futurism, [Epstein files easily unredacted](https://futurism.com/future-society/eptein-files-easily-unredacted), décembre 2025 ; NPR, [Latest release of Epstein files](https://www.npr.org/2026/02/06/nx-s1-5702692/latest-release-of-epstein-files-puts-spotlight-on-prominent-names), février 2026.

-----
