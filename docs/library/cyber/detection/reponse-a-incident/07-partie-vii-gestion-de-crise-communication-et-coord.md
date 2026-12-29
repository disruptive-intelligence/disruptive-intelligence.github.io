---
title: Partie VII — Gestion de crise, communication et coordination
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - index.md
---

*Quand l'incident dépasse le cadre technique : piloter la crise, communiquer sous pression, coordonner les parties prenantes, et gérer les dimensions juridique et financière.*

---


## Chapitre 33 — Quand l'incident devient une crise

Les critères de bascule sont au chapitre 3. Ce chapitre décrit ce qui change une fois la crise ouverte.

| | Avant | Pendant la crise |
|---|---|---|
| **Fronts** | Technique | Technique, juridique, communication, RH, clients, finances |
| **Pression** | Interne | Compte à rebours, presse, autorités, clients |
| **Décisions** | Responsable sécurité | Direction générale |
| **Erreur type** | Attendre | Décider par peur |

- La cellule technique **n'est pas dessaisie** : elle continue, sans être convoquée à toutes les réunions.
- La direction décide sur des options écrites, pas sur le dernier appel reçu.
- Une crise cyber dure des **semaines**. Organiser les relèves dès le premier jour.

**Les cinq premières décisions de la direction :**

1. qui pilote, et qui remplace cette personne la nuit ;
2. ce qui doit fonctionner en priorité, même en mode dégradé ;
3. qui parle à l'extérieur ;
4. quel budget est débloqué sans autre validation ;
5. quand a lieu le prochain point.

L'ANSSI publie des guides sur la crise d'origine cyber et sa communication, utiles avant l'incident.

---


## Chapitre 34 — Cellule de crise cyber

### 34.1 Composition

| Fonction | Ce qu'on attend d'elle |
|---|---|
| **Direction générale** | Trancher |
| **RSSI** | Traduire la technique, porter les options |
| **DSI** | Moyens, ordre de reprise |
| **Métiers** | Impact réel, solutions de contournement |
| **Juridique** | Notifications, plainte, contrats |
| **DPO** | Données personnelles, CNIL |
| **Communication** | Messages interne et externe |
| **RH** | Salariés, horaires, paie, fatigue |
| **Finances** | Dépenses, assurance, trésorerie |
| **Secrétariat de crise** | Main courante, agenda, relèves |

Dix personnes au plus autour de la table. L'IR lead intervient cinq minutes, puis retourne travailler.

### 34.2 Fonctionnement

**Un point de 30 minutes, toujours dans le même ordre :**

1. décisions du point précédent : faites ou non ;
2. situation technique, 5 minutes ;
3. activité : ce qui marche, ce qui est arrêté ;
4. juridique et échéances ;
5. communication ;
6. décisions à prendre ;
7. heure du prochain point.

**Le tableau de bord d'une page :**

| Rubrique | État |
|---|---|
| Machines touchées / total | |
| Services arrêtés, avec le contournement | |
| Notifications : ANSSI, CNIL, assureur, plainte | fait / heure limite |
| Messages envoyés, prochains messages | |
| Trois risques principaux | |
| Prochaine décision | |

**La logistique qui sauve :** salle dédiée, téléphones hors réseau de l'entreprise, imprimante autonome, repas, relèves affichées au mur.

### 34.3 Erreurs classiques de la cellule de crise

- parler d'événements Windows devant la direction ;
- changer de stratégie à chaque réunion, sans fait nouveau ;
- promettre une date de reprise pour rassurer ;
- convoquer les analystes toutes les heures ;
- oublier les métiers, qui connaissent les contournements ;
- ne rien noter ;
- garder les mêmes personnes 72 heures : la fatigue fait plus de dégâts qu'un retard.

---


## Chapitre 35 — Communication de crise

### 35.1 Communication interne vers les employés

- Prévenir **vite**, avec des consignes simples. Les salariés voient déjà que rien ne marche.
- Canal hors du système touché : SMS, téléphone, affichage, encadrement.
- Donner l'heure du prochain message, et la tenir.

À éviter :

- « petit problème technique » : personne n'y croit ;
- un mot comme « vol de données » avant d'en être sûr et d'avoir l'avis juridique ;
- désigner un coupable, surtout la personne qui a cliqué ;
- demander de changer les mots de passe tant que l'annuaire n'est pas repris.

Des messages prêts à adapter sont au chapitre 53.

### 35.2 Communication vers la direction et le conseil d'administration

Deux pages, sans vocabulaire technique :

- ce qui est arrêté, depuis quand ;
- ce que cela coûte par jour ;
- calendrier de reprise, avec une fourchette ;
- risques juridiques et échéances ;
- décisions attendues.

### 35.3 Communication externe : clients, partenaires, médias

Quand communiquer :

- obligation contractuelle ou légale ;
- effet visible pour les clients ;
- revendication ou appel d'un journaliste ;
- risque pour les partenaires connectés à votre réseau : **les prévenir tôt**, avec des indicateurs utiles.

Comment :

- un seul porte-parole ;
- des faits vérifiés, ce qu'on fait, quand on reparlera ;
- **jamais de démenti sur ce qu'on ignore**. « À ce stade, nos analyses se poursuivent » est exact. « Aucune donnée n'a été volée » engage, et se retourne souvent contre son auteur ;
- les mêmes informations pour tous les publics.

### 35.4 Fil rouge — BLACKTIDE : la communication

