---
title: Chapitre 30 — Reprise d'activité
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - Partie VI — Éradication, reconstruction et reprise
  - index.md
---

## 30.1 Priorisation des services

- L'ordre vient du **métier**, pas de la facilité technique. Il devrait être écrit avant l'incident.
- Suivre les dépendances : sans annuaire, DNS ni heure, rien ne démarre.

Un ordre courant :

1. annuaire, DNS, heure, supervision ;
2. téléphonie et messagerie, pour se coordonner ;
3. paie, paiement, production, soins : ce qui ne peut pas attendre ;
4. applications internes ;
5. le reste.

Pour chaque service, **deux validations** : le métier confirme qu'il fonctionne, la sécurité confirme qu'il est contrôlé et surveillé.

Internet se rouvre **en liste blanche**, destination par destination, et les accès entrants avec un second facteur.

## 30.2 Critères de retour nominal

- [ ] services critiques rétablis et validés par les métiers ;
- [ ] sauvegardes opérationnelles, avec une restauration testée ;
- [ ] contournements provisoires supprimés : comptes temporaires, règles ouvertes, postes de secours ;
- [ ] actions d'éradication closes ;
- [ ] surveillance revenue à un niveau tenable.

> **Piège fréquent :** les mesures provisoires. Une règle de pare-feu ouverte « pour la nuit » devient la porte du prochain incident. Chacune reçoit une date de fin dans la main courante.

## 30.3 Fil rouge — BLACKTIDE : la reprise progressive

> **🔍 BLACKTIDE — Épisode 30**
>
> La production reprend progressivement sur 12 jours (pas « lundi » comme le CEO le voulait).
> - J+5 : Messagerie M365 et VPN (12 000 utilisateurs retrouvent l'email et l'accès distant).
> - J+7 : Serveurs de fichiers restaurés (avec 6 jours de perte de données sur les bandes).
> - J+8 : Applications métier non critiques (ERP en lecture seule pour vérification).
> - J+10 : Production reprise sur les 12 sites non impactés (qui fonctionnaient en mode dégradé par précaution — interdiction des flux inter-sites levée).
> - J+12 : Production reprise sur les 3 sites impactés (Fos, Lyon, Cologne). Le site OIV de Fos est le dernier — la reprise est conditionnée à la validation conjointe ANSSI/Arvantis de l'intégrité du réseau SCADA.

---
