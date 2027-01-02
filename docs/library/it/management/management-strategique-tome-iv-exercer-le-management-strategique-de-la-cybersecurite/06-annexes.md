---
title: Annexes
source: IT/10 Management & stratégie/Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité.md
note: Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité
up:
- - Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité
  - index.md
---

*Les modèles de ce tome servent à exercer une fonction de sécurité. Ils prolongent ceux des trois premiers, qu'ils ne répètent pas : la note de décision est à l'annexe D, le registre des désaccords à l'annexe G.*


## Annexe L — Le mandat, les services et le portefeuille

### L.1 Le mandat

**Vierge.**

| Objectif de l'entreprise | Ce qui peut l'empêcher | Résultat attendu de la sécurité | Ce que la **direction** doit décider |
|---|---|---|---|
| | | | |

*Complétez par :* les moyens ; ce que le responsable peut décider seul, y compris couper un accès ; le seuil de perte au-dessus duquel le comité tranche ; la date de réexamen ; une signature.

**Rempli, extrait.** *Objectif :* produire et dépanner. *Empêchement :* un arrêt général de plusieurs jours. *Résultat :* redémarrer la production en moins de quatre jours, prouvé par un exercice. *La direction décide :* quels systèmes passent en premier. *Seuil :* 500 k€ de perte possible. *Moyens :* 7 personnes, 620 k€ par an.

**Erreur fréquente.** « Protéger le système d'information ». Aucune direction ne peut dire si c'est fait.

### L.2 La fiche d'un service de sécurité

**Vierge.** *Nom, dans les mots du demandeur. Pour qui. Ce qu'il obtient, en combien de temps. Ce qu'il doit fournir. Ce qui n'est pas compris. En urgence. Comment nous saurons que c'est utile. Jours par an.*

**Rempli : accès d'un prestataire.** *Pour* l'usine et les services clients. *Obtient* un accès nominatif en 5 minutes s'il est connu, en 24 h sinon. *Fournit* un responsable nommé et une date de fin. *Non compris :* les comptes partagés. *Urgence :* accès de secours, relu le lendemain. *Utile si* moins d'une demande sur vingt nous contourne. *Coût :* 120 jours par an.

**Erreur fréquente.** Un catalogue de trente services, alors que l'équipe en tient cinq.

### L.3 La fiche d'un investissement de sécurité

**Vierge.**

| Ligne | Contenu |
|---|---|
| Ce que l'entreprise ne pourra plus subir, ou pourra faire | |
| Coût complet par an, temps interne compris | |
| Dommage évité si l'événement survient | |
| **Seuil :** coût ÷ dommage évité | |
| Ce qu'il faut pour que cela fonctionne | |
| Ce qui subsiste si l'on refuse, et qui l'accepte, jusqu'à quand | |

**Rempli : séparation du réseau de l'usine.** *Capacité :* un arrêt reste local, et la production redémarre en quatre jours au lieu de dix. *Coût :* 50 k€ par an, une fois l'investissement étalé. *Dommage évité :* six jours à 160 k€, soit 960 k€. *Seuil :* 50 ÷ 960 = **5,2 % par an**, environ une fois en dix-neuf ans. *Question au comité :* « Pensez-vous que cela puisse nous arriver plus souvent ? » *Condition :* que l'usine sache travailler coupée du reste, et l'ait essayé. *Fragilité :* avec sept jours d'arrêt au lieu de quatre, le seuil passe à 10,4 %. *En cas de refus :* risque accepté par Pierre Vasseur, revu sous six mois.

**Erreurs fréquentes.** Additionner des dommages qui ne surviendraient pas ensemble. Annoncer un « retour sur investissement » de la sécurité à la décimale. Faire accepter le risque par celui qui le signale.


## Annexe M — Tenir un poste

### M.1 Le registre du provisoire

**Vierge.**

| Mesure temporaire ou exception | Pourquoi | Propriétaire | Compensation | Date de fin | Budget d'extinction | Reports |
|---|---|---|---|---|---:|---:|
| | | | | | | |

**Rempli.** Voir l'atelier 15 : cinq lignes, 45 k€ d'extinction votés le jour même. *Règle :* au deuxième report, la ligne remonte au directeur général.

**Erreur fréquente.** Une date de fin sans argent pour l'atteindre.

### M.2 La décision datée, en crise

**Vierge.** *Il est … h. Nous savons … Nous supposons … Nous décidons … Jusqu'à … h. Nous changerons si … Décidé par … Noté par …*

**Rempli.** *Il est 7 h. Nous savons que Numeria a un incident. Nous supposons qu'un compte peut atteindre nos systèmes. Nous coupons la liaison et passons le dépannage sur papier. Jusqu'à 11 h 15. Nous changerons si un hôpital ne peut pas être dépanné autrement. Décidé par Pierre Vasseur, avec Hélène Fabre. Noté par Salomé Viguier.*

**Erreur fréquente.** Une décision sans heure de fin.

### M.3 Le plan des cent premiers jours

**Vierge.**

| Période | Je dois comprendre | Je dois vérifier, preuve à l'appui | Je dois décider | Je dois dire, et à qui |
|---|---|---|---|---|
| Jours 1 à 30 | | | | |
| Jours 31 à 60 | | | | |
| Jours 61 à 100 | | | | |

*Engagements hérités :* dix lignes, chacune avec *ce que dit le dossier, ce que je constate, ce que j'en fais*.

**Rempli : nouveau responsable de la sécurité d'HELIOMED.**

| Période | Comprendre | Vérifier | Décider | Dire |
|---|---|---|---|---|
| 1 à 30 | Vingt entretiens, dont sept avec ceux qui subissent nos règles | Sauvegardes : 5 systèmes sur 7 ; 23 exceptions | Rien d'irréversible | Au CSE : l'engagement manqué, et la nouvelle date |
| 31 à 60 | Ce que Pierre Vasseur attend, et redoute | La demande client restée 31 jours sans réponse | Supprimer le questionnaire fournisseur pour 70 % des achats | À tous : « voici ce que j'ai entendu » |
| 61 à 100 | Qui, dans l'équipe, veut faire autre chose | Les deux systèmes non restaurés | Trois priorités, trois arrêts | Au comité : une page |

**Rempli : ingénieur référent, sans équipe.**

| Période | Comprendre | Vérifier | Décider | Dire |
|---|---|---|---|---|
| 1 à 30 | Dix conversations | Ce que mon responsable attend, en trois phrases | — | « Voici ce que je ne ferai pas » |
| 31 à 60 | Qui décide vraiment | Un irritant réel | Le résoudre | À l'équipe aidée |
| 61 à 100 | À qui parler si l'on ne m'écoute pas | L'effet de l'essai | Une seule proposition | À mon responsable : trois heures par semaine |

**Erreurs fréquentes.** Un plan prêt le premier jour. Aucune rencontre avec ceux qui subissent les règles. Critiquer le prédécesseur.

### M.4 La grille de soutenance

Elle se trouve dans l'atelier 16, avec un barème sur 100 points, les trois fiches de rôle et la variante à réaliser seul. Elle convient à n'importe quel dossier : remplacez les questions sur *Veille* par les trois questions que vous redoutez (chapitre 78).
