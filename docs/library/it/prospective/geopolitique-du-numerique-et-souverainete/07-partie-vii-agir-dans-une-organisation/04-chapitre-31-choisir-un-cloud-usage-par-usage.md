---
title: Chapitre 31 — Choisir un cloud, usage par usage
source: IT/09 Technologies & prospective/Géopolitique du numérique et souveraineté.md
note: Géopolitique du numérique et souveraineté
up:
- - Géopolitique du numérique et souveraineté
  - ../index.md
- - Partie VII — Agir dans une organisation
  - index.md
---

## 31.1 Sortir du tout ou rien

« Faut-il quitter les Américains ? » est une question sans réponse utile. Une organisation a des dizaines d'usages aux exigences différentes. Le site public de documentation d'Hélianthe peut être chez n'importe qui. Les données de ses pompes, reliées à des patients, demandent autre chose.

On classe donc les usages en trois groupes.

| Groupe | Exemples | Exigence raisonnable |
|---|---|---|
| **A. Sensible ou vital** | Données de santé, secrets de fabrication, identité, sauvegardes | Fournisseur hors de portée des lois étrangères, clés maîtrisées, plan de sortie testé |
| **B. Important** | Messagerie, fichiers, gestion | Réversibilité sérieuse, solution de secours, chiffrement quand c'est possible |
| **C. Courant** | Site vitrine, outils ponctuels, essais | Le meilleur rapport qualité-prix, avec les règles de base |

L'erreur la plus coûteuse consiste à tout placer en A. La deuxième, à ne rien y mettre.

## 31.2 Comparer honnêtement

Un fournisseur européen couvre très bien les machines virtuelles, le stockage, les bases de données courantes et les conteneurs. Il propose moins de services avancés, moins de régions dans le monde, parfois moins d'outils de sécurité intégrés. Un géant offre un catalogue immense et un niveau de sécurité élevé, avec les risques étudiés dans ce cours.

**La sécurité fait partie de la comparaison.** Quitter un service bien tenu pour l'installer soi-même sans équipe, sur un serveur mal mis à jour, échange un risque rare contre un risque quotidien. Un rançongiciel ne demande pas la nationalité de l'hébergeur.

## 31.3 Répartir, mais pas n'importe comment

Le **multicloud** consiste à employer plusieurs fournisseurs. Le mot recouvre deux choses.

*Répartir des usages différents* chez des fournisseurs différents est simple et utile. La messagerie chez l'un, les sauvegardes chez l'autre : une coupure n'emporte pas tout.

*Faire tourner la même application chez deux fournisseurs à la fois* est complexe et cher. Il faut deux jeux de compétences, et n'employer que les services communs aux deux. À réserver aux rares cas où une heure d'arrêt est inacceptable.

La première forme suffit à la plupart. Et s'il ne fallait retenir qu'un geste : **une copie des sauvegardes chez un fournisseur différent, sous un droit différent, avec des clés à soi.** Cela coûte peu et répond à la moitié des scénarios.

## 31.4 Le cas de la bureautique

La suite de bureautique et de messagerie est l'usage où le verrou est le plus fort, parce qu'il tient aux habitudes. Les solutions européennes ou libres existent : Nextcloud, openDesk, La Suite de l'État français, LibreOffice, OnlyOffice, et plusieurs messageries professionnelles. Les retours du chapitre 18 montrent une migration possible en deux à cinq ans, avec un effort d'accompagnement.

Une voie intermédiaire convient à beaucoup : garder la suite en place, sortir les usages sensibles, et disposer d'une messagerie de secours déjà installée et connue des équipes.

> **À retenir.** On décide usage par usage. Peu de choses méritent l'exigence maximale. La sécurité quotidienne entre dans la comparaison. Le premier geste est une sauvegarde chez un autre fournisseur, sous un autre droit, avec ses propres clés.

---
