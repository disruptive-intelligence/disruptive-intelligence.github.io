---
title: Chapitre 24 — Le modèle opérationnel cible
source: IT/10 Management & stratégie/Management stratégique — Tome II, Concevoir et piloter une transformation numérique.md
note: Management stratégique — Tome II, Concevoir et piloter une transformation numérique
up:
- - Management stratégique — Tome II, Concevoir et piloter une transformation numérique
  - ../index.md
- - Partie VI — Dessiner l'organisation cible
  - index.md
---

## 24.1 Le schéma que personne ne peut habiter

M4. Sonia Weber a dessiné la cible. Le schéma est propre : une plateforme d'interventions au centre, des flèches vers l'annuaire, le stock, HelioLink et les prestataires. Marianne Tissot, la directrice des ressources humaines, le regarde longuement. *« Et Bastien, il est où ? »*

Sonia montre un petit personnage, en bas à gauche, intitulé *« utilisateur »*.

Qu'est-ce qui manque à ce schéma pour que l'on puisse décider de le construire ?

## 24.2 Une définition utilisable

Le **modèle opérationnel cible** (*target operating model*, TOM) décrit comment un service fonctionnera au quotidien une fois la transformation faite. Il traduit une stratégie en organisation. Le terme vient du conseil, et il recouvre des documents très inégaux, de la page utile au classeur de trois cents diapositives.

On en retiendra six éléments, qui répondent chacun à une question concrète.

| Élément | Question | Réponse d'HELIOMED pour les pannes critiques |
|---|---|---|
| **Service** | Que promet-on, à qui, avec quelle qualité ? | Remise en service sous 24 h, tous les jours, pour les hôpitaux abonnés |
| **Travail** | Quelles activités, dans quel ordre, avec quelles exceptions ? | Qualifier, autoriser, diagnostiquer, réparer, vérifier, apprendre |
| **Personnes** | Qui le fait, avec quelles compétences, à quelles heures ? | Un pilote de panne 24 h/24, un expert joignable, trois prestataires |
| **Décisions** | Qui tranche, dans quelles limites ? | Le pilote autorise les actes courants ; l'expert, les actes à risque |
| **Données et outils** | De quelle information a-t-on besoin, et où est-elle ? | Parc installé à jour, contrat, droits d'accès, état d'utilisation de la pompe |
| **Ressources et contrats** | Avec quel argent, quels partenaires, quels lieux ? | Budget récurrent des services clients, avenant avec les prestataires |

Le schéma de Sonia ne contenait que la cinquième ligne. C'est le cas de la plupart des « architectures cibles », et ce n'est pas un reproche : l'informatique dessine ce dont elle est responsable. Le reste doit être dessiné par quelqu'un d'autre, et souvent personne n'en a reçu la mission.

## 24.3 Partir de la promesse

L'ordre de construction compte. On part du **service**, puis l'on remonte.

*Promettre 24 heures tous les jours* implique que quelqu'un réponde le dimanche à 4 heures. *Donc* une présence permanente. *Donc* un nombre minimal de personnes, que le chapitre 39 calculera. *Donc* un effet sur l'astreinte, un accord à négocier, une prime. *Donc* un coût récurrent que le dossier financier doit contenir.

La chaîne des « donc » est le meilleur test d'un modèle cible. Si, en la suivant, on arrive à une impossibilité, c'est la promesse qu'il faut revoir, et non le planning. Chez HELIOMED, elle a conduit à une correction importante : la garantie ne portera que sur les **passerelles**, et non sur les pompes, parce qu'aucune organisation raisonnable ne peut garantir qu'une pompe utilisée par un patient sera disponible pour une réparation.

```mermaid
flowchart TD
    S["Promesse : 24 h, tous les jours, pannes critiques de passerelle"] --> T["Travail : qualifier, autoriser, diagnostiquer, réparer"]
    T --> P["Personnes : présence permanente + expert joignable"]
    P --> D["Décisions : le pilote autorise les actes courants"]
    D --> O["Données et outils : parc à jour, accès nominatifs, traces"]
    O --> R["Ressources : budget récurrent, avenants, pièces en région"]
    R -->|"tenable ?"| V{"Coût et charge<br/>acceptables ?"}
    V -- non --> S
    V -- oui --> F["Cible à simuler avec les équipes"]
```


*La boucle retourne à la promesse, pas à l'outil.*

## 24.4 Deux façons de dessiner

**La cible détaillée d'abord.** On décrit l'état final avec précision avant de commencer. Cette voie permet de chiffrer, de contracter et de coordonner de nombreux acteurs. Elle suppose que l'on sache à l'avance comment les gens travailleront, ce que l'on sait rarement.

**La cible minimale, puis l'ajustement.** On fixe la promesse, les rôles et les règles non négociables, et on laisse les équipes régler le reste en avançant. Cette voie apprend. Elle inquiète ceux qui doivent signer un contrat ou un accord social sur un objet encore flou.

Le fait qui départage est la **réversibilité** de chaque élément. Les horaires, les contrats, les droits d'accès à un dispositif médical se corrigent difficilement après coup : on les précise. La disposition d'un écran ou l'ordre de deux vérifications se corrigent en un jour : on les laisse ouverts. Un bon modèle cible est donc d'épaisseur inégale, et il dit lui-même ce qu'il n'a pas encore tranché.

## 24.5 Un nouveau rôle, et ce qu'il enlève aux autres

