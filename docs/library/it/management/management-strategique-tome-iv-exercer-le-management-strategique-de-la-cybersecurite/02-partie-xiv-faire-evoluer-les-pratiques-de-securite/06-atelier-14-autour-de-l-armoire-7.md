---
title: Atelier 14 — Autour de l'armoire 7
source: IT/10 Management & stratégie/Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité.md
note: Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité
up:
- - Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité
  - ../index.md
- - Partie XIV — Faire évoluer les pratiques de sécurité
  - index.md
---

**Votre rôle.** M39. Vous animez une réunion de quarante-cinq minutes. Vous n'avez **aucun pouvoir** d'imposer une solution. Claire Nadeau sera là comme participante, et vous a demandé de ne pas prendre son parti.

**Le fait.** Dans l'armoire 7 de la ligne 2, on a trouvé un boîtier de téléphonie mobile qui relie en permanence les automates à Norélis. Il n'est pas déclaré. Il a servi onze fois en un mois, dont deux fois la nuit.

**Ce que chacun sait déjà.**

- Une livraison importante se termine dans **trois semaines**. Une heure d'arrêt coûte 4 k€.
- Le contrat de Norélis prévoit une intervention en huit heures ouvrées, et une prime si l'arrêt dure moins de deux heures.
- L'accès officiel, nominatif, existe depuis l'année dernière.

**Les fiches de rôle.** *À plusieurs, chacun ne lit que la sienne. Seul, lisez-en une, écrivez ce que cette personne dirait, puis passez à la suivante.*

??? note "Thomas Berger, maintenance de l'usine"

    *Ce que vous voulez :* finir la livraison. *Ce que vous ne dites pas spontanément :* vous connaissiez le boîtier. Vous l'avez laissé, parce que l'accès officiel a échoué deux fois la nuit, en six mois. *Ce qui vous ferait bouger :* voir l'accès officiel fonctionner à 2 heures du matin. *Votre limite :* aucune modification sur la ligne avant la fin de la livraison, sauf si elle ne demande pas d'arrêt.

??? note "Responsable du support, équipe de Malik Ferhaoui"

    *Ce que vous voulez :* ne pas devenir responsable d'un accès que vous ne maîtrisez pas. *Ce que vous ne dites pas spontanément :* l'accès officiel tombe parce qu'un certificat est renouvelé à la main tous les 90 jours, et que la personne qui le fait a été absente. *Ce qui vous ferait bouger :* une demi-journée pour automatiser ce renouvellement. *Votre limite :* vous n'avez personne la nuit en dehors de l'astreinte générale.

??? note "Claire Nadeau, RSSI"

    *Ce que vous voulez :* fermer ce boîtier aujourd'hui. *Ce que vous ne dites pas spontanément :* vous craignez qu'un boîtier semblable existe sur d'autres lignes, et vous n'avez pas encore prévenu la direction. *Ce qui vous ferait bouger :* savoir qui se connecte, à chaque fois, et pouvoir couper. *Votre limite :* un accès permanent et anonyme n'est pas acceptable, même trois semaines.

??? note "Cheffe d'équipe chez Norélis"

    *Ce que vous voulez :* tenir vos délais, et garder ce client. *Ce que vous ne dites pas spontanément :* trois techniciens utilisent le même compte, dont un intérimaire parti le mois dernier. Le boîtier a été posé par votre prédécesseur. *Ce qui vous ferait bouger :* une prime calculée autrement, et un accès qui marche du premier coup. *Votre limite :* vous ne pouvez pas promettre deux heures d'intervention sans connexion à distance.

**Ce que vous devez produire.**

1. Le déroulé des quarante-cinq minutes, et vos trois premières phrases.
2. La question qui fait apparaître ce que chacun ne dit pas.
3. Un accord pour ce soir, un pour trois semaines, un pour trois mois.
4. **Pour chacun : un engagement, une date, une façon de vérifier.**

**Cherchez d'abord seul.** Comptez une heure, ou jouez la réunion en temps réel.

??? success "Corrigé argumenté"

    **1. Le déroulé.**

    > « Nous avons trouvé une connexion permanente dans l'armoire 7. Je ne cherche pas aujourd'hui qui l'a posée. Je cherche comment la ligne redémarre la nuit, et comment nous savons qui y touche. »

    - *0-5 min.* Le but et ce qui est hors sujet : les sanctions.
    - *5-20 min.* Le récit de la **dernière** utilisation nocturne, minute par minute, par ceux qui l'ont vécue.
    - *20-30 min.* Ce dont chacun a besoin, écrit au tableau.
    - *30-40 min.* Les trois horizons.
    - *40-45 min.* Chacun lit à voix haute son propre engagement.

    Claire doit avoir été prévenue avant la réunion que vous commenceriez ainsi.

    **2. La question.** *« La dernière fois que l'accès officiel a été essayé la nuit, que s'est-il passé ? »* Elle conduit Thomas à parler des deux échecs, puis le support à parler du certificat. Personne n'est accusé. Une question comme *« qui savait ? »* fermerait la réunion.

    **3. Les accords.**

    | Horizon | Décision |
    |---|---|
    | **Ce soir** | Le boîtier est éteint et reste en place, branchable à la main par le **chef de poste**, qui note l'heure et le nom. Le compte commun est changé ; l'intérimaire n'y a plus accès. Aucun arrêt de la ligne |
    | **Trois semaines** | Certificat renouvelé automatiquement. Trois essais réels de l'accès officiel, de nuit. Trois comptes nominatifs chez Norélis |
    | **Trois mois** | Boîtier retiré. Visite des autres lignes. Prime calculée aussi sur la remise en service *tracée* |

    Ce soir, l'accès cesse d'être permanent et anonyme, ce qui respecte la limite de Claire. La ligne conserve un recours, ce qui respecte celle de Thomas. Vérifiez auprès du chef de poste qu'il accepte ce rôle : on l'a oublié dans l'invitation.

    **4. Les engagements.**

    | Qui | Engagement | Date | Vérification |
    |---|---|---|---|
    | Thomas | Aucune connexion sans ouverture par le chef de poste | Ce soir | Relevé chaque lundi |
    | Support | Renouvellement automatique | J+8 | Un renouvellement forcé, réussi devant Thomas |
    | Claire | Prévenir la direction ; faire visiter les autres lignes | Demain ; J+30 | Une page ; une liste |
    | Norélis | Noms des trois techniciens, et signalement des départs sous 24 h | J+2 | Un départ simulé |
    | Vous | Assister aux trois essais de nuit | J+21 | Votre présence |

    **Ce qui ferait changer la réponse.** Des traces montrant une connexion que Norélis ne reconnaît pas : on sort de la négociation, on coupe immédiatement et l'on déclenche la procédure d'incident. Ou un fabricant qui interdit toute connexion autre que la sienne : il faudrait alors discuter du contrat.

    *Autre réponse recevable :* retirer le boîtier tout de suite, si l'on réussit **le soir même** un essai de l'accès officiel. Claire préférera cette version, et Thomas peut l'accepter après démonstration.

    **Erreurs fréquentes.** Résumer la réunion par « il a été rappelé que ». Partir avec des engagements pour les trois autres et aucun pour vous. Laisser croire à Thomas qu'un oubli était un secret : il vous l'a dit parce que vous n'avez pas demandé qui.

**Ce que vous emportez dans la partie XV.** Vous savez faire évoluer une pratique à la fois. Les transformations suivantes en changent plusieurs en même temps, avec des fournisseurs, des filiales et des décennies.

---
