---
title: Chapitre 72 — Concilier sécurité et production industrielle
source: IT/10 Management & stratégie/Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité.md
note: Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité
up:
- - Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité
  - ../index.md
- - Partie XIV — Faire évoluer les pratiques de sécurité
  - index.md
---

## 72.1 La fenêtre de mars

M39. Un automate de la ligne 2 a une faille grave. La correction existe. Elle demande un arrêt de huit heures, suivi d'une requalification de deux jours. Thomas Berger ouvre son calendrier : *« Prochain arrêt prévu : dans quatre mois. Avant, c'est non. »*

Une heure d'arrêt coûte 4 k€. Claire veut corriger sous trente jours, conformément à la règle.

Qui a tort ?

## 72.2 Deux sens du mot sécurité

L'informatique protège d'abord, le plus souvent, des informations. Une usine protège d'abord **des personnes, puis un procédé**. Le français possède deux mots utiles. La **sûreté de fonctionnement** concerne les accidents et les pannes. La **cybersécurité** concerne les actes malveillants. Les deux se croisent : une action de cybersécurité mal préparée peut arrêter une machine au mauvais moment, et un automate piraté peut blesser quelqu'un.

Le guide du NIST sur les technologies opérationnelles rappelle que ces systèmes ont des exigences particulières de performance, de fiabilité et de sûreté, dont les mesures de sécurité doivent tenir compte[^c72-nist]. Ce qui est banal dans un bureau (redémarrer, analyser le réseau, verrouiller un écran après dix minutes) peut être dangereux dans un atelier. Verrouiller l'écran d'un opérateur qui surveille une presse est une très mauvaise idée.

Thomas n'est donc pas « en retard sur la sécurité ». Il en gère une autre, plus ancienne que la vôtre.

## 72.3 Il n'y a pas que corriger ou attendre

| Option | Ce qu'elle fait | Coût | Ce qui reste |
|---|---|---:|---|
| Corriger maintenant | Supprime la faille | 56 h × 4 = **224 k€** et un client livré en retard | Risque lié à la correction elle-même |
| Attendre quatre mois | Rien | 0 | Exposition entière |
| **Isoler, puis corriger à la fenêtre** | Filtre l'accès à l'automate, ferme la connexion extérieure, surveille | **9 k€** | Un attaquant déjà présent dans la zone |
| Réduire la fenêtre | Préparer un automate de rechange déjà corrigé, échangé en deux heures | 22 k€, et 2 h d'arrêt | Requalification à négocier avec la qualité |

*(La ligne tourne ici jour et nuit : huit heures, puis quarante-huit.)*

La troisième option applique une **mesure compensatoire** : on ne retire pas la faiblesse, on empêche de l'atteindre. La quatrième mérite toujours d'être étudiée, et c'est un technicien de l'usine qui l'a proposée.

La décision : isoler cette semaine, échanger l'automate au prochain week-end long, dans cinq semaines. Ni trente jours, ni quatre mois. Et la règle de Claire a changé : *« trente jours pour corriger **ou** sept jours pour isoler, avec une date de correction »*. Une règle qui ne connaît qu'une seule réponse produit des dérogations.

## 72.4 Les fenêtres se négocient d'avance

On ne discute pas d'un arrêt à chaud. On établit une fois par an un **calendrier partagé** : quatre fenêtres, ce qu'elles coûtent, ce qui y passera. La sécurité y réserve du temps comme les autres, et prépare son intervention en atelier.

