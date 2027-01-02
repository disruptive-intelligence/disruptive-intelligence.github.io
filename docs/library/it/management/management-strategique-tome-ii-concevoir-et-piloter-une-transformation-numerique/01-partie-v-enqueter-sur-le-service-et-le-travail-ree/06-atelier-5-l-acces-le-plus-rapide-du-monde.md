---
title: Atelier 5 — L'accès le plus rapide du monde
source: IT/10 Management & stratégie/Management stratégique — Tome II, Concevoir et piloter une transformation numérique.md
note: Management stratégique — Tome II, Concevoir et piloter une transformation numérique
up:
- - Management stratégique — Tome II, Concevoir et piloter une transformation numérique
  - ../index.md
- - Partie V — Enquêter sur le service et le travail réel
  - index.md
---

**Votre rôle.** Vous préparez la décision sur les accès des prestataires. L'éditeur d'une solution d'accès à distance promet des « autorisations en trente secondes ».

**Le dossier.** Voici le relevé d'une demande réelle dans la simulation, de bout en bout.

| Heure | Événement | Source |
|---|---|---|
| Mardi 17 h 20 | L'hôpital signale une passerelle muette | Appel enregistré |
| 17 h 50 | Demande qualifiée, panne critique | Outil de suivi |
| 18 h 05 | Un technicien de Médivia demande un accès | Formulaire |
| 18 h 05 – 20 h 30 | Le responsable d'astreinte est en intervention ailleurs | Tableur de l'équipe |
| 20 h 30 | Premier visa | Formulaire |
| 20 h 30 – mercredi 8 h 40 | Pas de visa de sécurité la nuit | Entretien |
| 8 h 40 | Second visa ; accès ouvert pour deux heures | Formulaire |
| 9 h 15 | Le technicien se connecte ; deux pompes sont utilisées par des patients | Journal de connexion |
| 10 h 40 | L'accès expire | Journal |
| 11 h 30 | Les pompes sont libres ; nouvelle demande | Appel |
| 14 h 00 | Accès rouvert | Formulaire |
| 14 h 25 | Diagnostic : carte défectueuse, à remplacer sur place | Compte rendu |
| Jeudi 10 h | Le technicien arrive avec la pièce | Compte rendu |
| 10 h 30 | Service rétabli | Hôpital |
| 11 h 10 | La fiche de pompe indique encore l'ancienne carte | Vérification |

**Ce que vous devez produire.**

1. Le délai total, et sa répartition entre travail, attente d'autorisation, attente de l'hôpital, attente de la pièce et autres attentes.
2. Le délai que l'on obtiendrait si chaque autorisation prenait trente secondes et que **rien d'autre** ne changeait. Justifiez votre hypothèse.
3. Trois changements classés par effet, dont un seul peut être un achat.
4. Une réponse d'une phrase à l'éditeur.

**Cherchez d'abord seul.** Comptez une heure.

??? success "Corrigé argumenté"

    **1. Le délai.** Du mardi 17 h 20 au jeudi 10 h 30 : **41 h 10**.

    | Poste | Détail | Durée |
    |---|---|---:|
    | Qualification et demande | 17 h 20 – 18 h 05 | 0 h 45 |
    | Attente d'autorisation | 18 h 05 – 8 h 40, puis 11 h 30 – 14 h 00 | **17 h 05** |
    | Délai avant connexion | 8 h 40 – 9 h 15 | 0 h 35 |
    | Attente de l'hôpital (pompes utilisées) | 9 h 15 – 11 h 30 | 2 h 15 |
    | Diagnostic à distance | 14 h 00 – 14 h 25 | 0 h 25 |
    | Attente de la pièce et du déplacement | 14 h 25 – jeudi 10 h | **19 h 35** |
    | Remplacement | 10 h 00 – 10 h 30 | 0 h 30 |

    Le travail utile représente moins de deux heures. D'autres répartitions sont acceptables si leur total est juste : on peut considérer que l'expiration de 10 h 40 fait partie de l'attente d'autorisation.

    **2. Avec des autorisations instantanées.** Le technicien se connecte vers 18 h 05. Les pompes sont-elles libres à 18 h ? On l'ignore. Supposons une attente identique de 2 h 15 : diagnostic vers 20 h 45. La carte doit être remplacée sur place. Si les pièces partent du dépôt le matin et arrivent le lendemain, **elle sera posée jeudi à 10 h dans les deux cas, ou mercredi dans la journée** selon l'heure limite d'expédition. Deux réponses sont donc justes, et tout dépend de cette heure limite.

    - *Limite d'expédition à 18 h 30 pour le lendemain :* diagnostiqué à 20 h 45, le dossier la manque. La pièce part le mercredi et arrive jeudi. **Le délai total ne change pas d'une minute**, malgré dix-sept heures gagnées.
    - *Départ possible le mercredi à l'aube :* le gain est d'environ vingt heures.

    Voilà comment un outil beaucoup plus rapide peut laisser le délai total inchangé : **il déplace l'attente vers l'étape suivante**. Seule une étape située sur le chemin qui détermine la fin fait gagner du temps, et seulement jusqu'à ce qu'une autre prenne le relais.

    **3. Trois changements.**

    1. *Pré-autoriser les actes courants et compter la durée d'accès à partir de la connexion.* Supprime l'attente de nuit et la seconde demande. Organisation, peu de dépense.
    2. *Placer un petit stock de cartes chez chaque prestataire régional.* Traite le plus gros poste, celui que personne n'avait évoqué. Achat modeste.
    3. *Demander, dès l'appel, si les pompes sont utilisées et quand elles seront libres.* Une question à ajouter à la qualification.

    On peut défendre l'outil d'accès à la place du stock, à condition de montrer que les pannes sans pièce sont majoritaires. Un seul dossier ne permet pas de le dire : c'est **la** donnée à demander sur les cinquante demandes.

    **4. À l'éditeur.** « Sur cette demande, vos trente secondes remplacent dix-sept heures ; montrez-moi dans quels cas ce gain arrive jusqu'à l'hôpital. »

    **Ce que l'on oublie souvent.** La dernière ligne du relevé. La fiche indique encore l'ancienne carte : la prochaine panne sera diagnostiquée sur une information fausse. Le délai ne le voit pas, la qualité si. Le chapitre 27 traite ce sujet.

    **Erreurs fréquentes.** Soustraire 17 h 05 de 41 h 10 et annoncer 24 heures. Conclure que l'outil est inutile à partir d'un seul cas.

**Ce que vous emportez dans la partie VI.** Le problème est établi, mesuré, et trois leviers sont identifiés. Il faut maintenant décrire le service qui les réunira : qui fera quoi, la nuit comme le jour, avec quelles données et sous quelle autorité.

---
