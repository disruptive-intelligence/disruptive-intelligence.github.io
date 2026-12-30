---
title: Chapitre 35 — Maîtriser les coûts
source: IT/06 Infrastructure & architecture/Cloud/Cloud — briques, flux et rattachement.md
note: Cloud — briques, flux et rattachement
up:
- - Cloud — briques, flux et rattachement
  - ../index.md
- - Partie V — Concevoir
  - index.md
---

## 35.1 Pourquoi la facture surprend

Dans une salle interne, la dépense passe par une commande et trois signatures. Dans le cloud, elle passe par un clic. Cette liberté est l'avantage du modèle, et la cause de ses dérapages.

Le gaspillage a des formes bien connues : des machines d'essai allumées la nuit et le week-end ; des disques orphelins, restés après la suppression de leur machine ; des machines deux fois trop grandes ; des journaux conservés pour toujours ; des adresses réservées et inutilisées ; des copies de copies.

## 35.2 L'ordre qui marche

1. **Voir.** Étiqueter, répartir la facture par application, montrer à chaque équipe ce qu'elle dépense.
2. **Supprimer.** Tout ce qui ne sert à personne. C'est souvent le plus gros gain.
3. **Éteindre.** Les environnements d'essai hors des heures ouvrées : une machine allumée cinquante heures par semaine au lieu de cent soixante-huit coûte 70 % de moins.
4. **Réduire.** Ajuster les tailles aux usages mesurés.
5. **S'engager.** Prendre des remises sur un à trois ans, *seulement* pour ce qui reste après les étapes précédentes.
6. **Repenser.** Passer en service géré, déplacer les données froides, revoir les flux.

Beaucoup commencent par la cinquième étape. Ils s'engagent alors pour trois ans sur leur gaspillage.

## 35.3 Comparer honnêtement

« Le cloud coûte deux fois plus cher que nos serveurs. » « Le cloud nous a fait économiser 40 %. » Les deux phrases sont généralement fausses, parce que les périmètres diffèrent.

Du côté interne, on compte les serveurs, mais aussi la salle, l'électricité, la climatisation, les licences, les contrats, le renouvellement, le stock de pièces et *les personnes*. Du côté du cloud, on compte les services, le transfert, la formation, la double exploitation pendant la migration et *les personnes*, car elles restent nécessaires.

Le résultat dépend de la forme du besoin. Une charge stable, prévisible et déjà bien exploitée est souvent moins chère en interne. Une charge variable, nouvelle ou incertaine l'est souvent dans le cloud. Quelques entreprises font d'ailleurs le chemin inverse et *rapatrient* des charges stables. Ce n'est ni un échec ni une mode, mais un calcul.

## 35.4 Une revue de coûts en une heure

Chaque mois, HELIOMED réunit pendant une heure la plateforme, deux équipes d'application et une personne des finances. L'ordre du jour ne change jamais.

1. Les cinq plus fortes hausses, avec une explication pour chacune.
2. Les dépenses sans étiquette. Au début, elles représentaient 35 % du total ; elles sont tombées à 3 %.
3. Les ressources inutilisées trouvées par l'outil, avec un nom en face.
4. La prévision jusqu'à la fin de l'année.
5. Une seule action par équipe, vérifiée le mois suivant.

La réunion ne cherche pas de coupables. Une équipe qui a peur de cette heure cachera ses dépenses, ce qui est la pire des économies.

## 35.5 Les engagements, avec prudence

Un engagement d'un à trois ans réduit fortement le prix d'une ressource. Il transforme aussi une dépense souple en dépense fixe, c'est-à-dire qu'il retire au cloud une partie de son intérêt.

On ne couvre donc que le socle stable, visible sur le graphique : la hauteur en dessous de laquelle la consommation n'est jamais descendue pendant six mois. Beaucoup d'équipes visent environ 70 % de ce socle, puis ajustent. On préfère les formules souples, applicables à plusieurs types de machines, même si leur remise est un peu plus faible. Et l'on inscrit la date de fin dans un calendrier partagé.

## 35.6 Les licences, second compteur

Le prix d'une machine comprend parfois une licence de système ou de base de données. On peut aussi, dans certains cas, réutiliser ses propres licences. Les règles sont complexes, changent souvent et diffèrent selon le fournisseur. Une erreur se découvre lors d'un audit, avec un rappel important.

On confie donc ce sujet à une personne identifiée, qui conserve la preuve de chaque droit. Pour certains logiciels, la licence dépasse le prix de la machine, et décide à elle seule du choix de la plateforme.

> **À retenir.** Le coût est une propriété de l'architecture, au même titre que la sécurité. On le conçoit, on ne le constate pas.
