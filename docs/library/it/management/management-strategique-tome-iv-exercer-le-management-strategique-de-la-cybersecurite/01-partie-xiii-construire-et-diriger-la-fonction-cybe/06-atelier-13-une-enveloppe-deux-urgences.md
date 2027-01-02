---
title: Atelier 13 — Une enveloppe, deux urgences
source: IT/10 Management & stratégie/Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité.md
note: Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité
up:
- - Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité
  - ../index.md
- - Partie XIII — Construire et diriger la fonction cyber
  - index.md
---

**Votre rôle.** M35. Une rentrée imprévue permet un investissement de sécurité exceptionnel : **300 k€**, une seule fois. Claire Nadeau vous demande de préparer la recommandation pour le comité de direction. Elle ajoute : *« Je ne te dis pas ce que j'en pense. »*

**Le dossier.**

*Pièce 1, option A, renforcer les identités.* 280 k€, puis 30 k€ par an. Une seconde vérification pour tous les prestataires et les administrateurs ; suppression des 61 comptes d'administration permanents ; retrait automatique des départs. Joana estime que le projet réduirait de **30 à 50 %** la probabilité d'un arrêt général. Il occuperait Farid et Joana neuf mois.

*Pièce 2, option B, renforcer la reprise d'activité.* 280 k€, puis 30 k€ par an. Sauvegardes isolées, matériel de secours, procédures et exercices pour onze systèmes. Malik Ferhaoui estime ramener un arrêt général de **12 à 4 jours**.

*Pièce 3, le dernier exercice de reprise.* Onze systèmes essentiels. Deux restaurés en une journée. Quatre restaurés partiellement. Cinq non essayés, faute de temps. La procédure de l'un d'eux était stockée sur le serveur à restaurer.

*Pièce 4, une note de Farid.* « Les sauvegardes s'administrent avec les mêmes comptes que le reste. Quelqu'un qui vole un compte d'administrateur peut les effacer. »

*Pièce 5, les chiffres de la finance.* 160 k€ de marge perdue par jour d'arrêt ; 600 k€ de remise en état. Étalé sur cinq ans, chaque projet revient à environ 100 k€ par an.

*Pièce 6, la demande commerciale.* Inès Caron : « Trois hôpitaux allemands exigent la double vérification pour tous les prestataires. Décision dans cinq mois. »

*Pièce 7, un devis isolé.* Séparer l'administration des sauvegardes et en garder une copie que personne ne peut modifier : **45 k€**, six semaines.

**Ce que vous devez produire.**

1. Le calcul des deux options, avec ce qu'il permet de conclure.
2. Une recommandation d'une page pour la direction.
3. **L'avis minoritaire** : la meilleure défense de l'option que vous écartez.
4. L'événement ou le fait qui inverserait votre choix.

**Cherchez d'abord seul.** Comptez une heure et demie. À plusieurs, celui qui rédige l'avis minoritaire ne doit pas y croire.

??? success "Corrigé argumenté"

    **1. Le calcul.** Un arrêt de 12 jours coûte 12 × 160 + 600 = **2 520 k€**.

    | | Dommage évité, si un arrêt survient (ou devait survenir) | Seuil de probabilité annuelle |
    |---|---:|---:|
    | **A**, effet de 30 % | 756 k€ | 13,3 % |
    | **A**, effet de 50 % | 1 260 k€ | 8 % |
    | **B**, de 12 à 4 jours | 8 × 160 = 1 280 k€ | 7,8 % |

    B semble un peu mieux placée, et l'écart dépend entièrement d'estimations que personne ne peut vérifier. **Le calcul ne tranche pas.** Il montre que les deux projets sont du même ordre, et que la différence est à chercher ailleurs.

    Trois faits départagent mieux. B agit **quelle que soit la cause** : attaque, incendie, erreur, panne. Les chiffres de la pièce 3 montrent que l'état actuel est mauvais et vérifié, alors que le risque d'identités est plausible. Mais la pièce 4 renverse la table : **sans séparation des comptes, B peut être effacée par l'attaquant qu'elle est censée vaincre.**

    **2. Une recommandation possible.**

    > **Nous recommandons d'investir d'abord dans la reprise, après avoir mis les sauvegardes à l'abri.**
    >
    > *Étape 1, six semaines, 45 k€.* Isoler les sauvegardes et leurs comptes. Cette étape est utile dans tous les cas.
    > *Étape 2, neuf mois, 195 k€.* Reprise des **sept** systèmes sans lesquels ni l'usine ni le dépannage ne fonctionnent. Les quatre autres attendront.
    > *Étape 3, 60 k€.* Double vérification pour les seuls administrateurs et prestataires, sans l'automatisation complète.
    >
    > *Total : 300 k€.* Montants des étapes 2 et 3 à confirmer par devis avant signature.
    >
    > *Ce que nous ne faisons pas.* Les 61 comptes d'administration permanents ne seront pas tous supprimés cette année. Quatre systèmes resteront sans reprise éprouvée.
    >
    > *Preuve.* En M44, un exercice doit remettre en service les sept systèmes en moins de quatre jours, avec des personnes qui n'ont pas écrit les procédures.
    >
    > *Décision demandée.* Choisir les sept systèmes. Ce choix revient à la direction.

    **3. Avis minoritaire, en faveur de A.**

    > « La reprise limite les dégâts d'un incident que nous aurions pu éviter. Un arrêt de quatre jours reste un arrêt : il coûterait encore 1,2 M€, et aucune reprise ne rend des données déjà volées. Les identités protègent toute l'année, servent les ventes en Allemagne et simplifient le travail des prestataires. Elles répondent à deux résultats sur trois de notre mandat. Enfin, Farid et Joana sont disponibles maintenant ; rien ne dit qu'ils le seront dans un an. »

    Cet avis est solide. S'il vous paraît faible, recommencez-le : c'est le signe que vous n'avez pas vraiment examiné votre choix.

    **4. Ce qui inverserait le choix.** La découverte d'un compte d'administrateur déjà volé : on traiterait les identités sur-le-champ. Un engagement signé d'hôpitaux allemands rapportant plus de 100 k€ par an. Ou, à l'étape 1, un test montrant que l'on restaure déjà les sept systèmes en cinq jours. À l'inverse, l'annonce du départ de Farid renforcerait le choix de commencer par la reprise, qui dépend de Malik.

    **Autres réponses recevables.** Choisir A, **à condition de commencer par les 45 k€ de la pièce 7**. Ou partager l'enveloppe autrement. Une réponse qui ignore la pièce 4 n'est pas recevable, quelle que soit l'option.

    **Erreurs fréquentes.** Répartir en deux moitiés pour ne fâcher personne, sans dire ce que chaque moitié produit. Annoncer « B est meilleure, 7,8 contre 8 ». Choisir soi-même les sept systèmes.

**Ce que vous emportez dans la partie XIV.** Un mandat, des services, un choix signé. Il faut maintenant demander à des centaines de personnes de changer ce qu'elles font de leurs mains, chaque matin.

---
