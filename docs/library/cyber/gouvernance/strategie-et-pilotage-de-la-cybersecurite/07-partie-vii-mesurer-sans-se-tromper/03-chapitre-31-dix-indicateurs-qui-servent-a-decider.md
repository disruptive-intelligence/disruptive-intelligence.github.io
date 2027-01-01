---
title: Chapitre 31 — Dix indicateurs qui servent à décider
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Stratégie et pilotage de la cybersécurité.md
note: Stratégie et pilotage de la cybersécurité
up:
- - Stratégie et pilotage de la cybersécurité
  - ../index.md
- - Partie VII — Mesurer sans se tromper
  - index.md
---

## 31.1 Le tableau

| Indicateur | Question | Calcul | Piège |
|---|---|---|---|
| 1. Durée de reprise prouvée | Combien de temps serions-nous arrêtés ? | Durée du dernier test réel, par activité vitale | Présenter l'objectif à la place du test |
| 2. Accès extérieurs sans authentification forte | Reste-t-il une porte ? | Nombre et liste, d'après un relevé externe | Compter les utilisateurs au lieu des portes |
| 3. Délai de correction des failles exploitées | Sommes-nous plus rapides que l'attaquant ? | Médiane et 90e centile, systèmes exposés | La moyenne, ou les seuls postes connus |
| 4. Couverture réelle de la surveillance | Que ne voyons-nous pas ? | Machines surveillées / machines vues sur le réseau | Le dénominateur |
| 5. Attaques simulées détectées | La surveillance fonctionne-t-elle ? | Détectées / tentées, avec le délai | Simuler toujours la même |
| 6. Comptes d'administration permanents | Combien de clés du royaume circulent ? | Nombre, et nombre utilisé dans le mois | Oublier les comptes de service |
| 7. Âge des dérogations | Notre dette grossit-elle ? | Nombre de dérogations échues, âge de la plus vieille | Les renouveler automatiquement |
| 8. Fournisseurs vitaux vérifiés | Dépendons-nous d'inconnus ? | Vérifiés par une preuve depuis moins d'un an | Compter les questionnaires reçus |
| 9. Chantiers terminés selon leur définition | Exécutons-nous la stratégie ? | Terminés / promis à cette date | « En cours à 90 % » |
| 10. Signalements par les salariés | Nous parle-t-on ? | Nombre pour 100 personnes, délai de réponse | Récompenser le volume |

Dix suffisent pour l'équipe. Cinq suffisent pour la direction, et ce ne sont pas toujours les mêmes d'une année sur l'autre : en année 1, Ardelane présente les indicateurs 1, 2, 4, 7 et 9.

## 31.2 La fiche d'un indicateur

Chaque indicateur a une fiche d'une demi-page : la question, la formule exacte, la source des données, la personne qui le calcule, la fréquence, les seuils, ce que l'on fait quand un seuil est franchi, et ses limites connues. L'annexe B en donne un modèle.

La rubrique « ce que l'on fait » distingue un instrument de pilotage d'une décoration. Pour l'indicateur 2, la fiche d'Ardelane dit : « un accès sans authentification forte découvert est fermé sous 24 heures ; seule la direction générale peut accorder un délai ». Depuis, aucun délai n'a été demandé.

## 31.3 Le coût de la mesure

Un indicateur qui demande deux jours de travail manuel par mois coûte environ 8 K€ par an. On le calcule automatiquement, ou moins souvent, ou on l'abandonne. Et l'on supprime un ancien indicateur chaque fois que l'on en ajoute un.

## 31.4 Une fiche remplie

```text
INDICATEUR : Machines visibles de la surveillance
Question                Si un intrus arrive sur une machine au hasard, le verrons-nous ?
Formule                 machines qui ont envoyé un journal depuis 7 jours
                        / machines vues sur le réseau depuis 30 jours
Sources                 console du prestataire / relevé des commutateurs et du Wi-Fi
Calculé par             l'analyste, automatiquement   fréquence : chaque lundi
Seuils                  vert dès 95 %, orange dès 85 %, rouge au-dessous (fixés en janvier)
Si le seuil est franchi liste nominative à l'exploitation sous 24 h,
                        explication au comité si cela dure plus d'un mois
Indicateur jumeau       attaques simulées détectées
Limites connues         ne voit pas les machines éteintes ni les automates des ateliers,
                        suivis à part
```


La formule a fait l'objet de deux versions. Dans la première, une machine comptait comme surveillée dès que l'outil y était installé. L'analyste a remarqué que 70 postes avaient l'outil et n'envoyaient plus rien depuis des semaines. « Installé » est devenu « a envoyé un journal depuis 7 jours », et le taux a perdu quatre points en une nuit. La direction avait été prévenue la veille.

---
