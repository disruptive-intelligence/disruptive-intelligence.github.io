---
title: Chapitre 5 — Choisir une position et renoncer
source: IT/10 Management & stratégie/Management stratégique — Tome I, Penser comme une direction.md
note: Management stratégique — Tome I, Penser comme une direction
up:
- - Management stratégique — Tome I, Penser comme une direction
  - ../index.md
- - Partie II — Construire une stratégie
  - index.md
---

## 5.1 Neuf priorités

M2. Pierre Vasseur vous fait lire le plan stratégique d'HELIOMED, adopté l'an dernier. Il tient sur une page.

> **HELIOMED 2030.** *Notre ambition : devenir le partenaire de référence de la perfusion connectée.*
> 1. Innover au service du patient. 2. Renforcer la satisfaction client. 3. Accélérer à l'international. 4. Améliorer la compétitivité industrielle. 5. Développer les services. 6. Attirer les talents. 7. Accélérer la transformation digitale. 8. Garantir un haut niveau de cybersécurité. 9. Réduire notre empreinte environnementale.

*« J'ai besoin que votre note sur la maintenance s'inscrive dans la stratégie »*, dit-il. Vous cherchez en quoi ces neuf lignes vous aident à trancher entre le logiciel, les capteurs et le bastion. Les trois projets s'y rattachent sans difficulté. C'est bien le problème : un texte qui approuve tout ne permet de rien choisir.

Avant de continuer, essayez de reformuler ce plan pour qu'il exclue au moins un des trois projets.

## 5.2 Ce qu'est une stratégie

Le mot sert à tout. On lui donnera ici un sens restreint : **un ensemble cohérent de choix, fondés sur un diagnostic, par lesquels une organisation concentre ses moyens là où elle peut obtenir un avantage, et renonce au reste.**

Trois termes voisins sont à distinguer. La **mission** dit pourquoi l'organisation existe : permettre des perfusions sûres. L'**ambition** dit où elle voudrait être : référence européenne. Les **objectifs** chiffrent une étape : 30 % du revenu dans les services. Aucun des trois ne dit *comment*. On peut partager la mission, l'ambition et les objectifs de son concurrent et avoir la stratégie opposée.

Richard Rumelt, professeur de stratégie à l'université de Californie, propose un test simple. Une bonne stratégie contient un noyau de trois éléments : un **diagnostic** qui nomme la difficulté principale, une **politique directrice** qui dit comment on va l'aborder, et des **actions cohérentes** qui se renforcent[^c5-rumelt]. Une mauvaise se reconnaît à l'absence du premier. Elle énonce des buts à la place, ou une liste de sujets importants.

Michael Porter insiste sur un autre point, devenu classique : la stratégie suppose des **arbitrages** (*trade-offs*), parce que certaines activités sont incompatibles. Une entreprise qui veut à la fois le coût le plus bas et le service le plus personnalisé organise des activités qui se gênent. L'essence de la stratégie, écrit-il, est de choisir ce que l'on ne fera pas. Ce qui la protège des imitateurs, c'est l'**ajustement** (*fit*) entre les activités : copier une pièce est facile, copier l'assemblage ne l'est pas[^c5-porter96].

On obtient un contrôle de lecture redoutable. Prenez chaque phrase d'un plan et demandez : **l'affirmation contraire serait-elle une stratégie possible pour quelqu'un de sensé ?** « Renforcer la satisfaction client » n'a pas de contraire raisonnable : la phrase n'est donc pas un choix. « Ne vendre qu'aux grands hôpitaux » en a un. C'est un choix.

## 5.3 Trois étages

On confond souvent des décisions qui ne se prennent pas au même endroit.

La **stratégie de groupe** (*corporate strategy*) répond à la question : dans quelles activités être présent, et comment répartir les moyens entre elles ? HELIOMED doit-elle garder HelioMove, son application de bien-être ? C'est une question de propriétaire, donc de conseil d'administration.

La **stratégie concurrentielle** (*business strategy*) répond à : dans cette activité, comment gagner ? Sur les pompes à perfusion, par le prix, par la fiabilité, par le service ?

La **stratégie d'une fonction** (*functional strategy*) répond à : comment cette fonction sert-elle les deux précédentes ? La sécurité, les ressources humaines et l'informatique sont à cet étage.

