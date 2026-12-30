---
title: Partie VII — Ce que cela implique
source: IT/08 Conteneurs & automatisation/Virtualisation/Virtualisation, conteneurs et automatisation.md
note: Virtualisation, conteneurs et automatisation
up:
- - Virtualisation, conteneurs et automatisation
  - index.md
---

### Chapitre 27 — Les coûts et les licences

#### 27.1 Ce que l'on paie vraiment

Le prix de l'hyperviseur n'est que la partie visible. Une plateforme coûte aussi des serveurs, du stockage, du réseau, de l'électricité, des sauvegardes, de la supervision, du support, de la formation et surtout du temps humain. Un produit gratuit qui exige une demi-journée de plus par semaine n'est pas gratuit.

L'automatisation suit la même logique. Écrire un playbook pour une tâche annuelle de dix minutes est un plaisir, pas une économie. L'écrire pour une tâche hebdomadaire, source d'erreurs, est un investissement. Et il existe une troisième raison, qui l'emporte souvent sur le temps gagné : pouvoir *reconstruire*.

#### 27.2 Les pièges des licences

La virtualisation complique les licences des logiciels qu'elle héberge. Windows Server se compte le plus souvent selon les cœurs *physiques* de l'hôte. Une fois tous ces cœurs couverts, l'édition Standard autorise deux VM, tandis que l'édition Datacenter n'en limite pas le nombre[^c27-win]. Certains éditeurs de bases de données vont plus loin et réclament une licence pour *tous* les hôtes où la VM pourrait se déplacer, même si elle ne le fait jamais.

Un petit cluster réservé à ce logiciel coûte alors moins cher qu'une licence étendue à toute la plateforme. On vérifie ce point *avant* de dessiner l'architecture, avec le contrat sous les yeux.

#### 27.3 La dépendance

Toute plateforme crée une dépendance, par ses formats, ses outils et les compétences qu'elle demande. Le rachat de VMware l'a rappelé à des milliers d'organisations. On ne peut pas l'éviter, mais on peut la *mesurer* : combien de temps et d'argent faudrait-il pour partir ? Si la réponse est « deux ans et un million », c'est une information utile à la direction, et un argument dans la négociation du prochain contrat.

[^c27-win]: Microsoft, *Windows Server 2025 Licensing Guidance*. https://www.microsoft.com/licensing/guidance/Windows-Server-2025


### Chapitre 28 — Les équipes et les responsabilités

#### 28.1 Des métiers qui se rapprochent

Autrefois, une équipe gérait les serveurs, une autre le réseau, une troisième le stockage, et les développeurs livraient un dossier. La virtualisation a fondu les trois premières dans une même console. Le code rapproche la quatrième.

Le mot **DevOps** désigne ce rapprochement. Ce n'est ni un outil ni un titre de poste, malgré les annonces d'emploi : c'est l'idée que ceux qui construisent et ceux qui exploitent partagent les mêmes objectifs et les mêmes nuits interrompues. **DevSecOps** y ajoute la sécurité, dès le début plutôt qu'à la veille de la mise en service.

Dans les grandes organisations, une **équipe plateforme** propose aux autres un service prêt à l'emploi : on demande une machine, une base ou un pipeline depuis un portail, avec les règles de sécurité déjà intégrées. Le chemin sûr devient ainsi le plus facile, ce qui vaut mieux que toutes les interdictions.

#### 28.2 Qui répond de quoi

Plus les couches se superposent, plus il devient facile de se renvoyer la responsabilité. Un tableau simple évite bien des malentendus :

| Sujet | Équipe plateforme | Équipe applicative | Sécurité |
|---|---|---|---|
| Correctifs des hôtes | Réalise | Informée | Vérifie |
| Correctifs dans la VM | Fournit les outils | Réalise | Vérifie |
| Reconstruction des images | Fournit la base à jour | Réalise | Vérifie |
| Sauvegarde et test de restauration | Réalise | Valide le résultat | Vérifie |
| Droits sur la plateforme | Propose | Demande | Approuve |
| Flux entre services | Met en œuvre | Déclare | Approuve |
| Pipeline | Fournit le modèle | Utilise | Fixe les contrôles |

La ligne la plus souvent vide, dans la réalité, est la troisième. Chacun croit que l'autre reconstruit les images.

#### 28.3 Avancer par étapes

Tout transformer d'un coup échoue presque toujours. Une progression raisonnable ressemble à ceci :

1. Mettre de l'ordre dans l'existant : inventaire, propriétaires, sauvegardes testées.
2. Isoler l'administration et séparer les comptes.
3. Mettre dans Git les scripts et configurations qui existent déjà.
4. Créer des modèles à jour et cesser d'installer à la main.
5. Automatiser *une* tâche fréquente et pénible, jusqu'au bout.
6. Décrire avec OpenTofu les *nouvelles* ressources, sans toucher aux anciennes.
7. Mettre en place un pipeline pour une application volontaire.
8. Étendre ce qui a fonctionné, abandonner ce qui a déçu.

Les conteneurs et Kubernetes trouvent leur place à partir de la septième étape, *si* le besoin existe. Une organisation peut s'arrêter à la sixième et avoir beaucoup progressé.


### Chapitre 29 — Les tendances à suivre

Plusieurs mouvements se dessinent à la fin de 2026, avec des certitudes inégales.

La **diversification des hyperviseurs** est déjà une réalité. Les solutions fondées sur KVM progressent, et les compétences suivent. Les prochaines années diront si les économies espérées ont résisté aux coûts de migration.

La **réunion des VM et des conteneurs** sur une même plateforme avance, portée par Kubernetes. Elle convient aux grandes équipes, plus rarement aux petites.

L'**intelligence artificielle** modifie les deux bouts de la chaîne. Elle demande des hôtes équipés de cartes graphiques, partagées entre plusieurs machines. Elle écrit aussi une part croissante des playbooks et des pipelines. Ce code généré paraît souvent correct, tout en ouvrant un accès trop large ou en appelant un module qui n'existe pas. La relecture et l'essai à blanc deviennent donc plus importants, non moins.

La **confidentialité pendant le traitement**, avec des VM chiffrées en mémoire, passe peu à peu de l'exception à l'option courante chez les fournisseurs de cloud.

Enfin, la **souveraineté** pèse dans les choix. Où sont exécutées les machines, qui peut y accéder, quel droit s'applique ? Ces questions appartiennent au cours sur le cloud, qui prend la suite de celui-ci.

> **À retenir.** Les outils changeront. Les idées restent : décrire ce que l'on veut, le relire, l'appliquer automatiquement, vérifier l'écart et savoir reconstruire.


## Conclusion

Revenons à HELIOMED. Ses quarante serveurs physiques sont devenus une plateforme, puis des fichiers dans un dépôt. Elle a gagné en vitesse et en souplesse. Elle a aussi découvert qu'un seul compte pouvait désormais tout arrêter, qu'une sauvegarde non testée ne valait rien et qu'un pipeline méritait autant d'attention qu'un serveur.

La ligne qui relie toutes ces techniques est l'*abstraction*. Chaque couche cache la précédente et rend service, tant que l'on se souvient qu'elle existe. Le conteneur repose sur un noyau, le noyau sur une VM, la VM sur un hôte, l'hôte sur un disque et une alimentation électrique. Le jour où tout s'arrête, la personne la plus précieuse est celle qui sait redescendre l'escalier.