> **🔍 BLACKTIDE — Épisode 35**
>
> Samedi 14h : SMS envoyé aux 12 000 employés via la plateforme de mass SMS (hors SI). Dimanche : note au conseil d'administration (réunion téléphonique extraordinaire). Lundi : communication aux 15 principaux clients industriels (les contrats prévoient une notification). Mardi : article dans la presse spécialisée (un journaliste de LeMagIT a vu la revendication PhantomCrypt). Réaction : communiqué de presse factuel publié le mardi 14h, après validation par le directeur juridique. J+11 : publication des données. Notification individuelle aux 8 000 employés concernés (email + courrier papier pour les données les plus sensibles).

---


## Chapitre 36 — Coordination avec les parties prenantes externes

### 36.1 ANSSI et CERT-FR

- Déclarer dans les délais du chapitre 9, puis tenir informé.
- Fournir : ce qui est touché, chronologie, indicateurs, contact joignable jour et nuit.
- Demander : indicateurs connus sur cette menace, conseils de remédiation.
- L'appui direct va en priorité aux opérateurs les plus critiques. Les autres passent par leur CSIRT régional ou sectoriel, ou par [17Cyber](https://17cyber.gouv.fr/).
- Le CERT-FR partage selon le protocole **TLP** : respecter le marquage des documents reçus.

### 36.2 Forces de l'ordre

**Avant d'appeler, préparer :**

- [ ] identité de l'organisation et pouvoir de la personne qui dépose plainte ;
- [ ] chronologie d'une page ;
- [ ] note de rançon, adresses, portefeuilles, échantillon ;
- [ ] journaux conservés, avec leurs empreintes ;
- [ ] première estimation du préjudice ;
- [ ] contact technique.

Les enquêteurs peuvent demander une copie des preuves, parfois avant la reconstruction. En parler **avant** d'effacer une machine importante. Leur calendrier se compte en mois : il ne retarde pas la reprise.

### 36.3 Prestataire PRIS et assureur

- Le prestataire travaille **avec** le pilote interne. Écrire qui décide quoi.
- L'assureur peut mandater ses propres experts. Clarifier dès le premier jour qui reçoit le rapport, et à qui il appartient.
- Un seul circuit pour les demandes techniques, sinon trois équipes demandent la même chose aux mêmes administrateurs.
- En fin de mission : remise des preuves, des indicateurs, des scripts, et suppression des accès ouverts.

---


## Chapitre 37 — Volet juridique, réglementaire et financier

### 37.1 Le dépôt de plainte en détail

- **Où** : commissariat, brigade de gendarmerie, ou courrier au procureur de la République.
- **Qui** : le représentant légal, ou une personne munie d'un pouvoir écrit.
- **Quand** : dans les 72 heures, si une assurance doit jouer (chapitre 9).
- **Quoi** : faits, dates, dommages connus, preuves disponibles. On complète plus tard.
- **Ensuite** : le parquet décide des suites. La constitution de partie civile donne accès au dossier d'instruction ; un avocat en juge l'intérêt.

Garder le récépissé : l'assureur le demandera.

### 37.2 Le volet RGPD

La notification à la CNIL contient :

- la nature de la violation : confidentialité, intégrité, disponibilité ;
- les catégories de données et de personnes, avec un nombre approximatif ;
- les conséquences probables ;
- les mesures prises ;
- le contact du DPO.

**Faut-il prévenir les personnes ?** Oui si le risque est **élevé** pour elles : coordonnées bancaires, numéro de sécurité sociale, données de santé, pièces d'identité, mots de passe.

Le message aux personnes doit dire, en mots simples :

1. ce qui s'est passé et quand ;
2. quelles données **les** concernent ;
3. ce qu'elles risquent : hameçonnage, usurpation, fraude ;
4. ce qu'elles peuvent faire ;
5. qui contacter.

Une organisation sous-traitante prévient ses clients sans attendre : c'est à eux de notifier la CNIL.

### 37.3 Coût total de l'incident

| Poste | Exemples |
|---|---|
| **Réponse** | Prestataire, heures supplémentaires, matériel d'urgence |
| **Reconstruction** | Serveurs, licences, intégration |
| **Activité perdue** | Production, pénalités, retards |
| **Juridique** | Avocats, notifications, contentieux |
| **Communication** | Agence, courriers, assistance téléphonique |
| **Durcissement** | Mesures durables : à présenter à part |
| **Indirect** | Clients perdus, réputation, départs |

Tenir ce compte **dès le premier jour**, avec les justificatifs. Reconstituer les heures trois mois plus tard est presque impossible, et l'assureur les demande.

### 37.4 Fil rouge — BLACKTIDE : le bilan financier

> **🔍 BLACKTIDE — Épisode 37**
>
> Coût total estimé : **8,5 M€**.
> - Prestataire PRIS CyberForce : 350 K€ (2 consultants le premier jour, jusqu'à 8 pendant l'éviction, trois semaines au total).
> - Reconstruction et remédiation IT : 1,2 M€ (reconstruction DC, serveurs de fichiers, sauvegardes immuables, déploiement EDR 100 %).
> - Perte de production (3 sites × 12 jours, stocks déduits) : 3 M€.
> - Plan de durcissement structurel 18 mois : 1,5 M€, dont 1,2 M€ de budget exceptionnel (NDR, PAW, tiering, M365 E5, Sysmon, exercices).
> - Frais juridiques et communication : 500 K€ (avocat, communication de crise, notifications CNIL + personnes).
> - Impact commercial et réputationnel estimé : 1,8 M€ (perte de contrats, dépréciation de marque).
> - Heures supplémentaires et assistance aux utilisateurs : 200 K€.
>
> Couverture assurance AXA XL : 3,2 M€ (frais IR + perte d'exploitation, dans la limite du plafond de 5 M€ après franchise).
> Reste à charge pour Arvantis : environ 5,3 M€.

---