```mermaid
flowchart TD
    G["Stratégie de groupe<br/>Quelles activités ? Combien de moyens pour chacune ?<br/><i>Conseil, direction générale</i>"]
    G --> B1["Stratégie concurrentielle : perfusion connectée<br/>Comment gagner ?"]
    G --> B2["Stratégie concurrentielle : bien-être<br/>Comment gagner, ou pourquoi sortir ?"]
    B1 --> F["Stratégies des fonctions<br/>sécurité, informatique, ressources humaines, achats"]
    B2 --> F
    F -.->|"ce qui est possible, ce qui est trop risqué"| B1
```


*La flèche en pointillés est souvent oubliée : une fonction ne se contente pas de recevoir, elle informe l'étage supérieur de ce qui est faisable.*

Pour un ingénieur en cybersécurité, ce schéma a une conséquence inconfortable. Une « stratégie cyber » écrite sans connaître les deux étages du dessus ne peut être qu'un catalogue de bonnes pratiques. Si HELIOMED se bat sur la fiabilité du service, la sécurité devra d'abord garantir la continuité et la maîtrise des accès distants. Si elle se bat sur les prix, elle devra d'abord coûter peu et ne pas ralentir l'usine. Les menaces sont les mêmes. Les priorités changent. Le chapitre 63 en fera une méthode.

## 5.4 Voulue ou constatée ?

La stratégie est-elle un plan ou un constat ? Les deux écoles se sont longtemps affrontées.

Pour la première, associée à Porter, elle résulte d'une **analyse** : on étudie le secteur, on choisit une position, on aligne les activités. Elle donne un cap et permet de coordonner des centaines de personnes.

Pour la seconde, Henry Mintzberg et James Waters ont observé que la stratégie *réalisée* par les entreprises diffère de la stratégie *voulue*. Une partie de ce qui était prévu n'a pas lieu. Et des actions locales, répétées parce qu'elles marchent, finissent par dessiner une direction que personne n'avait décidée : c'est la stratégie **émergente**[^c5-mintzberg].

Le domaine de validité de chaque lecture se devine. Quand l'environnement est lisible et l'investissement lourd et irréversible, une usine par exemple, il faut un plan. Quand on ne sait pas encore ce que veulent les clients, il faut regarder ce qui marche et le renforcer. La plupart des organisations ont besoin des deux à la fois, et le fait qui les départage est le **coût du retour en arrière**.

Chez HELIOMED, les dépannages du soir découverts au chapitre 3 sont une stratégie émergente en miniature : l'usine a inventé un service rapide et discret avec son prestataire. On peut l'interdire au nom du plan. On peut aussi se demander ce qu'il apprend.

## 5.5 Une méthode : le noyau et la liste des renoncements

La méthode tient en cinq phrases à compléter.

1. *La difficulté principale à laquelle nous faisons face est…* (une seule, appuyée sur des faits)
2. *Nous choisissons de la traiter en…* (la politique directrice)
3. *Nous allons donc…* (trois à cinq actions qui se renforcent)
4. *Nous renonçons à…* (au moins deux choses que certains, chez nous, souhaitent)
5. *Nous changerons d'avis si…* (un événement observable)

Voici ce que Pierre Vasseur, Inès Caron et Olivier Sarre ont écrit en une matinée, sur la seule activité de perfusion.

> 1. *La difficulté principale :* nos pompes ne se distinguent plus de celles de nos deux grands concurrents, et les hôpitaux, qui manquent de personnel technique, choisissent de plus en plus sur la continuité de service.
> 2. *Notre choix :* gagner les hôpitaux qui n'ont pas les moyens d'absorber une panne, en garantissant la disponibilité plutôt qu'en baissant le prix.
> 3. *Nous allons donc :* garantir un délai sur les pannes critiques ; rendre la PX-40 et HelioBox diagnostiquables à distance ; rassembler les compétences rares dans une équipe unique ; faire de la traçabilité des interventions un argument de vente.
> 4. *Nous renonçons à :* répondre aux appels d'offres jugés d'abord sur le prix ; développer HelioMove cette année ; proposer la garantie hors de France avant vingt-quatre mois.
> 5. *Nous changerons d'avis si :* moins d'un client sur cinq, parmi ceux à qui nous la proposons, accepte de payer la garantie.

