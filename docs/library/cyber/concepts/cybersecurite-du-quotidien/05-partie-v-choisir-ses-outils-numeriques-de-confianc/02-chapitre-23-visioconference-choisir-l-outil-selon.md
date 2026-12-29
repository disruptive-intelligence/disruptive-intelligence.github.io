---
title: 'Chapitre 23 — Visioconférence : choisir l''outil selon le contexte'
source: Cyber/11 Concepts/Au quotidien/Cybersécurité du quotidien.md
note: Cybersécurité du quotidien
up:
- - Cybersécurité du quotidien
  - ../index.md
- - Partie V — Choisir ses outils numériques de confiance
  - index.md
---

La visioconférence s'est installée dans la vie de tous en quelques mois, souvent sans que personne ne choisisse vraiment l'outil. On clique sur le lien reçu, et l'on se retrouve à montrer son salon, son écran et parfois ses dossiers. Deux décisions suffisent à reprendre la main : le bon outil pour le bon cadre, et quelques réglages qui valent partout.

## 23.1 Le bon outil dépend du cadre

Pour une réunion personnelle peu sensible, un outil grand public (Zoom, Google Meet, Teams gratuit, FaceTime, Discord) est acceptable. Pour une réunion professionnelle, c'est l'outil **validé par l'organisation** qui s'impose, indépendamment des préférences personnelles. Pour une réunion d'agent public ou impliquant des données institutionnelles sensibles, des solutions souveraines existent et doivent être privilégiées quand elles sont disponibles.

| Situation | Outil par défaut | Réflexe |
|-----------|-----------------|---------|
| Visio familiale, apéro, appel d'amitié | Outil grand public, lien unique | Pas de lien permanent public, pas d'enregistrement inutile |
| Réunion professionnelle | Outil de l'organisation (Teams, Meet entreprise, Webex selon contrat) | Pas d'outil perso « lancé à l'arrache » |
| Réunion entre administrations / agents publics | **Visio** (La Suite numérique, DINUM) si disponible | Privilégier l'outil institutionnel souverain |
| Réunion **très sensible** (sujet stratégique, contexte régulé, personnalités exposées) | **Tixeo** ou solution équivalente validée par l'organisation | Outil chiffré de bout en bout, hébergement souverain |
| Réunion sensible (médecine, juridique, données régulées) | Outil dédié au secteur (téléconsultation sur une plateforme de santé, hébergeur certifié HDS) | Ne pas improviser avec un outil grand public |
| Webinaire / formation publique | Webinaire de l'organisation, outil professionnel adapté | Gérer les droits intervenants/public, lien d'inscription contrôlé |

**Côté État.** La DINUM (Direction interministérielle du numérique) propose dans **La Suite numérique** des outils destinés aux agents, dont **Visio**, une visioconférence hébergée en France. Elle est appelée à remplacer les autres outils dans les services de l'État d'ici 2027, selon une annonce de janvier 2026.[^q23-suite] Pour les agents publics, ces outils sont à privilégier dès que l'organisation les a déployés.

**Pour les échanges très sensibles, Tixeo** est une solution française de visioconférence chiffrée de bout en bout. Deux choses distinctes sont souvent confondues dans sa présentation. Le **produit** d'abord : Tixeo Server 17.2 est certifié CSPN par l'ANSSI (certificat du 25 septembre 2026, valable trois ans).[^q23-cat] L'**hébergement** ensuite : certaines offres, dont TixeoPrivateCloud, s'appuient sur un cloud qualifié SecNumCloud. L'un peut exister sans l'autre, et il faut donc vérifier les deux.

> **Note sur les certifications ANSSI** : la **CSPN** (Certification de Sécurité de Premier Niveau) et la **qualification** portent sur **une version, une configuration et un périmètre précis**, pour une **durée limitée**. Un certificat expire : vérifier le catalogue de l'ANSSI, pas la plaquette de l'éditeur. Et aucune certification ne dispense de respecter la politique de son organisation.

## 23.2 Réglages quel que soit l'outil

La plupart des incidents en visioconférence n'ont rien d'une attaque. Quelqu'un partage le mauvais écran, une notification privée s'affiche devant vingt collègues, un inconnu écoute en silence. Ces réglages les évitent presque tous :

- **Salle d'attente activée** pour les réunions externes (filtrer qui entre).
- **Lien unique par réunion**, pas de « lien permanent » réutilisé.
- **Mot de passe de réunion** activé pour les sujets sensibles.
- **Vérifier la liste des participants** avant de partager un contenu sensible — un nom inconnu, un « iPhone de X » ou un robot de prise de notes n'ont rien de normal.
- **Partage d'écran** : partager **une fenêtre** plutôt que tout l'écran, fermer les onglets sensibles, les messageries personnelles, désactiver les notifications avant de partager (une notification WhatsApp privée pendant un partage d'écran professionnel est une fuite).
- **Enregistrement et transcription IA** : savoir qui enregistre, ce qui est transcrit, où c'est stocké. Certains outils les activent par défaut. Pour les réunions sensibles, désactiver explicitement et le rappeler en début de réunion.
- **Fond flou ou virtuel** quand l'arrière-plan révèle des informations (documents au mur, écrans visibles, autres personnes).

Reste une situation plus rare, mais lourde de conséquences : un participant, même très familier, qui demande un **virement ou un secret**. L'image et la voix se falsifient désormais, et la demande se vérifie hors canal (cf. Ch.20).

[^q23-suite]: DINUM, [La Suite numérique](https://lasuite.numerique.gouv.fr/).
[^q23-cat]: ANSSI, [Catalogue des produits et services certifiés, qualifiés et agréés](https://messervices.cyber.gouv.fr/visas/catalogue-produits-services-profils-de-protection-sites-certifies-qualifies-agrees-anssi.pdf), édition de décembre 2026.

---

<a id="chapitre-24"></a>
