---
title: Chapitre 24 — Politique, rôles, communication et bilan de cycle
source: Cyber/07 Vulnérabilités & MCS/Maintenir dans la durée/Guide des mises à jour Windows et WSUS.md
note: Guide des mises à jour Windows et WSUS
up:
- - Guide des mises à jour Windows et WSUS
  - ../index.md
- - Partie V — Notre pratique
  - index.md
---

> 🧱 **Les bases**
>
> - Une **politique** dit ce qui doit être fait et dans quels délais. Une **procédure** dit comment.
> - Un **RACI** est un tableau qui précise, pour chaque tâche, qui la réalise (R), qui en répond (A, un seul), qui est consulté (C) et qui est informé (I).
> - Un **indicateur** est un chiffre suivi dans le temps, avec une définition fixe et une cible.

La technique vue jusqu'ici tient sur deux personnes motivées. Elle ne tient **dans la durée** que si elle est écrite, partagée et soutenue par quelqu'un qui peut dire non à un métier. C'est la partie la moins spectaculaire du sujet, et celle qui distingue un parc à jour d'un parc qui l'a été.

## 24.1 La politique, en deux pages

Une politique de mises à jour utile est courte. Si elle fait quarante pages, personne ne la lit et l'équipe applique autre chose. Elle répond à huit questions :

1. **Périmètre** : quelles machines, quels logiciels ? Et surtout, qu'est-ce qui n'y est **pas** ?
2. **Délais** : par niveau de gravité et par population.
3. **Anneaux** : qui teste, combien de temps.
4. **Urgence** : qui la déclenche, avec quels pouvoirs.
5. **Redémarrages** : à partir de quand ils sont forcés.
6. **Exceptions** : qui les accorde, pour combien de temps.
7. **Fin de support** : à quelle avance on remplace.
8. **Mesure** : quels indicateurs, à qui, à quel rythme.

Les délais forment le cœur du document. Un exemple cohérent avec la grille du Ch.7, à discuter avec la RSSI :

| Priorité | Exposés à Internet | Autres serveurs | Postes |
|---|---|---|---|
| **P0** : exploitée, actif exposé ou critique | 48 h | 72 h | 72 h |
| **P1** : exploitation probable ou contexte aggravant | 7 jours | 10 jours | 7 jours |
| **P2** : cycle normal | 15 jours | 30 jours | 21 jours |
| **P3** : faible | cycle suivant | cycle suivant | cycle suivant |

Mieux vaut un délai tenu qu'un délai flatteur. Un « 24 heures » jamais respecté se retourne contre l'équipe au premier audit : c'est un écart à sa propre règle, constaté chaque mois.

## 24.2 Qui fait quoi

| Activité | Équipe MCS | Exploitation serveurs | RSSI | Support | Métier | CAB |
|---|---|---|---|---|---|---|
| Veille et qualification | **R** | C | **A** | | | I |
| Approbation pilote | **R/A** | I | I | I | I | I |
| Validation pilote métier | C | | | C | **R/A** | I |
| Mise en production postes | **R/A** | | I | I | I | C |
| Mise en production serveurs | C | **R/A** | I | I | C | C |
| Déclenchement de l'urgence | R | C | **A** | I | I | I |
| Dérogation | R | C | **A** | | C | I |
| Entretien de WSUS | **R/A** | I | I | | | |
| Rapport mensuel | **R** | C | **A** | | | I |

La colonne qui pose problème est celle du **métier**. Un groupe pilote dont personne ne valide rien n'est qu'un délai. Désigner des référents par application, leur demander un retour écrit même quand tout va bien (« rien à signaler »), et les remercier : ils travaillent pour les autres.

## 24.3 Passer au CAB sans y passer la matinée

Le comité des changements n'a pas à discuter chaque cumulative. On distingue trois types de changement :

- **standard** : préapprouvé, parce que répété et maîtrisé. Le cycle mensuel en est l'exemple type : le CAB valide **la méthode et le calendrier annuel** une fois, puis reçoit une information ;
- **normal** : examiné avant. Une mise à niveau de version, un changement de serveur WSUS, une nouvelle GPO de redémarrage ;
- **urgent** : décidé par la RSSI, régularisé au CAB suivant.

Une demande de changement tient en six lignes : quoi, pourquoi, quand, sur quelles machines, comment on vérifie, **comment on revient en arrière**. La dernière est celle qu'on vous demandera.

## 24.4 Communiquer

Trois publics, trois messages. Le même texte envoyé à tous n'est lu par personne.

**Aux utilisateurs**, court, sans vocabulaire technique, avec ce qu'ils doivent faire :

```
Objet : Redémarrage de votre ordinateur avant vendredi

Une mise à jour de sécurité a été installée sur votre poste.
Merci de le redémarrer avant vendredi 18 h. Le soir, choisissez « Redémarrer » plutôt que « Mettre en veille ».
Sans action de votre part, il redémarrera seul vendredi soir : enregistrez votre travail.

Une question ? Le support : poste 1234
```