Revenez aux trois projets. L'accès distant des prestataires, présenté au départ comme un sujet de conformité, se trouve au cœur de l'action 3 : sans identité et sans trace, ni diagnostic à distance ni argument de vente. Les capteurs de la ligne 2 sortent du champ. Ils peuvent être un bon investissement, mais ils ne servent pas ce choix-là, et devront se défendre sur leur seule rentabilité.

Le renoncement n° 4 a fait l'objet d'une heure de discussion. C'est bon signe. Un renoncement qui ne coûte à personne n'en est pas un.

**Là où la méthode se retourne.** Chez Atelier Martin, le patron connaît ses trente clients par leur prénom. Il accepte les commandes qui passent, parce qu'un mois vide mettrait l'entreprise en danger. Lui demander à quoi il renonce est une question de riche. Sa difficulté est la trésorerie, et sa stratégie est largement émergente. L'exercice redevient utile le jour où il doit acheter une machine à 250 000 euros, parce que cet achat, lui, choisira ses clients pour dix ans.

## 5.6 Exercice : trier un plan

Voici sept phrases d'un plan fictif, celui d'un distributeur de matériel médical. Classez-les en *mission*, *objectif*, *choix stratégique* ou *phrase creuse*, puis dites quelles deux phrases se contredisent.

1. Être reconnus comme un acteur innovant et responsable.
2. Livrer tout hôpital en moins de quatre heures, sept jours sur sept.
3. Atteindre 15 % de marge d'exploitation dans trois ans.
4. Fermer les onze dépôts régionaux au profit d'un entrepôt central automatisé.
5. Ne plus servir les cabinets libéraux.
6. Permettre à chaque soignant de disposer du bon matériel.
7. Mettre la donnée au cœur de nos décisions.

??? success "Corrigé"

    Mission : 6. Objectif : 3. Choix stratégiques : 2, 4 et 5, puisqu'un concurrent sensé pourrait faire l'inverse. Phrases creuses : 1 et 7.

    La contradiction est entre 2 et 4. Une livraison nationale en quatre heures demande des stocks proches des clients, donc des dépôts régionaux. Un entrepôt central réduit les coûts et allonge les délais. L'entreprise a deux stratégies cohérentes à sa disposition (proximité, ou coût) et elle a choisi la moitié de chacune.

    On peut défendre la compatibilité : un entrepôt central pour le gros des références et un stock d'urgence chez quelques hôpitaux partenaires. C'est recevable, à condition de le dire, car le coût de ce stock doit alors figurer dans le plan.

    **Erreur fréquente.** Classer la phrase 5 en « phrase négative ». C'est la plus stratégique du lot : elle libère des moyens.

## 5.7 À retenir

Une stratégie contient un diagnostic, un choix directeur et des actions qui se renforcent. Elle se reconnaît à ses renoncements. Elle existe à trois étages, et celle d'une fonction comme la sécurité découle des deux premiers tout en les informant. On planifie quand le retour en arrière coûte cher ; on apprend quand il est bon marché.

**Question de transfert.** Que fait délibérément *moins bien* que ses concurrents l'organisation où vous travaillez ? Si personne ne sait répondre, qu'en déduisez-vous ?

**Pour continuer.** Chapitre 16 pour rendre la stratégie réfutable, chapitre 63 pour la fonction sécurité.

**Bibliographie commentée.** *Doctrine :* Porter, 1996, une vingtaine de pages toujours lues dans les écoles de management ; Rumelt, 2011, plus concret et volontiers polémique. *Étude conceptuelle :* Mintzberg et Waters, 1985, pour la stratégie émergente. Aucun de ces textes ne *démontre* qu'une méthode donne de meilleurs résultats ; ils donnent des instruments de discussion.

[^c5-rumelt]: R. P. Rumelt, *Good Strategy/Bad Strategy: The Difference and Why It Matters*, Crown Business, 2011.
[^c5-porter96]: M. E. Porter, « What Is Strategy? », *Harvard Business Review*, novembre-décembre 1996, p. 61-78.
[^c5-mintzberg]: H. Mintzberg et J. A. Waters, « Of Strategies, Deliberate and Emergent », *Strategic Management Journal*, vol. 6, n° 3, 1985, p. 257-272.

---
