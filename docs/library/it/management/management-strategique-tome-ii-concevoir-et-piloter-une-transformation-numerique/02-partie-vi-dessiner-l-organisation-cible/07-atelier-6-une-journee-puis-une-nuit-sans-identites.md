---
title: Atelier 6 — Une journée, puis une nuit sans identités
source: IT/10 Management & stratégie/Management stratégique — Tome II, Concevoir et piloter une transformation numérique.md
note: Management stratégique — Tome II, Concevoir et piloter une transformation numérique
up:
- - Management stratégique — Tome II, Concevoir et piloter une transformation numérique
  - ../index.md
- - Partie VI — Dessiner l'organisation cible
  - index.md
---

**Votre rôle.** Vous animez la simulation de la cible, avec ceux qui la vivront.

**Le dossier.**

*Pièce 1, la cible à l'essai.*

> Un pilote de panne est présent 24 h/24 à Lyon. Il qualifie, autorise les actes courants et suit la panne jusqu'au bout. Un expert est joignable en 30 minutes. Chaque intervenant, prestataire compris, a une identité individuelle dans le service d'identités de Lyon. Tout accès passe par ce service. Les données du parc viennent du nouvel outil. L'usine et Nantes utilisent le même service pour leurs propres accès distants.

*Pièce 2, une journée ordinaire à simuler.*

| Heure | Lyon | Saint-Étienne | Nantes |
|---|---|---|---|
| 7 h 30 | Relève du pilote de nuit | Démarrage de la ligne 2 | — |
| 9 h 00 | Deux pannes critiques en dix minutes | — | Lancement de 50 tests |
| 9 h 05 | — | Automate bloqué, Norélis doit se connecter | — |
| 11 h 00 | Un hôpital refuse la connexion distante | — | — |
| 14 h 00 | — | — | Un défaut commun à 40 passerelles est découvert |
| 18 h 00 | Expert bloqué dans un train, sans réseau | — | — |

*Pièce 3, la nuit dégradée.* À 1 h 50, le service d'identités est indisponible. La cause est inconnue : panne ou attaque. À 2 h 15, un hôpital signale une panne critique.

*Pièce 4, des remarques.* Bastien : « À 9 h, le pilote a trois urgences, pas une. » Thomas Berger : « Si Lyon s'arrête, mon usine s'arrête ? » Claire : « Si c'est une attaque, je ne veux surtout pas d'un accès de secours ouvert à tous. »

**Ce que vous devez produire.**

1. Les trois endroits où la cible casse pendant la journée, et la correction de chacun.
2. La conduite à tenir entre 1 h 50 et 3 h 00.
3. La cible corrigée, en moins de dix lignes.
4. Un **schéma directeur** : trois états intermédiaires utiles par eux-mêmes, avec leurs conditions de passage.

**Cherchez d'abord seul.** Comptez une heure et demie. À plusieurs, distribuez les rôles et lisez les heures à voix haute.

??? success "Corrigé argumenté"

    **1. Trois ruptures dans la journée.**

    *9 h 05 : un pilote, trois urgences.* Les deux pannes et l'automate arrivent ensemble. Un poste unique ne garantit rien aux heures de pointe. Corrections possibles : un renfort désigné entre 8 h et 12 h ; l'usine autorise elle-même ses accès courants, selon la règle commune (chapitre 25). La seconde est gratuite et supprime une dépendance.

    *14 h 00 : 40 passerelles.* La cible suit des pannes une par une. Personne n'a le rôle de traiter un défaut **commun**. Il faut un passage vers un mode différent : regrouper, décider d'une correction, prévenir 40 hôpitaux, et saisir les affaires réglementaires.

    *18 h 00 : l'expert injoignable.* Un rôle essentiel sans remplaçant. Un second expert, ou le droit pour le pilote d'appeler celui d'un prestataire.

    On peut ajouter 11 h 00 : l'hôpital refuse. La garantie de 24 heures suppose un accès distant. Le contrat doit dire ce qui se passe quand le client le refuse.

    **2. La nuit.** À 1 h 50, on ne sait pas si c'est une attaque. On agit donc comme si c'était possible. Le pilote prévient l'astreinte de sécurité. Il ne contourne rien de sa propre initiative.

    À 2 h 15, la panne arrive. L'hôpital est-il en danger ? On demande si les pompes fonctionnent sans passerelle. Dans la plupart des cas, elles continuent, et l'on perd seulement la surveillance à distance : l'hôpital repasse à une surveillance sur place. Le pilote le rappelle, explique la procédure et donne une heure de prochain contact.

    Si l'accès reste indispensable : **un accès de secours par site**, dont les éléments sont conservés hors du service d'identités, sous scellé. Il s'ouvre à deux, pour un seul hôpital, avec une fin automatique. Son usage est relu le lendemain. Il répond à Claire, puisqu'il n'est pas ouvert à tous, et à Hélène, puisqu'il est tracé.

    **3. Cible corrigée.** « Un pilote 24 h/24 à Lyon, renforcé le matin. L'usine et Nantes autorisent leurs accès internes selon la règle commune, y compris quand le service de Lyon est indisponible. Deux experts joignables, dont un chez un prestataire. Identité individuelle pour tous. Un accès de secours scellé par site, essayé chaque trimestre. Un défaut touchant plus de trois clients change de procédure et de responsable. La garantie est suspendue si l'hôpital refuse l'accès distant ; il en est informé au contrat. »

    **4. Schéma directeur.**

    | État | Ce qui est en service | Ce que l'on gagne si l'on s'arrête là | Condition de passage |
    |---|---|---|---|
    | 1 | Identités individuelles, règle commune, accès de secours | On sait qui se connecte, et l'on peut couper | 100 % des prestataires identifiés ; secours essayé une fois sur chaque site |
    | 2 | Pilote de panne, pré-autorisation, données du parc fiabilisées | Le délai baisse sans outil nouveau | Délai médian sous 24 h pendant deux mois ; réconciliation signée |
    | 3 | Suivi de bout en bout dans le nouvel outil ; Registre en lecture seule | Garantie possible par contrat | 95 % des pannes critiques sous 24 h, nuits comprises |

    **Ce qui ferait changer la réponse.** Si les pompes s'arrêtaient sans passerelle, la sûreté l'emporterait nettement et l'accès de secours devrait être bien plus rapide. Si la cible ne couvrait qu'un seul site, la question de Thomas disparaîtrait.

    **Erreurs fréquentes.** Résoudre chaque rupture par une fonction du logiciel. Prévoir un compte de secours partagé par toute l'équipe. Dessiner des états intermédiaires qui ne sont que des pourcentages d'avancement.

**Ce que vous emportez dans la partie VII.** La cible tient debout. Elle demande des spécialistes que d'autres projets réclament aussi, et un fournisseur qu'il faudra savoir contredire.

---
