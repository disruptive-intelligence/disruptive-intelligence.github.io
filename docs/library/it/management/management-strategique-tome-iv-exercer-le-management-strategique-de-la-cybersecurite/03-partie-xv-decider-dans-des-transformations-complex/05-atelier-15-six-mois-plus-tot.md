---
title: Atelier 15 — Six mois plus tôt
source: IT/10 Management & stratégie/Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité.md
note: Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité
up:
- - Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité
  - ../index.md
- - Partie XV — Décider dans des transformations complexes
  - index.md
---

**Votre rôle.** M42. La signature du rachat d'Orsane, prévue pour M48, a lieu **la semaine prochaine** : un concurrent s'était manifesté. La même équipe conduit la sortie de Numeria. Le comité de direction vous demande un nouveau portefeuille pour vendredi.

**Le dossier.**

*Pièce 1, l'équipe.* Cinq personnes, dont **Farid et Joana**, les seuls spécialistes des identités. Après le travail courant, il reste **60 jours par mois** au total, dont **26** de Farid et Joana.

*Pièce 2, les travaux.*

| Chantier | Charge totale | … dont identités | Échéance |
|---|---:|---:|---|
| a. Sortie de Numeria | 210 j | 90 j | Fin du contrat : fin M45 |
| b. Orsane, premier jour et recherche de compromission | 70 j | 45 j | Fin M43 |
| c. Orsane, harmonisation | 160 j | 60 j | « Dès que possible » |
| d. Exercice de reprise des sept systèmes (mandat, atelier 13) | 40 j | 5 j | M44 |
| e. Zero Trust, étape 2 | 90 j | 30 j | Fin M46 |

*Pièce 3, le contrat de Numeria.* Prolongation possible, par mois entier, au prix de **45 k€ au lieu de 35**. À demander avant le 15 du mois.

*Pièce 4, des renforts.* Un cabinet propose des spécialistes à 900 € par jour. Il faut compter un jour de vos équipes pour encadrer cinq jours du cabinet. Il ne connaît pas vos identités.

*Pièce 5, des messages.* Inès Caron : « J'ai promis une offre commune avec Orsane dans trois mois. » Joana : « Je pose trois semaines en M44. Elles sont validées depuis janvier. » Malik : « Si l'on reporte encore l'exercice, on ne le fera jamais. »

*Pièce 6, ce que l'on ne sait pas.* L'état réel d'Orsane. Son responsable informatique a parlé d'un accès « un peu ancien ».

**Ce que vous devez produire.**

1. Le calcul qui montre l'impossibilité, **en regardant aussi les spécialistes**.
2. Le portefeuille révisé, avec ce qui s'arrête.
3. Le registre des risques temporaires : propriétaire, compensation, date, budget d'extinction.
4. Ce que vous demandez au comité, et ce que vous répondez à Inès et à Joana.

**Cherchez d'abord seul.** Comptez une heure et demie.

??? success "Corrigé argumenté"

    **1. Le calcul.** De M42 à M45, quatre mois : 4 × 60 = **240 jours**. Les trois chantiers à échéance (a, b, d) demandent 210 + 70 + 40 = **320 jours**. Il en manque 80.

    Côté spécialistes : 4 × 26 = 104 jours, moins environ 13 pour les congés de Joana, soit **91**. La demande est de 90 + 45 + 5 = **140**. Le manque est de **49 jours**, et aucun renfort extérieur ne peut vraiment le combler. Voilà la vraie contrainte. Si l'on ne regardait que le total, on croirait qu'un cabinet suffit.

    **2. Le portefeuille révisé.**

    | Chantier | Décision |
    |---|---|
    | b. Orsane, premier jour | **En premier.** Aucune liaison réseau avant le résultat de la recherche |
    | d. Exercice de reprise | **Maintenu en M44.** Presque sans identités ; Malik le conduit |
    | a. Sortie de Numeria | **Prolongée de trois mois**, jusqu'à fin M48 |
    | c. Harmonisation d'Orsane | Limitée au socle, à partir de M47 ; le reste plus tard |
    | e. Zero Trust, étape 2 | **Suspendue** jusqu'en M49 |

    *Vérification pour a, b et d sur sept mois :* 7 × 60 = 420 jours pour 320 ; spécialistes, 7 × 26 − 13 = 169 pour 140. Il reste 100 jours, dont 29 de spécialistes : juste de quoi commencer le socle d'Orsane, avec une petite marge. C'est tenable, sans confort.

    *Renfort :* utile pour déplacer des applications, pas pour les identités. Quarante jours du cabinet coûtent 36 k€ et en consomment huit des vôtres ; gain net, 32 jours.

    *Coût :* le **supplément** de prix de la prolongation est de 3 × 10 = 30 k€. Mais il faudra payer 3 × 45 = 135 k€ à Numeria pendant que la nouvelle solution tourne déjà en partie. Annoncez les deux chiffres.

    **3. Les risques temporaires.**

    | Risque | Propriétaire | Compensation | Date de fin | Pour l'éteindre |
    |---|---|---|---|---:|
    | Applications réparties entre Numeria et le cloud | Sonia Weber | Surveillance des deux ; liens limités | Fin M48 | 15 k€ |
    | 160 comptes d'Orsane hors du service commun | Directrice d'Orsane | Seconde vérification pour les administrateurs ; aucun lien direct | M49 | 25 k€ |
    | Ancien accès chez Orsane | Vous | **Coupure le premier jour** | Semaine 1 | 0 |
    | Étape 2 suspendue : 140 appareils inconnus | Claire Nadeau | Revue mensuelle | M49 | Budget déjà voté |
    | Espace d'échange provisoire | Inès Caron | Journal, pas de données de patients | M47 | 5 k€ |

    Total de l'extinction : **45 k€, à voter aujourd'hui**, et non plus tard.

    **4. Les demandes et les réponses.**

    Au comité : trois décisions avant le 15. Prolonger Numeria de trois mois. Suspendre l'étape 2. Réserver 81 k€ (45 d'extinction, 36 de renfort), plus la prolongation. *« Si vous refusez la prolongation, il faudra renoncer à la recherche de compromission chez Orsane. Je ne le recommande pas. »*

    À Inès : « L'offre commune est possible dans trois mois, avec des échanges par l'espace provisoire et sans connexion aux pompes. Une connexion directe, pas avant M49. »

    À Joana : « Tes vacances restent. » Elles sont validées. Une entreprise dont la sécurité repose sur l'annulation des congés d'une seule personne a un problème plus profond que son calendrier. Celui-ci se traite aussi : Salomé commence à apprendre le service d'identités.

    **Ce qui ferait changer la réponse.** Une intrusion trouvée chez Orsane : tout s'arrête, sauf d et ce qui protège les hôpitaux. Un refus de Numeria de prolonger : il faudrait réduire le périmètre de la sortie aux applications vitales, et fermer ou geler les autres.

    *Autre réponse recevable :* demander au directeur général de retarder l'annonce de l'offre commune, ou même de négocier une signature dans un mois. Il refusera peut-être. La question doit être posée une fois, avec le calcul.

    **Erreurs fréquentes.** Répartir les 80 jours manquants entre tous. Supprimer l'exercice de reprise, parce qu'il ne crie pas. Écrire des risques temporaires sans argent pour les terminer.

**Ce que vous emportez dans la partie XVI.** Un portefeuille serré, une prolongation que **vous** avez recommandée et des applications à cheval sur deux hébergeurs. Gardez-le en mémoire.

---
