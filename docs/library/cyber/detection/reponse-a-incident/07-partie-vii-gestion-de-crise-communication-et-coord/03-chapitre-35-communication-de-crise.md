---
title: Chapitre 35 — Communication de crise
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - Partie VII — Gestion de crise, communication et coordination
  - index.md
---

## 35.1 Communication interne vers les employés

Le premier message aux employés doit être envoyé dès que les consignes de sécurité sont claires — pas avant (un message « on a un problème mais on ne sait pas quoi vous dire » est pire que le silence). Canal : si la messagerie est compromise, utiliser un canal alternatif (SMS masse, téléphone, réseau social d'entreprise s'il est hébergé hors SI, affichage physique dans les locaux).

Ce premier message ne doit pas tarder pour autant. Les salariés voient déjà que rien ne fonctionne ; sans explication, ils en inventent une et la partagent. Une phrase factuelle et une heure de rendez-vous suffisent, à condition de **tenir** cette heure, même pour dire qu'il n'y a rien de nouveau.

Contenu type du premier message : « Un incident informatique majeur est en cours de traitement par nos équipes. Par précaution : laissez vos ordinateurs dans leur état, ne connectez aucun appareil au réseau de l'entreprise, ne transférez aucun fichier depuis votre messagerie, et signalez tout message inhabituel au numéro suivant. Prochaine information aujourd'hui à 17 h. »

Ce qu'il ne faut PAS dire dans le premier message : ne pas utiliser les mots « ransomware », « données volées », « piratage » tant que la communication n'est pas validée juridiquement. Ne pas minimiser (« un petit problème technique ») — les employés verront les serveurs éteints et les usines arrêtées, la minimisation détruit la crédibilité. Ne pas accuser (ni interne ni externe — les conclusions de l'investigation viendront plus tard).

Une autre consigne vient par réflexe et doit attendre : demander à tout le monde de changer son mot de passe. Tant que l'annuaire n'est pas repris en main, les nouveaux mots de passe partent chez l'attaquant. Le changement se fera au moment de l'éviction, avec une méthode et une assistance.

On évite aussi, même à demi-mot, de désigner la personne qui a cliqué. Au prochain incident, personne n'osera plus signaler.

Des messages prêts à adapter sont au chapitre 53.

## 35.2 Communication vers la direction et le conseil d'administration

La direction a besoin d'une note de synthèse sur 2 pages maximum, en langage non technique : impact financier estimé (perte de production + frais IR + frais juridiques + impact réputationnel), état de la couverture assurantielle, calendrier de reprise (réaliste, pas optimiste), exposition juridique (notifications, plainte, sanctions potentielles), et décisions en attente (payer ou ne pas payer, communiquer ou ne pas communiquer).

Deux chiffres structurent cette note : ce que coûte chaque jour d'arrêt, et la fourchette de reprise. La fourchette, et non la date. « Entre cinq et douze jours, nous pourrons préciser jeudi » est une information sur laquelle un conseil d'administration peut travailler.

## 35.3 Communication externe : clients, partenaires, médias

La communication externe est déclenchée quand l'un des critères suivants est rempli : obligation contractuelle (certains contrats clients prévoient une notification en cas de compromission de leurs données), obligation réglementaire (RGPD si données personnelles de clients sont compromises), ou médiatisation (si l'attaquant a revendiqué publiquement, ou si un journaliste appelle, il est trop tard pour le silence — mieux vaut communiquer proactivement avec un message maîtrisé que de subir une couverture non contrôlée).

Une situation est souvent oubliée : celle des **partenaires connectés à votre réseau**. Il faut les prévenir tôt, avec des indicateurs utiles, parce que l'attaquant est peut-être déjà chez eux. Les prévenir est inconfortable ; qu'ils l'apprennent en découvrant leur propre incident l'est bien davantage.

La communication médias suit des règles strictes : porte-parole unique, communiqué de presse validé juridiquement, message factuel (ce qu'on sait, ce qu'on fait, ce qu'on ne peut pas encore confirmer), et jamais de mensonge (si l'information s'avère fausse plus tard, la crédibilité est détruite et l'exposition juridique augmente).

Le piège principal est le **démenti sur ce que l'on ignore**. « À ce stade, nos analyses se poursuivent » est exact et défendable. « Aucune donnée n'a été volée » engage l'organisation, et se retourne très souvent contre elle quand la publication survient. Enfin, tous les publics doivent recevoir les mêmes informations : un salarié lit aussi la presse, et un client connaît parfois un salarié.

## 35.4 Fil rouge — BLACKTIDE : la communication

> **🔍 BLACKTIDE — Épisode 35**
>
> Samedi 14h : SMS envoyé aux 12 000 employés via la plateforme de mass SMS (hors SI). Dimanche : note au conseil d'administration (réunion téléphonique extraordinaire). Lundi : communication aux 15 principaux clients industriels (les contrats prévoient une notification). Mardi : article dans la presse spécialisée (un journaliste de LeMagIT a vu la revendication PhantomCrypt). Réaction : communiqué de presse factuel publié le mardi 14h, après validation par le directeur juridique. J+11 : publication des données. Notification individuelle aux 8 000 employés concernés (email + courrier papier pour les données les plus sensibles).

---
