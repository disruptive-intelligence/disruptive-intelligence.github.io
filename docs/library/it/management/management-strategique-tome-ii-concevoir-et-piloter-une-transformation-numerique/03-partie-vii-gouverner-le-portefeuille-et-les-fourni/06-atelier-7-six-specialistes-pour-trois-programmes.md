---
title: Atelier 7 — Six spécialistes pour trois programmes
source: IT/10 Management & stratégie/Management stratégique — Tome II, Concevoir et piloter une transformation numérique.md
note: Management stratégique — Tome II, Concevoir et piloter une transformation numérique
up:
- - Management stratégique — Tome II, Concevoir et piloter une transformation numérique
  - ../index.md
- - Partie VII — Gouverner le portefeuille et les fournisseurs
  - index.md
---

**Votre rôle.** M10. Vous préparez l'arbitrage des douze prochains mois. Le pilote n'est pas terminé ; on raisonne dans l'hypothèse où il réussira.

**Le dossier.**

*Pièce 1, les spécialistes.* Deux aux identités et accès (Farid, Joana), deux à l'intégration, un aux données, un au réseau. Chacun peut donner 60 % de son temps aux projets, soit 0,6 mois-personne par mois.

*Pièce 2, les besoins, en mois-personnes.*

| | Identités | Intégration | Données | Réseau |
|---|---:|---:|---:|---:|
| **A. Disponibilité garantie** | 7 | 8 | 4 | 1 |
| **B. Cloisonnement de l'usine** | 6 | 2 | 0 | 4 |
| **C. Portail client** | 5 | 8 | 4 | 1 |
| *Capacité sur 12 mois* | *14,4* | *14,4* | *7,2* | *7,2* |

*Pièce 3, les enjeux.* **A** rapporte environ 14 k€ par mois une fois en service. **B** ne rapporte rien ; l'assureur exige que les accès à l'usine soient cloisonnés au plus tard dans **12 mois**, faute de quoi la garantie sera réduite. **C** rapporterait 9 k€ par mois ; Inès Caron l'a annoncé à deux hôpitaux, et 60 k€ d'études sont déjà dépensés.

*Pièce 4, l'histoire.* Les projets passés ont demandé, en médiane, 1,2 fois le prévu.

*Pièce 5, une remarque de Thomas Berger.* « L'assureur parle des accès depuis l'extérieur. Le reste du cloisonnement, c'est nous qui l'avons ajouté. » Ce premier lot demanderait 3 mois-personnes d'identités et 2 de réseau.

**Ce que vous devez produire.**

1. La démonstration que les trois programmes ne tiennent pas ensemble, et l'examen des paires.
2. Deux séquencements de A et B, avec leurs dates de fin, puis les mêmes avec la dérive habituelle de 1,2.
3. Votre recommandation.
4. Le texte d'abandon de C, en moins de cent vingt mots.

**Cherchez d'abord seul.** Comptez une heure et demie. Supposez que les travaux d'un même programme peuvent avancer en parallèle entre spécialités.

??? success "Corrigé argumenté"

    **1. Ce qui tient.** Pour A + B + C : identités 18 pour 14,4 ; intégration 18 pour 14,4 ; données 8 pour 7,2. Trois dépassements.

    | Paire | Identités (14,4) | Intégration (14,4) | Données (7,2) | Réseau (7,2) | Tient ? |
    |---|---:|---:|---:|---:|---|
    | A + B | 13 | 10 | 4 | 5 | Oui, identités à 90 % |
    | A + C | 12 | **16** | **8** | 2 | Non |
    | B + C | 11 | 10 | 4 | 5 | Oui |

    Avant toute discussion sur la valeur, le choix se réduit à A + B ou B + C. B figure dans les deux. Comme A rapporte davantage que C et porte la stratégie retenue, on garde **A + B**.

    **2. Deux séquencements.** Les deux spécialistes des identités fournissent 1,2 mois-personne par mois.

    *A, puis B.* Identités de A : 7 / 1,2 = 5,8 mois. A se termine quand l'intégration (8 / 1,2) et les données (4 / 0,6) finissent, soit à **6,7 mois**. Les identités de B vont de 5,8 à **10,8 mois**.

    *B, puis A.* Identités de B : 5 mois ; réseau : 4 / 0,6 = 6,7. B finit à **6,7 mois**. Identités de A : de 5 à **10,8 mois**.

    | | Fin de A | Fin de B | Gains de A sur 12 mois |
    |---|---:|---:|---:|
    | A puis B, comme prévu | 6,7 | 10,8 | 5,3 × 14 ≈ 75 k€ |
    | B puis A, comme prévu | 10,8 | 6,7 | 1,2 × 14 ≈ 16 k€ |
    | A puis B, dérive 1,2 | 8,0 | **13,0** | 56 k€ |
    | B puis A, dérive 1,2 | 13,0 | 8,0 | 0 |

    *Les durées affichées sont arrondies ; les gains sont calculés sur les durées exactes.*

    Le premier ordre est meilleur si tout se passe comme prévu, et il **manque l'échéance de l'assureur dès que la dérive habituelle de 1,2 se reproduit**. Le second la respecte et sacrifie presque tout le gain. (*Les mener de front* ne crée rien : les deux finissent vers le mois 10 ou 11, sans dérive.)

    **3. Recommandation.** Une troisième voie, suggérée par Thomas : découper B.

    *B1* (accès extérieurs), puis *A*, puis *B2* (le reste). Sans dérive : B1 fini à 3,3 mois (réseau 2 / 0,6), A à 8,3 mois (identités de 2,5 à 8,3), B2 à 10,8 mois. Avec la dérive : B1 à **4 mois**, A à **10 mois**, B2 à 13 mois. L'échéance est tenue avec une large marge, et A arrive à temps.

    **Condition absolue :** l'assureur confirme *par écrit* que B1 satisfait son exigence. Une remarque de Thomas n'est pas un contrat. Tant que l'on n'a pas cette lettre, on prépare B en entier.

    On pose aussi un point de contrôle au mois 4. Si B1 n'est pas terminé, on revoit l'ordre.

    *Autres réponses recevables.* « B puis A », si l'assureur refuse le découpage ou si la réduction de garantie serait très coûteuse. « A puis B avec renfort externe sur le réseau et les tâches courantes des identités », à condition de compter le temps que Farid et Joana passeront à encadrer ce renfort.

    **4. Abandon de C.**

    > « Nous arrêtons le portail client. Il demande les mêmes spécialistes de l'intégration et des données que la garantie de 24 heures, et nous ne pouvons pas mener les deux. Ce choix porte sur nos moyens, pas sur l'intérêt du portail. Les études sont conservées ; la partie décrivant les attentes des hôpitaux servira au suivi des pannes. Inès et Olivier appellent cette semaine les deux établissements à qui il avait été annoncé, et leur proposent une notification à chaque étape d'une panne. Nous rouvrirons la question si un troisième spécialiste de l'intégration est autonome ou si la garantie est en service sur les deux sites. »

    **Erreurs fréquentes.** Comparer la somme des besoins à la somme des capacités : un spécialiste du réseau ne remplace pas un spécialiste des identités. Garder C à cause des 60 k€ dépensés. Oublier d'appeler les deux hôpitaux.

**Ce que vous emportez dans la partie VIII.** Un ordre, une réserve, un fournisseur choisi, et des personnes qui savent ce qu'elles peuvent décider. Il reste à livrer un service, et à éteindre l'ancien.

---
