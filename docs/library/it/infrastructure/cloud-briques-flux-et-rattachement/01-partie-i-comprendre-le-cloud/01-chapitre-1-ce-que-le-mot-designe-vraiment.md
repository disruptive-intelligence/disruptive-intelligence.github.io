---
title: Chapitre 1 — Ce que le mot désigne vraiment
source: IT/06 Infrastructure & architecture/Cloud/Cloud — briques, flux et rattachement.md
note: Cloud — briques, flux et rattachement
up:
- - Cloud — briques, flux et rattachement
  - ../index.md
- - Partie I — Comprendre le cloud
  - index.md
---

## 1.1 Une idée née d'un gaspillage

Un commerçant en ligne doit acheter assez de serveurs pour le jour le plus chargé de l'année. Le reste du temps, ils dorment. Au début des années 2000, Amazon connaissait bien ce problème, et avait surtout appris à résoudre un autre ennui : ses propres équipes perdaient des semaines à obtenir des machines. L'entreprise a donc construit des services internes que l'on commande par programme, sans parler à personne. En 2006, elle les a ouverts au public, avec un stockage nommé S3 et des machines virtuelles nommées EC2.

L'innovation ne se trouvait pas dans les serveurs. Elle se trouvait dans la *façon de les obtenir* : tout de suite, sans contrat à négocier, à l'heure, et par un simple appel informatique.

## 1.2 Cinq caractères

L'institut américain des normes, le NIST, a proposé en 2011 une définition qui fait toujours autorité[^c1-nist]. Un service mérite le nom de cloud s'il réunit cinq caractères.

Le **libre-service à la demande** : on obtient une ressource sans intervention humaine du fournisseur. L'**accès par le réseau** : on l'utilise à distance, avec des moyens standards. La **mise en commun** : les ressources servent plusieurs clients, séparés par des mécanismes logiques. L'**élasticité rapide** : on augmente et l'on réduit, parfois automatiquement. Le **service mesuré** : la consommation est comptée, et souvent facturée.

Cette liste est un excellent détecteur de discours creux. Un hébergeur qui livre un serveur en trois semaines sur bon de commande rend un service honorable, mais ce n'est pas du cloud. Une salle informatique interne où chaque équipe crée ses machines depuis un portail, avec des quotas et une refacturation, en est un.

## 1.3 Ce que le cloud n'est pas

Le cloud n'est pas un lieu vague. Vos données se trouvent sur des disques, dans un bâtiment, dans un pays, soumis à un droit.

![Technicien devant des baies fermées, sous des chemins de câbles bleus](../../../../assets/cloud-briques-flux-et-rattachement-baies.webp)

*Le cloud a un poids, des câbles et des portes qui ferment à clé. Ici, une salle de l'opérateur vietnamien CMC Telecom. Image : Daoducquan, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Data_Center_c%E1%BB%A7a_CMC_Telecom_%281%29.jpg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr).*

Il n'est pas une sauvegarde. Le fournisseur protège *son* infrastructure ; vos erreurs restent les vôtres.

Il n'est pas toujours moins cher. Il transforme une dépense d'investissement en dépense courante, et facture chaque oubli.

Il n'est pas « plus sûr » ni « moins sûr » en général. Le bâtiment d'un grand fournisseur est mieux gardé que presque toutes les salles d'entreprise. Un stockage ouvert par erreur à Internet y est aussi plus facile à créer.

Et il n'est pas une destination. Aucune organisation n'a besoin « d'aller dans le cloud ». Elle a besoin de tenir une charge, de livrer plus vite, de remplacer une salle vieillissante. Le cloud est parfois la bonne réponse.

## 1.4 D'où vient cette idée

L'idée de partager un ordinateur à distance est plus ancienne que le mot. Dans les années 1960, un ordinateur central servait des dizaines de personnes, chacune devant un terminal, et leur temps de calcul leur était facturé. L'informatique personnelle a ensuite placé la puissance sur le bureau, puis dans la salle de l'entreprise. Le cloud ramène une partie de cette puissance au loin, avec trois différences : le réseau est rapide presque partout, la virtualisation permet de découper finement les machines, et tout se commande par programme.

Cette histoire aide à relativiser. Le mouvement entre le centre et la périphérie n'est jamais terminé. Aujourd'hui même, l'usine garde des calculateurs près de ses machines, et les téléphones exécutent de petits modèles d'intelligence artificielle, pendant que d'autres calculs partent vers des bâtiments géants.

## 1.5 Pourquoi les organisations y vont vraiment

Les raisons annoncées et les raisons réelles diffèrent souvent. On annonce des économies. On cherche plutôt de la *vitesse* : obtenir un environnement en une heure au lieu de deux mois change la façon de travailler. On cherche aussi à ne plus renouveler une salle vieillissante, à trouver des services que l'on ne saurait pas construire, ou à compenser la difficulté de recruter des spécialistes du stockage et du réseau.

D'autres raisons sont moins avouables : suivre la mode, faire plaisir à un dirigeant, contourner un service informatique jugé trop lent. Cette dernière mérite d'être entendue. Quand des équipes ouvrent des comptes en cachette, elles signalent un besoin que personne n'a satisfait.

## 1.6 La question qui remplace toutes les autres

Devant tout projet, demandez : *qu'est-ce qui sera différent pour les utilisateurs ou pour l'équipe le lendemain de la mise en service ?* Si la réponse est « rien, mais ce sera dans le cloud », le projet n'a pas encore d'objectif. S'il en a un, le reste du cours vous aidera à choisir les moyens.

> **À retenir.** Le cloud est une manière d'obtenir et de consommer de l'informatique : à la demande, par programme et au compteur. Tout le reste en découle, y compris les ennuis.

[^c1-nist]: NIST, *The NIST Definition of Cloud Computing*, SP 800-145, 2011. https://csrc.nist.gov/pubs/sp/800/145/final
