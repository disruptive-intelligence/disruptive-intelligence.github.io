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

La reprise ne se fait pas en « big bang » — elle est progressive et priorisée en fonction de l'impact business. Les services critiques (messagerie, VPN pour le télétravail, systèmes de production industrielle, systèmes de paiement) reprennent en premier. Les services secondaires (applications RH, intranet, outils collaboratifs non essentiels) reprennent ensuite. Chaque service redémarré est validé fonctionnellement (le service fonctionne-t-il ?) et sécuritairement (aucun indicateur de compromission ?) avant le suivant.

L'ordre vient du **métier**, pas de la facilité technique, et il devrait être écrit avant l'incident. Une usine redémarre d'abord sa production, un hôpital ses soins, une administration le versement des prestations. Il doit aussi respecter les dépendances : sans annuaire, sans DNS et sans heure exacte, rien ne démarre. Un ordre courant ressemble à ceci :

1. annuaire, DNS, heure, supervision ;
2. téléphonie et messagerie, pour se coordonner ;
3. paie, paiement, production, soins : ce qui ne peut pas attendre ;
4. applications internes ;
5. le reste.

Internet se rouvre **en liste blanche**, destination par destination, et les accès entrants reviennent avec un second facteur. L'erreur serait de rouvrir comme avant « parce que c'est plus simple » et de découvrir que le canal de l'attaquant s'est rouvert avec le reste.

## 30.2 Critères de retour nominal

Le SI est considéré comme revenu à un état normal quand tous les systèmes sont opérationnels et les performances normales, les sauvegardes fonctionnent sur la nouvelle architecture immuable, la surveillance est revenue au niveau standard (plus de monitoring renforcé), aucune action résiduelle d'éradication n'est en cours, et les processus métiers fonctionnent sans workaround.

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