Pour l'urgence réelle, un accord écrit d'avance répond à trois questions. *Quel fait justifie un arrêt immédiat ?* (Une attaque en cours sur ce type de matériel, ou un automate qui se comporte anormalement.) *Qui décide, à 3 heures du matin ?* (Le chef de poste peut toujours arrêter. La sécurité peut couper la connexion extérieure. Personne d'autre ne peut interdire un arrêt.) *Comment redémarre-t-on ?*

La deuxième réponse contient un principe : **celui qui est près de la machine peut toujours l'arrêter**, sans risquer de reproche.

## 72.5 Équipementiers et accès de maintenance

Les machines arrivent avec leurs fabricants. Certains exigent une connexion permanente, *« sinon la garantie tombe »*. Un relevé en découvre trois, dont un boîtier de téléphonie mobile posé dans une armoire par un installateur il y a six ans. Il ne figurait sur aucun plan.

Les clauses utiles sont peu nombreuses. Identité de chaque intervenant. Connexion **ouverte par l'usine, pour une durée**, et jamais permanente. Liste des composants et de leurs failles connues. Durée pendant laquelle des corrections seront fournies, comparée à la durée de vie de la machine. Délai pour fournir une correction. Droit de faire réparer par un autre. Ces points se négocient **avant l'achat**. Après, vous achetez une relation de dépendance de vingt ans.

La norme IEC 62443 est l'une des références du domaine ; une de ses parties porte sur les prestataires de services. Citez-la si vous pouvez vérifier la réponse. Un fournisseur qui écrit « conforme IEC 62443 » sans dire à quelle partie n'a rien dit.

## 72.6 Savoir travailler sans ordinateur

En mars 2019, le producteur d'aluminium Norsk Hydro a été frappé par un rançongiciel. Plusieurs usines ont continué à la main, parfois avec l'aide de retraités qui connaissaient encore les anciens gestes ; l'entreprise a refusé de payer et a communiqué ouvertement. Elle a estimé l'effet financier du premier semestre à 550 à 650 millions de couronnes norvégiennes[^c72-hydro].

On peut y lire un éloge de la transparence. On peut aussi y lire une question pour Thomas : *combien de temps la ligne 2 peut-elle tourner sans le réseau, et qui sait encore le faire ?* La réponse, après essai : six heures, avec deux personnes, dont l'une part en retraite dans un an. Le chapitre 55 proposait un nombre minimal. L'usine en a maintenant un.

```mermaid
flowchart TD
    F["Faille sur un équipement"] --> A{"Peut-on l'atteindre<br/>depuis l'extérieur de sa zone ?"}
    A -- oui --> I["Isoler sous sept jours"]
    A -- non --> S["Surveiller"]
    I --> W{"Une fenêtre existe-t-elle<br/>assez tôt ?"}
    S --> W
    W -- oui --> C["Corriger, essayer, requalifier"]
    W -- non --> R{"Peut-on raccourcir l'arrêt ?<br/>rechange préparé, redondance"}
    R -- oui --> C
    R -- non --> E["Accepter par écrit :<br/>qui, pourquoi, jusqu'à quand"]
    E --> N["Inscrire à la prochaine fenêtre"]
```


*Le chemin commence par l'isolement, parce qu'il ne demande pas d'arrêter la production.*

## 72.7 Une méthode : la journée en bottes

Avant d'écrire une règle pour l'usine, passez-y une journée entière, de la relève de 5 heures à celle de 13 heures. Notez ce qui est branché, ce que l'on fait quand cela ne marche pas, qui vient de l'extérieur. Demandez au chef de poste : *« Qu'est-ce que je pourrais faire qui vous mettrait en danger ? »* Sa réponse sera votre première règle.

Écrivez ensuite, **avec lui**, une seule page : ce que l'on ne fait jamais sans l'usine ; ce que l'usine ne fait jamais sans prévenir.

**Là où la méthode se retourne.** « La production d'abord » peut devenir un refus perpétuel ; une acceptation de risque renouvelée trois fois remonte au directeur industriel. L'isolement fatigue aussi : chaque exception ouvre un trou dans la séparation. Et la sûreté peut contredire la sécurité sans solution élégante, comme une porte qui doit s'ouvrir en cas d'incendie et rester fermée aux intrus ; c'est alors la vie qui l'emporte. Chez Atelier Martin, la machine à commande numérique fonctionne avec un système que son éditeur ne corrige plus depuis neuf ans. La remplacer coûterait 85 000 €. On a débranché le câble. Les fichiers arrivent par une clé réservée à cet usage.

## 72.8 Exercice : la station d'eau

Une régie distribue l'eau à 60 000 habitants. Une vanne commandée à distance a un mot de passe d'usine connu, que le fabricant refuse de changer sans remplacement du boîtier : 14 k€ pièce, 12 boîtiers, délai de sept mois. Les agents s'en servent trois fois par semaine. Sans commande à distance, un déplacement dure 50 minutes.

**À produire :** la décision des dix prochains jours, celle des sept prochains mois, et le coût de l'attente en heures.

??? success "Corrigé"

    *Dix jours.* Retirer tout accès depuis Internet, dès aujourd'hui. Faire passer la commande par une connexion protégée, avec identité individuelle et alerte à chaque action. Si ce n'est pas faisable en dix jours, revenir au déplacement. Vérifier que la vanne reste manœuvrable **à la main** et que deux agents au moins savent le faire.

    *Sept mois.* Commander les 12 boîtiers : 168 k€. Commencer par ceux dont l'ouverture ou la fermeture intempestive serait la plus grave ; ce classement appartient aux exploitants. Clause : mot de passe modifiable, corrections pendant quinze ans.

    *Coût du repli manuel.* Trois déplacements par semaine × 50 min = 2 h 30, soit **environ 75 heures** sur trente semaines. C'est peu, comparé à l'eau de 60 000 personnes. Le calcul rend la prudence facile.

    Garder la commande à distance protégée se défend si l'on a vérifié qu'un geste rapide peut éviter un accident. Là encore, demandez aux exploitants.

    **Erreur fréquente.** Traiter le remplacement comme la solution, et laisser sept mois d'exposition.

## 72.9 À retenir

L'usine protège des personnes et un procédé, et connaît une sécurité plus ancienne que l'informatique. Entre corriger et attendre, on peut isoler ou raccourcir l'arrêt. Les fenêtres et l'urgence se négocient à froid. Celui qui est près de la machine peut toujours l'arrêter. Les accès des équipementiers se décident avant l'achat. On vérifie combien de temps on sait travailler sans réseau.

**Question de transfert.** Laquelle de vos règles de bureau serait dangereuse dans un atelier, un bloc opératoire ou une salle de contrôle ?

**Pour continuer.** Atelier 14, chapitre 49 pour la négociation, chapitre 75 pour la durée de vie des équipements.

**Bibliographie commentée.** *Guide :* NIST SP 800-82, révision 3, septembre 2023, gratuit et détaillé ; un projet de quatrième révision a été publié en 2026. *Guides français :* ceux de l'ANSSI sur les systèmes industriels. *Témoignage :* le retour de Norsk Hydro, raconté en grande partie par l'entreprise et ses partenaires, qui y ont intérêt.

[^c72-nist]: NIST, [SP 800-82 Rev. 3, *Guide to Operational Technology (OT) Security*](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-82r3.pdf), septembre 2023.
[^c72-hydro]: Récit publié par [Microsoft](https://news.microsoft.com/source/features/digital-transformation/hackers-hit-norsk-hydro-ransomware-company-responded-transparency/), partenaire de la reprise, et synthèse de [Sectra](https://communications.sectra.com/resources/the-attack-towards-norsk-hydro-asa/) pour le montant, d'après les comptes du troisième trimestre 2019. Les estimations totales varient selon les sources.

---
