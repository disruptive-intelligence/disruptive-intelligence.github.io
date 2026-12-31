---
title: Chapitre 42 — Les données personnelles
source: Cyber/02 OSINT/Méthode & enquête/Manuel d'enquête de sécurité.md
note: Manuel d'enquête de sécurité
up:
- - Manuel d'enquête de sécurité
  - ../index.md
- - Partie X — Le cadre juridique
  - index.md
---

Une enquête est faite de noms, d'horaires, de messages et de témoignages. C'est donc un traitement de données personnelles, soumis au RGPD du premier jour jusqu'à la destruction du dossier. Beaucoup d'entreprises l'ont découvert tardivement.

## 42.1 Une décision à retenir

Le 1er décembre 2025, le Conseil d'État a examiné une enquête interne de TotalEnergies. Il en ressort deux idées. D'abord, l'employeur ne pouvait pas présenter ce traitement comme une **obligation légale**, puisque la loi n'impose pas l'enquête. Il doit donc s'appuyer sur une autre base, le plus souvent son **intérêt légitime**, et l'argumenter. Ensuite, une enquête ne fait pas obstacle, par principe, au **droit d'accès** du salarié à ses données. L'entreprise doit répondre, en masquant ce qui porterait atteinte aux droits d'autrui.[^ce-total]

## 42.2 Deux droits qui se croisent

On voit ici une apparente contradiction. Le juge du travail dit que le salarié n'a pas droit au **dossier d'enquête**. Le juge administratif dit qu'il a droit à **ses données**. Les deux sont vrais. Une demande d'accès ne donne pas automatiquement le rapport complet ni l'identité des témoins. Elle peut obliger à communiquer les passages qui parlent de la personne, après occultation. Écrivez donc chaque note en imaginant que l'intéressé pourrait la lire. Cette discipline améliore aussi la qualité des notes.

## 42.3 Ce qu'il faut préparer

La **finalité** est écrite dans le mandat. Le traitement figure au **registre**. Une **analyse d'impact** est à envisager, et souvent nécessaire pour un dispositif d'alerte ou une surveillance étendue. Les personnes sont **informées**. Pour une alerte professionnelle, le référentiel de la CNIL prévoit d'informer la personne visée dans un délai qui ne dépasse pas un mois, sauf exception justifiée, par exemple si cela compromettait gravement l'enquête.[^cnil-ref] On note alors la raison du report et la date à laquelle on réexaminera la question.

Les **données sensibles**, comme la santé, les opinions ou l'orientation sexuelle, appellent une prudence renforcée. On ne les écrit que si l'on ne peut pas faire autrement. Les données relatives aux **infractions** suivent un régime particulier : on décrit des faits, on évite les étiquettes. « A copié 312 fichiers » plutôt que « voleur ».

## 42.4 Combien de temps ?

Le même référentiel admet de garder les données d'une alerte jusqu'à la décision définitive, puis en archivage intermédiaire pour une durée proportionnée, et, si une procédure disciplinaire ou contentieuse est engagée, jusqu'à son terme ou à la prescription des recours.[^cnil-ref] Il n'y a pas de chiffre unique. On fixe une date dès la clôture, avec une personne chargée de détruire.

## 42.5 Répondre à une demande d'accès, pas à pas

Six semaines après une enquête, une personne écrit : « Je souhaite obtenir toutes les données que vous détenez sur moi. » Voici une façon de répondre sans paniquer.

On note la date, car le délai de principe est d'**un mois**. Il peut être prolongé de deux mois si la demande est complexe, à condition de le dire avant la fin du premier. On vérifie l'identité, sans réclamer une pièce inutile lorsque la personne écrit depuis une adresse connue. On recherche ce qui la concerne : le dossier d'enquête, ses courriels professionnels, son dossier de personnel. La Cour de cassation a jugé en juin 2025 que les courriels envoyés ou reçus par un salarié sur sa messagerie professionnelle sont des données personnelles auxquelles il peut demander l'accès.[^mess]

On relit ensuite chaque passage en se demandant ce qui révélerait un témoin ou un tiers. Remplacer un nom par « X » ne suffit pas si la phrase dit « la seule personne présente ce soir-là ». On occulte, on garde la liste de ce qui a été occulté et pourquoi, et l'on répond. Un refus global est presque toujours une erreur ; le Conseil d'État l'a rappelé dans l'affaire décrite plus haut.

[^ce-total]: Conseil d'État, [décision n° 498023](https://www.conseil-etat.fr/fr/arianeweb/CE/decision/2025-12-01/498023), 1er décembre 2025, *TotalEnergies SE*.
[^cnil-ref]: CNIL, [*Référentiel relatif aux dispositifs d'alertes professionnelles*](https://www.cnil.fr/sites/cnil/files/2023-07/referentiel_alertes_professionnelles.pdf), juillet 2023, points 62 à 69 et 91.
[^mess]: Synthèse de la jurisprudence, dont les arrêts *Nikon* (2001), *Cathnet-Science* (2005) et Cass. soc., 18 juin 2025, n° 23-19.022 : [*Contrôle de la messagerie du salarié*](https://www.donneespersonnelles.fr/controle-messagerie-salarie), 2026.