**Au support**, avant l'utilisateur : ce qui change, les symptômes déjà connus, le geste à faire, et la **phrase à noter dans le ticket** pour que les cas liés à la mise à jour se retrouvent ensemble.

**À la direction**, des conséquences plutôt que des détails : ce qui était menacé, ce qui est protégé, ce qui reste ouvert et la décision attendue.

> ⚠️ **Piège — Le message d'urgence qui ressemble à un hameçonnage**
>
> « Action immédiate requise, cliquez ici pour mettre à jour » : c'est mot pour mot ce qu'on apprend aux utilisateurs à ne pas croire. Pas de lien, pas de pièce jointe, un expéditeur habituel, et un renvoi vers l'intranet ou le numéro du support.

## 24.5 Des indicateurs qui font agir

Un indicateur utile provoque une décision quand il change. Cinq suffisent :

| Indicateur | Définition précise | Cible indicative | Si on la manque |
|---|---|---|---|
| **Conformité** | machines vues < 14 j, au niveau attendu, redémarrage compris, à J+22 | postes ≥ 95 %, serveurs 100 % hors dérogation | traiter la liste nominative |
| **Délai sur faille exploitée** | jours entre publication et 95 % du parc protégé | selon la politique | revoir la voie d'urgence |
| **Couverture** | machines de l'annuaire vues par WSUS | ≥ 98 % | chercher les absentes |
| **Muettes** | sans rapport depuis 14 jours | < 2 % | relance, nettoyage de l'annuaire |
| **Dette** | versions hors support + dérogations expirées | 0 | plan de remplacement |

La **couverture** est l'indicateur le plus souvent absent, et le plus important : une conformité de 99 % sur 80 % du parc est une mauvaise nouvelle bien présentée.

Se méfier aussi de la **moyenne**. Un délai moyen de 9 jours peut cacher 90 % des machines à 3 jours et 10 % à deux mois. Ce sont ces dernières qu'un attaquant trouvera. Le délai atteint par **95 % du parc** dit mieux la vérité.

## 24.6 Le bilan de cycle

Une page par mois, toujours la même, écrite à J+22 pendant que les souvenirs sont frais. Sa valeur vient de la répétition : au bout d'un an, les douze pages racontent ce qui bloque vraiment.

```
BILAN DE CYCLE — décembre 2026                                  Rédigé le 30/12/2026

1. Contenu       Cumulatives : KB…   OOB : oui, IIS (10/12)
                 Failles exploitées concernant le parc : …
2. Déroulé       Pilote : 16/12      Production : 23/12      Écart au calendrier : aucun
3. Conformité    Postes : … / …  (… %)     Serveurs : … / …  (… %)
                 Muettes : …    Redémarrages en attente > 3 j : …
4. Écarts        machine ou groupe — cause — responsable — date
5. Incidents     ce qui s'est passé, durée, cause, correctif
6. Décisions     dérogations accordées, prolongées, closes
7. À améliorer   UNE action, un nom, une date
```


La ligne 7 est limitée à **une** action. Une seule, réellement faite, vaut mieux que dix reportées de mois en mois.

> ✅ **Bonne pratique — Le retour d'expérience sans coupable**
>
> Après un incident, chercher ce qui a **permis** l'erreur plutôt que celui qui l'a commise. « Inès a approuvé le mauvais groupe » n'apprend rien. « La fenêtre d'approbation présélectionne la racine et personne ne relit » conduit à une vérification à deux pour la production.

## 24.7 Les prestataires et les postes qu'on ne gère pas

Une partie du parc échappe à l'équipe : machines d'un éditeur, équipements biomédicaux ou industriels, postes de prestataires, serveurs hébergés. Elles entrent dans la politique par le **contrat**. Trois clauses couvrent l'essentiel : le délai d'application des correctifs de sécurité, la **preuve** fournie chaque mois, et le droit d'isoler la machine si le délai n'est pas tenu. À défaut, il reste la segmentation réseau : une machine qu'on ne peut pas mettre à jour ne doit pas pouvoir parler à tout le monde.

> 🧵 **Fil rouge — Mercredi 5 août 2026**
>
> J+22 du cycle de juillet. Le bilan d'Inès tient sur une page, et sa ligne 7 dit : « Couverture : 47 machines absentes de WSUS en mars, 9 en août ; objectif 0 en octobre, Inès. » Au comité, le directeur des opérations demande pourquoi 95 % et pas 100 %. Claire laisse Inès répondre. « Parce que cette nuit, 60 postes étaient dans des sacs, en vacances. Je peux vous promettre 100 % des serveurs. Pour les postes, je vous promets de savoir lesquels manquent, et pourquoi. » Il note la phrase. La question ne reviendra plus.

> 📌 **À retenir**
>
> - Une politique courte, avec des délais tenables, une voie d'urgence et des exceptions datées.
> - Un seul responsable par activité ; des référents métier qui répondent par écrit.
> - Cycle mensuel = changement standard ; le CAB valide la méthode, pas chaque KB.
> - Cinq indicateurs, dont la couverture ; regarder les 95 %, pas la moyenne.
> - Un bilan d'une page par mois, une action d'amélioration à la fois.

---
