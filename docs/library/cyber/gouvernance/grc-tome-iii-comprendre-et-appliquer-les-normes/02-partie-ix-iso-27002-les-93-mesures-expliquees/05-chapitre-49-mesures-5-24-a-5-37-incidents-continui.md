---
title: 'Chapitre 49 — Mesures 5.24 à 5.37 : incidents, continuité, obligations'
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome III, Comprendre et appliquer les normes.md
note: GRC — Tome III, Comprendre et appliquer les normes
up:
- - GRC — Tome III, Comprendre et appliquer les normes
  - ../index.md
- - Partie IX — ISO 27002, les 93 mesures expliquées
  - index.md
---

La fin du premier thème prépare les mauvais jours, puis rappelle ce que l'on doit à la loi et à soi-même.

## 49.1 Se préparer et réagir : 5.24 à 5.28

**5.24 Préparation de la gestion des incidents.** Le but est d'avoir décidé à froid qui fait quoi. Rôles, seuils de gravité, contacts, outils de secours, tout est prêt avant. *Preuve :* le plan, et la trace d'un exercice où il a servi. *Erreur fréquente :* un plan qui suppose que la messagerie fonctionne.

**5.25 Évaluation des événements.** Le but est de trier. Un événement est quelque chose qui se passe. Un incident est un événement qui nous nuit ou pourrait le faire. On définit des critères, et la personne de permanence sait les appliquer. *Preuve :* quelques événements classés, avec la raison, y compris ceux que l'on a écartés. *Erreur fréquente :* ne garder aucune trace des alertes fermées.

**5.26 Réponse aux incidents.** Le but est d'agir dans l'ordre : contenir, comprendre, éliminer, rétablir, informer. *Preuve :* deux incidents réels, avec leur chronologie. *Erreur fréquente :* réinstaller la machine en premier, et détruire ce qui aurait permis de comprendre.

**5.27 Tirer les leçons.** Le but est que le même incident ne revienne pas. On se réunit après chaque incident sérieux, sans chercher un coupable, et on ressort avec deux ou trois actions suivies. *Preuve :* une action issue d'un retour d'expérience et réalisée. *Erreur fréquente :* un excellent rapport, dont les recommandations dorment six mois plus tard.

**5.28 Recueil de preuves.** Le but est de pouvoir prouver, en interne ou devant un juge. On sait quoi copier, comment calculer une empreinte, qui a manipulé quoi, et quand appeler un expert. *Preuve :* la procédure et une fiche de traçabilité. *Erreur fréquente :* improviser avec une clé USB personnelle. Le cours Forensic de la bibliothèque détaille les gestes.

## 49.2 Tenir pendant la perturbation : 5.29 et 5.30

**5.29 Sécurité pendant une perturbation.** Le but est de ne pas abandonner la sécurité quand tout va mal. Le mode dégradé a ses propres règles : qui peut accéder au dossier papier, comment le détruit-on ensuite ? *Preuve :* des procédures dégradées qui parlent de protection. *Erreur fréquente :* désactiver l'authentification forte « le temps de la crise » et l'oublier. C'est exactement ce qu'attend un attaquant encore présent.

**5.30 Préparation de l'informatique à la continuité.** Le but est que les délais promis aux métiers soient tenables. On part du bilan d'impact, on dimensionne le secours, on teste (chapitre 103). *Preuve :* un test chronométré, comparé à l'objectif. *Erreur fréquente :* afficher un délai de reprise de quatre heures qu'aucun test n'a jamais approché.

Les deux mesures se ressemblent et ne se remplacent pas. La première protège l'information pendant que l'on boite. La seconde permet de remarcher.

## 49.3 Respecter ses obligations : 5.31 à 5.34

**5.31 Exigences légales, réglementaires et contractuelles.** Le but est de connaître la liste de ce qui s'impose à nous, et de la tenir à jour. Un tableau indique le texte, l'exigence, la mesure qui y répond, le responsable (chapitre 91). *Preuve :* ce tableau, et un changement récent pris en compte. *Erreur fréquente :* lister des lois sans dire ce qu'elles demandent.

**5.32 Propriété intellectuelle.** Le but est de respecter celle des autres et de protéger la sienne. Licences de logiciels, composants libres, images, polices, mais aussi son propre code. *Preuve :* l'inventaire des licences et un contrôle des composants libres. *Erreur fréquente :* ignorer les obligations d'une licence libre présente dans un produit vendu.

**5.33 Protection des enregistrements.** Le but est de pouvoir produire une preuve plusieurs années après : contrat, facture, dossier, journal. On fixe la durée, le support, le format, et l'on vérifie que l'on sait encore lire. *Preuve :* un tableau des durées et un document ancien retrouvé. *Erreur fréquente :* garder les archives et perdre le logiciel qui les ouvre.

**5.34 Vie privée et données personnelles.** Le but est de respecter le RGPD dans le système de sécurité lui-même. *Preuve :* le registre, les analyses d'impact, le lien entre le DPO et le RSSI. *Erreur fréquente :* croire que la sécurité suffit. Des données parfaitement chiffrées, collectées sans raison et gardées vingt ans, restent illégales.

## 49.4 Se vérifier : 5.35 à 5.37

**5.35 Revue indépendante.** Le but est qu'un regard extérieur à l'équipe juge l'ensemble, régulièrement et après un grand changement. *Preuve :* le rapport et ce que la direction en a fait. *Erreur fréquente :* demander cette revue au cabinet qui a tout conçu.

**5.36 Conformité aux politiques et aux normes.** Le but est que les responsables vérifient, chez eux, que les règles sont suivies. C'est le contrôle permanent (chapitre 94). *Preuve :* des vérifications faites par les managers, avec les écarts et leur suite. *Erreur fréquente :* tout laisser à l'auditeur, qui passe une fois par an.

**5.37 Procédures d'exploitation documentées.** Le but est que le travail ne dépende pas d'une mémoire. On décrit les opérations importantes, rares ou dangereuses : redémarrer, restaurer, renouveler un certificat. *Preuve :* quelqu'un qui n'a jamais fait l'opération y arrive avec le document. *Erreur fréquente :* documenter ce que l'on fait tous les jours et oublier ce que l'on fait une fois par an, à 3 heures du matin.
