---
title: 'Chapitre 34 — Cas complet : tabletop hybride multi-acteurs — attaque hybride sur infrastructure critique'
source: Cyber/01 CTI & renseignement/Méthodes d'analyse/Red teaming analytique.md
note: Red teaming analytique
up:
- - Red teaming analytique
  - ../index.md
- - Partie VII — Études de cas et synthèse (ch.32-34)
  - index.md
---

## Synopsis

**Modalité activée :** tabletop hybride multi-organisations (Partie IV Ch.21), avec dimension d'exercice de coordination inter-acteurs.

Le cas le plus complexe du cours. Participants : l'opérateur (Hélio), le régulateur (ANSSI simulée), le CERT sectoriel (EE-ISAC simulé), un partenaire industriel (co-victime simulée).

**Le scénario :** dans un contexte de tensions géopolitiques élevées, un acteur étatique mène une opération multi-couches sur 90 jours : (1) campagne de reconnaissance et spearphishing (J-90), (2) compromission d'un sous-traitant partagé avec un autre industriel (J-60), (3) pré-positionnement IT/OT de deux cibles (J-30), (4) campagne de désinformation ciblant le secteur énergétique (J-7), (5) sabotage OT conditionnel (J-0) synchronisé avec hack-and-leak.

**L'exercice teste :** coordination inter-organisationnelle, gestion de l'ambiguïté (incident technique ou opération étatique — ou les deux ?), réponse à une attaque hybride (cyber + information), décisions de communication dans un environnement informationnel hostile.

## Quatre tables, quatre vérités

Chaque organisation reçoit une enveloppe différente. **Hélio** observe une anomalie sur un accès de maintenance et une série de messages hostiles sur les réseaux. **Le partenaire industriel** a découvert une porte dérobée, mais ses avocats lui demandent de ne rien dire. **Le CERT sectoriel** possède un indicateur technique transmis par un pays voisin, avec l'interdiction d'en citer la source. **L'autorité** connaît l'existence d'une campagne plus large et ne peut pas la confirmer publiquement.

Aucune table ne peut résoudre le problème seule. Ensemble, elles possèdent presque tout. L'exercice ne mesure donc pas leur compétence, mais les raisons, souvent excellentes, qui les empêchent de partager. À la fin, on ouvre les quatre enveloppes sur la même table. La salle devient généralement très silencieuse.

## Six moments de décision

| Moment | Événement | Question posée |
|---|---|---|
| J-90 | Messages d'hameçonnage très personnalisés | Prévient-on les partenaires pour une tentative échouée ? |
| J-60 | Le sous-traitant commun annonce « un problème technique » | Quelle question précise a-t-on le droit de lui poser ? |
| J-30 | Une connexion étrange, sans dommage, sur un réseau industriel | Coupe-t-on, au risque d'alerter l'attaquant ? |
| J-7 | De fausses informations annoncent une pénurie d'énergie | Dément-on, au risque d'amplifier ? |
| J-0 | Un site s'arrête, un document volé est publié | S'agit-il d'un seul événement ? Qui parle ? |
| J+10 | La situation est stable, l'attribution reste incertaine | Que peut-on affirmer publiquement ? |

## Agir sans connaître l'auteur

Les participants cherchent très vite un coupable. L'animateur doit les ramener à une distinction importante : les mesures de protection ne dépendent presque jamais de l'attribution. Il faut isoler l'accès, vérifier les automates et informer le public, que l'auteur soit un État, un criminel ou un ancien salarié. L'attribution compte pour les réponses diplomatiques et judiciaires. Elle appartient à d'autres autorités et demande plus de temps.

Le document publié ajoute une difficulté. Dans ce type d'opération, des pages authentiques sont parfois mélangées à une page modifiée. Annoncer « c'est un faux » est dangereux si neuf pages sur dix sont vraies. L'équipe peut dire : « Nous vérifions l'authenticité de ces documents ; certains éléments ont été obtenus illégalement. » Elle cherche ensuite la version originale. Le cours sur la guerre informationnelle détaille ces situations.

## Ce que l'on emporte

Les actions utiles après cet exercice sont rarement technologiques. On signe une convention de partage qui précise ce qui peut circuler, sous quelle marque et en combien de temps. On désigne un interlocuteur et son remplaçant dans chaque organisation. On écrit ensemble trois messages de démenti possibles. On se donne rendez-vous dans six mois. Ces quatre décisions coûtent peu, et aucune ne peut être improvisée le jour où quatre organisations découvrent, au même moment, qu'elles regardaient des morceaux différents d'un même événement.

**Intègre :** cours CTI (profilage), APT (TTP étatiques), L2I (dimension informationnelle), IR (processus), IE (coordination IE/cyber), Dark Web (leak site), OSINT (vérification).

---
