---
title: Chapitre 5 — Les mots de la reprise
source: Cyber/08 Gouvernance & résilience/Résilience/Résilience au rançongiciel.md
note: Résilience au rançongiciel
up:
- - Résilience au rançongiciel
  - ../index.md
- - Partie II — Décider ce qu'IL faut sauver
  - index.md
---

Cinq ou six termes reviennent dans toutes les réunions, et chacun les emploie à sa façon. Les fixer évite des malentendus qui coûtent cher le jour venu.

## 5.1 Continuité, reprise, résilience

La **continuité d'activité** désigne la capacité à poursuivre l'essentiel *pendant* la perturbation, y compris sans informatique. Un hôpital qui repasse au papier fait de la continuité. La **reprise d'activité** désigne le retour des moyens perdus. Redémarrer le dossier patient, c'est de la reprise. L'une permet d'attendre l'autre.

La **résilience** englobe les deux et y ajoute ce qui se passe avant et après : encaisser le choc, tenir, revenir, puis en sortir transformé. Le mot est devenu un slogan, ce qui est dommage, car il porte une idée juste. On ne promet plus que l'attaque échouera. On s'organise pour qu'elle ne soit pas fatale.

Les plans correspondants s'abrègent en **PCA** et **PRA**. Leur versant informatique s'appelle PCI et PRI. Dans une petite structure, un seul document de quinze pages fait très bien l'affaire.

## 5.2 Les deux durées

La **durée maximale d'interruption admissible**, ou DMIA, répond à la question : au bout de combien de temps l'arrêt devient-il inacceptable ? On l'appelle plus souvent *RTO*, pour *Recovery Time Objective*.

La **perte de données maximale admissible**, ou PDMA, répond à une autre : combien de travail acceptons-nous de refaire ? C'est le *RPO*, *Recovery Point Objective*. Une sauvegarde chaque nuit entraîne une perte possible de vingt-quatre heures.

Ces deux durées se décident. Elles relèvent des métiers et de la direction, parce qu'elles traduisent un coût. L'informatique dit ensuite ce qu'elle sait tenir, et à quel prix.

## 5.3 La durée oubliée

Dans un sinistre classique, l'horloge du RTO démarre avec la panne. Dans une attaque, on ne restaure pas tout de suite. Il faut d'abord contenir, comprendre par où l'intrus est passé, trouver une sauvegarde saine et préparer un endroit propre. Ce délai incompressible n'apparaît dans presque aucun plan.

Certains auteurs lui donnent un nom, *Mean Time to Clean Recovery*, le temps moyen de reprise **propre**. L'étiquette importe peu. Il faut retenir que le délai réel est la somme de quatre morceaux :

```mermaid
flowchart LR
    A["Contenir<br/>et comprendre"] --> B["Préparer<br/>un endroit sain"]
    B --> C["Transférer<br/>les données"]
    C --> D["Vérifier, relier,<br/>rouvrir"]
```


Un plan qui annonce « quatre heures » a presque toujours mesuré le troisième morceau seul, sur une machine, un jour calme.

## 5.4 Remédiation

L'ANSSI emploie le mot **remédiation** pour le projet entier : reprendre le contrôle d'un système compromis et rétablir un fonctionnement suffisant. Elle le découpe en quatre activités, l'endiguement, l'éviction, l'éradication et la reconstruction, que l'on retient sous le sigle E3R.[^t0-5] L'**endiguement** freine l'attaquant. L'**éviction** le chasse du cœur de confiance, c'est-à-dire de l'administration. L'**éradication** élimine ses restes dans l'ensemble du système. La **reconstruction** court pendant toute la durée du projet, puisqu'il faut bâtir ce dont les trois autres ont besoin.

Le guide distingue aussi trois ambitions, entre lesquelles la direction doit choisir :

- **Scénario 1**, restaurer au plus vite les services vitaux. On retire les accès connus de l'attaquant et on rétablit un noyau minimal. C'est rapide, et le risque de rechute reste élevé.
- **Scénario 2**, reprendre le contrôle du système. On élimine l'intrus et on corrige les faiblesses les plus exploitées.
- **Scénario 3**, saisir l'occasion pour établir une maîtrise durable. On reconstruit autrement, en acceptant que cela prenne plus de temps.

Beaucoup d'organisations annoncent le troisième et exécutent le premier. Mieux vaut choisir le premier en le sachant, avec une date pour passer au deuxième.

[^t0-5]: ANSSI, [*Cyber attacks and remediation: remediation of Active Directory Tier 0*](https://messervices.cyber.gouv.fr/documents-guides/cyber-attacks-remediation-remadation-of-active-directory-tier-0.pdf), version 1.0, mars 2025.

---
