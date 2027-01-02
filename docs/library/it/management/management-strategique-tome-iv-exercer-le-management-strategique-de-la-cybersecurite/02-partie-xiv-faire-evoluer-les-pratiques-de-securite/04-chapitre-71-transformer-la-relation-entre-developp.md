---
title: Chapitre 71 — Transformer la relation entre développement et sécurité
source: IT/10 Management & stratégie/Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité.md
note: Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité
up:
- - Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité
  - ../index.md
- - Partie XIV — Faire évoluer les pratiques de sécurité
  - index.md
---

## 71.1 1 940 alertes

M38. L'an dernier, la sécurité a offert à l'équipe produit de Nantes un outil d'analyse de code. Il affiche **1 940 alertes**. Yann Prigent vous montre le tableau de bord : personne ne l'a ouvert depuis quatre mois.

*« On a essayé. Sur les vingt premières, dix-sept ne servaient à rien. Et pour avoir un avis de votre équipe, il faut neuf jours. On livre tous les quinze jours. »*

Il ne se plaint pas. Il constate. Par où commencez-vous ?

## 71.2 Trois relations possibles

| | La sécurité… | Effet habituel |
|---|---|---|
| **Contrôle final** | Examine avant la mise en service | Découvre tard ; on négocie des dérogations |
| **Transfert** | Donne des outils et des règles aux développeurs, et s'en va | Alertes ignorées, sentiment d'abandon |
| **Service** | Rend le chemin sûr plus facile que l'autre, aide sur les cas difficiles | Exige de savoir construire, et de tenir des délais |

Le mot d'ordre *« la sécurité est l'affaire de tous »* a souvent servi à passer de la première ligne à la deuxième. On a fait glisser le travail vers des gens déjà chargés, sans temps ni formation.

La troisième demande que l'équipe de sécurité se comporte comme un fournisseur interne, avec de vrais utilisateurs (chapitre 65). Son arme n'est plus le refus. C'est le **chemin tout tracé** : un modèle de projet où les bons réglages sont déjà faits.

## 71.3 Automatiser ce qui s'y prête

Une machine vérifie bien ce qui est **clair, fréquent et sans contexte**. Elle juge mal ce qui dépend d'une intention.

| Question | Qui répond | Conséquence |
|---|---|---|
| Un mot de passe est-il écrit dans le code ? | Machine | Bloque, tout de suite |
| Un composant a-t-il une faille connue **et exploitée** ? | Machine | Bloque |
| … une faille connue, sans exploitation ? | Machine | Ouvre un ticket, délai de 30 jours |
| Ce composant provient-il de la source prévue ? | Machine | Bloque |
| Un infirmier peut-il voir les pompes d'un autre hôpital ? | Humain, avec un scénario | Discussion à la conception |
| Que se passe-t-il si la connexion coupe pendant une mise à jour ? | Humain, avec le produit | Essai dédié |

Trois contrôles bloquants seulement. Un blocage a une valeur s'il est **presque toujours justifié**. À la deuxième fausse alerte, on cherche le contournement. Le tome II l'a montré avec l'IA de tri : ce qui compte est la part des alertes qui sont vraies.

Les 1 940 alertes ? On en a supprimé 1 100, sur du code abandonné ou des règles sans intérêt. On en a regroupé 690 en douze corrections communes. Il en restait 150, triées en deux après-midi, à trois, avec un développeur. **Neuf étaient sérieuses.** Elles ont été corrigées dans le mois. Elles étaient là depuis un an, au milieu des autres.

## 71.4 L'avis, avant le code

Neuf jours pour un avis écrit : on ne gagne rien à écrire plus vite. On change le moment. Un membre de la sécurité assiste à la réunion où l'on décide ce que l'on va construire, une heure toutes les deux semaines. Quatre questions suffisent souvent, inspirées de la modélisation de la menace : *qu'est-ce qu'on construit ? qu'est-ce qui peut mal tourner ? qu'est-ce qu'on fait ? est-ce que c'était suffisant ?*[^c71-shostack]

La plupart des sujets se règlent là, à l'oral, et se notent en trois lignes. L'avis écrit reste pour ce qui touche la pompe ou des données de patients.

Il faut admettre un point désagréable : pour tenir ce rythme, la personne envoyée doit savoir lire du code et comprendre le produit. Une connaissance des normes ne suffit pas. HELIOMED a donc détaché une ingénieure de Nantes, deux jours par semaine, dans l'équipe de Claire. Elle traduit dans les deux sens.

## 71.5 Les exceptions

Un vendredi, un contrôle bloque une livraison urgente. Le composant a une faille exploitée ; Yann assure que la fonction touchée n'est pas utilisée. Trois possibilités : l'équipe passe outre en silence ; elle attend lundi ; ou elle demande une **exception**, accordée en moins de deux heures, avec un nom, une raison et une date de fin à quatorze jours. Passé ce délai, le blocage revient tout seul.

Le circuit d'exception est donc une partie du service. S'il est lent, les gens apprendront à l'éviter. On suit deux nombres : le délai de réponse et les motifs récurrents. Un même motif trois fois de suite signale un mauvais contrôle.

Pour un dispositif médical, une limite s'ajoute : un défaut qui pourrait toucher un patient ne se traite pas par une exception de sécurité. Il passe par l'évaluation réglementaire d'Hélène Fabre.

## 71.6 Mesurer la relation

| Mesure | M38 | M44 |
|---|---:|---:|
| Délai médian entre l'idée et la livraison | 12 jours | 10 jours |
| Attente d'un avis de sécurité | 9 jours | 1,5 jour |
| Blocages automatiques contestés avec raison | — | 6 % |
| **Défauts sérieux ouverts depuis plus de 30 jours** | 9 | 1 |
| Contournements repérés | 14 | 3 |
| Projets utilisant le chemin tout tracé | 0 | 7 sur 11 |