La cible crée un **pilote de panne**. Il suit une panne critique du premier appel à la vérification finale, quel que soit l'intervenant. Aujourd'hui, personne ne remplit ce rôle : chacun fait son étape et passe le dossier.

Créer un rôle est facile sur le papier. Trois questions évitent qu'il reste un titre.

*De qui vient son pouvoir ?* Le pilote doit pouvoir demander à Norélis d'intervenir avant une autre demande. Cela suppose que Norélis l'ait accepté dans son contrat.

*Que ne fera-t-il plus ?* On ne peut pas l'ajouter à une journée pleine. Quatre personnes de Lyon cessent la saisie des rapports mensuels, supprimés au chapitre précédent.

*Qui perd quelque chose ?* Les chefs d'équipe régionaux affectaient les techniciens. Ils perdent cette décision sur les pannes critiques. Il faut le leur dire en face, et leur proposer autre chose : la répartition des interventions planifiées et le développement des compétences de leur équipe.

## 24.6 Une méthode : la cible en une page et trois récits

**La page.** Les six éléments, en phrases courtes, avec une septième ligne : *ce qui n'est pas encore décidé, et par qui cela le sera*.

**Les trois récits.** On raconte, heure par heure, une journée ordinaire, une nuit de panne et une journée où l'outil est indisponible. On nomme les rôles. On les lit à voix haute devant ceux qui les tiendront. Ils interrompent, et c'est le but.

Extrait du récit de nuit, tel qu'il a été corrigé par Bastien :

> *2 h 10. Un hôpital appelle. Le pilote ouvre le dossier ; l'outil affiche le contrat, ~~la dernière intervention~~ **les trois dernières interventions et le nom de la personne qui répond la nuit dans cet hôpital**. Il demande si des pompes sont utilisées. Il autorise la connexion de la technicienne de Médivia. **S'il n'y a pas de réponse de Médivia en vingt minutes, il appelle Norélis, même hors de sa région.***

Les deux ajouts en gras ne figuraient dans aucune spécification. Le second demande une clause contractuelle.

**Là où la méthode se retourne.** Le modèle cible devient un piège quand sa rédaction remplace la transformation. On reconnaît ce moment à ce que le document est validé plusieurs fois sans que personne n'ait encore changé un horaire. Pour Atelier Martin, le modèle cible de la maintenance de ses machines est une feuille collée au mur, avec trois numéros de téléphone et une règle : *si la machine fume, tu coupes, tu appelles, tu ne redémarres pas*. Cette feuille contient les six éléments, dont la décision. Il serait difficile de faire mieux.

## 24.7 Exercice : le service d'accueil des victimes de fraude

Une banque régionale crée un service joignable jour et nuit pour ses clients victimes de fraude. Le document de cible contient : un numéro unique ; un outil de suivi ; un objectif « réponse en moins de deux minutes » ; une équipe de huit personnes ; une formation de trois jours.

**À produire :** les éléments manquants ; le récit d'un appel à 3 heures du matin ; l'endroit où la cible casse.

??? success "Corrigé"

    *Éléments manquants.* Les **décisions** : à 3 heures, la personne qui répond peut-elle bloquer un virement, et jusqu'à quel montant, sans accord ? Les **données** : voit-elle les opérations en cours ? L'**aval** : vers qui transfère-t-elle un cas complexe la nuit ? L'**effectif** : huit personnes pour une présence permanente à un seul poste, c'est à peine suffisant une fois déduits congés, maladies et formation, et cela ne laisse personne pour deux appels simultanés.

    *Récit possible.* « 3 h 04. Une dame de 71 ans voit partir 4 800 €. La conseillère décroche en quarante secondes. Elle voit le virement, émis il y a vingt minutes. Elle n'a pas le droit de le bloquer. Elle crée une demande. L'équipe des paiements arrive à 8 heures. »

    *La cible casse* au moment de la décision. L'objectif de deux minutes est tenu, le tableau de bord est vert, et l'argent est parti. Il faut soit donner à la conseillère un pouvoir de blocage temporaire, avec contrôle le lendemain, soit placer une personne habilitée en astreinte.

    Une cible plus modeste est défendable : n'assurer la nuit que la mise en opposition et le blocage, et renvoyer l'accompagnement au matin, en le disant clairement.

    **Erreur fréquente.** Ajouter des pages à la description de l'outil.

## 24.8 À retenir

Un modèle cible décrit un service habité : promesse, travail, personnes, décisions, données, ressources. On part de la promesse et l'on suit la chaîne des « donc » jusqu'à une éventuelle impossibilité. Un rôle nouveau prend du pouvoir, du temps et des décisions à quelqu'un. Trois récits lus à voix haute révèlent plus de défauts que des relectures.

**Question de transfert.** Racontez, heure par heure, la gestion d'un incident de sécurité un dimanche dans votre organisation. À quelle minute ne savez-vous plus qui décide ?

**Pour continuer.** Chapitre 25 pour les droits de décision, chapitre 39 pour les effectifs d'une présence permanente, chapitre 47 pour les effets métier par métier.

**Bibliographie commentée.** *Doctrine de conseil :* A. Campbell, M. Gutierrez et M. Lancelott, *Operating Model Canvas* (Van Haren, 2017), propose une page type proche de la nôtre. *À savoir :* il n'existe pas de définition normalisée du modèle opérationnel cible. Devant ce terme dans une offre de conseil, demandez la liste des livrables.

---