Regardez ensemble la première et la quatrième ligne. Si les livraisons accéléraient pendant que les vieux défauts s'accumulent, on aurait acheté de la vitesse à crédit. Si les défauts disparaissaient et que les livraisons s'arrêtaient, on aurait gagné une forteresse vide.

Le **nombre** de vulnérabilités trouvées ne figure pas dans ce tableau. Il augmente quand on cherche mieux.

```mermaid
flowchart TD
    I["Idée"] --> Q["Une heure ensemble,<br/>quatre questions"]
    Q --> M["Chemin tout tracé :<br/>modèle, composants, réglages"]
    M --> C["Trois contrôles bloquants,<br/>en moins de dix minutes"]
    C --> D{"Bloqué ?"}
    D -- non --> L["Livrer"]
    D -- oui --> K{"Justifié ?"}
    K -- oui --> R["Corriger"]
    K -- non --> E["Exception sous deux heures,<br/>quatorze jours, et corriger le contrôle"]
    R --> C
    E --> L
    L --> O["Regarder en service<br/>ce que l'on n'avait pas prévu"]
    O --> Q
```


*Une exception déclenche deux actions : on laisse passer, et l'on améliore le contrôle.*

## 71.7 Une méthode : vingt alertes, à deux

Une séance de deux heures, avec un développeur. Prenez vingt alertes au hasard. Pour chacune : *est-ce vrai ? est-ce grave ici ? qu'est-ce qui l'aurait empêchée ?* Comptez. Si moins de la moitié sont utiles, réglez l'outil avant de demander quoi que ce soit à l'équipe. La troisième question produit la suite du programme : neuf fois sur dix, un réglage par défaut aurait suffi. Mesurez-le chez vous, c'est une impression de terrain.

**Là où la méthode se retourne.** Un chemin tout tracé peut enfermer : prévoyez le droit d'en sortir, avec ses conséquences. Une équipe qui livre très bien peut aussi livrer la mauvaise chose ; la sécurité n'y voit rien. Et le détachement d'une ingénieure crée une dépendance envers une seule personne. Chez Atelier Martin, le logiciel du configurateur est développé par un indépendant. Le patron ne lira jamais son code. Il a demandé trois choses au contrat : où sont les mots de passe, qui corrige en combien de jours, et une copie du code chaque mois chez son notaire. Le développeur a répondu que personne ne lui avait jamais posé ces questions.

## 71.8 Exercice : la règle des zéros

Une direction impose : « zéro vulnérabilité critique ou élevée avant toute livraison ». Après trois mois : délai de livraison passé de 8 à 27 jours ; 240 vulnérabilités signalées, dont 31 atteignables dans le produit ; 5 exploitées quelque part dans le monde ; 19 livraisons faites « en mode urgence », sans contrôle.

**À produire :** l'effet réel de la règle, une règle de remplacement et la façon de la présenter à la direction.

??? success "Corrigé"

    *Effet.* L'équipe consacre le même effort aux 240, alors que 31 seulement peuvent nuire. Les 19 livraisons en urgence échappent à tout contrôle : la règle la plus stricte a créé le chemin le moins sûr. Et pendant les 27 jours, les corrections utiles attendent comme le reste.

    *Règle.* Bloquant : atteignable **et** exploitée, ou touchant la sécurité d'une personne. Trente jours : atteignable, sans exploitation connue. Regroupé chaque trimestre : le reste. L'urgence garde les trois contrôles automatiques, sans exception.

    *À la direction.* « Nous voulions zéro risque. Nous avons obtenu dix-neuf livraisons sans aucun contrôle et des corrections qui attendent 27 jours. Je propose de traiter plus vite ce qui est dangereux, et de l'écrire. Voici ce que nous laissons passer, avec sa date limite. »

    Dire que 5 sur 240 doivent bloquer n'est juste que si les cinq sont parmi les 31. Le dossier ne le précise pas : vérifiez-le.

    **Erreur fréquente.** Garder la règle et ajouter du personnel pour traiter les 240.

## 71.9 À retenir

Transférer des outils et des alertes n'aide personne. On offre un chemin où le choix sûr est déjà fait. On automatise ce qui est clair et fréquent, on discute du reste avant le code. Peu de blocages, presque toujours justifiés. L'exception rapide fait partie du service. On suit ensemble la vitesse et l'âge des défauts sérieux.

**Question de transfert.** Sur vos vingt dernières alertes, combien ont changé quelque chose ?

**Pour continuer.** Chapitre 39 pour l'exploitation, chapitre 65 pour l'offre de service. Côté technique, [Chaîne logicielle et CI-CD](../../../../cyber/hardening/chaine-logicielle-et-ci-cd/index.md) et [Sécurité applicative (AppSec)](../../../../cyber/hardening/securite-applicative-appsec/index.md).

**Bibliographie commentée.** *Ouvrage :* A. Shostack, *Threat Modeling: Designing for Security* (Wiley, 2014), pour les quatre questions. *Référentiel :* NIST SP 800-218, *Secure Software Development Framework*, 2022. *Enquêtes :* les rapports DORA, cités au chapitre 36, associent de bonnes pratiques de sécurité et une bonne livraison ; il s'agit de corrélations déclarées par les participants.

[^c71-shostack]: Les quatre questions sont reprises par le [*Threat Modeling Manifesto*](https://www.threatmodelingmanifesto.org/), 2020.

---
