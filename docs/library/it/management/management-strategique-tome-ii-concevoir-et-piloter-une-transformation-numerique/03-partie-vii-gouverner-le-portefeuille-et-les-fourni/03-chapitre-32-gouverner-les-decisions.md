---
title: Chapitre 32 — Gouverner les décisions
source: IT/10 Management & stratégie/Management stratégique — Tome II, Concevoir et piloter une transformation numérique.md
note: Management stratégique — Tome II, Concevoir et piloter une transformation numérique
up:
- - Management stratégique — Tome II, Concevoir et piloter une transformation numérique
  - ../index.md
- - Partie VII — Gouverner le portefeuille et les fournisseurs
  - index.md
---

## 32.1 Le comité où tout va bien

M11. Le comité de pilotage dure une heure. Onze personnes, quarante-deux diapositives. Le projet est « vert ». À la diapositive 31, une phrase en petits caractères : *« Données du parc : point d'attention, sans impact à date. »* Personne ne la lit. En sortant, le responsable des données vous glisse : *« On n'y arrivera pas. Je l'ai dit à mon chef. Il l'a reformulé. »*

Qui aurait dû parler ? Et pourquoi n'est-ce pas arrivé ?

## 32.2 Gouverner, piloter, suivre

Trois activités se mélangent dans la même réunion.

**Gouverner** : fixer le but, les limites, et trancher ce que l'équipe ne peut pas trancher. Cela concerne la direction.
**Piloter** : organiser le travail, corriger la trajectoire à l'intérieur des limites. Cela concerne le chef de projet.
**Suivre** : savoir où l'on en est. Un document suffit.

Un comité qui écoute quarante-deux diapositives fait du suivi, en croyant gouverner. Un test simple le révèle : relisez ses six derniers comptes rendus et comptez les **décisions**. Non les « actions à mener », ni les « points partagés » : les moments où une option a été choisie et une autre écartée. HELIOMED en trouve deux, en six mois.

## 32.3 Un responsable, et un seul

La Cour des comptes cite le prélèvement à la source parmi les rares grands projets de l'administration financière qui aient disposé d'un **chef de projet unique, nommément désigné**, et décrit une gouvernance spécifique, suivie régulièrement et à haut niveau. Elle note que cette organisation demeurait exceptionnelle[^c32-pas]. À l'inverse, pour l'Opérateur national de paye, chaque ministère avait son chef de projet, et ce dispositif n'a pas permis de les mobiliser efficacement.

Il serait imprudent d'en conclure que le chef unique a *causé* le succès. Le prélèvement à la source avait aussi un soutien politique constant, une échéance publique, des équipes expérimentées et un report d'un an qui a donné du temps. Deux cas ne prouvent rien. Ils illustrent un mécanisme que l'on peut vérifier chez soi : quand trois personnes sont responsables, chacune suppose qu'une autre s'en occupe.

Le **sponsor** mérite une place particulière. C'est le dirigeant qui répond de l'effet. Son rôle n'est pas d'assister aux réunions. Il obtient ce que l'équipe ne peut pas obtenir, tranche entre ses pairs, et protège celui qui annonce une mauvaise nouvelle. Une question mesure son engagement : *qu'a-t-il abandonné pour ce projet ?*

## 32.4 Le RACI, utile et insuffisant

La matrice **RACI** attribue quatre lettres : *Responsible* (fait), *Accountable* (répond du résultat), *Consulted* (consulté), *Informed* (informé). Elle clarifie la répartition du **travail**. Elle traite mal la **décision**, et c'est là que les projets se bloquent.

On la complète par un tableau des droits de décision, avec des seuils.

| Décision | L'équipe décide seule si… | Le sponsor décide si… | La direction décide si… |
|---|---|---|---|
| Changer le contenu | Aucun effet sur la promesse | Une fonction utile est retirée | La promesse change |
| Dépenser la réserve | Moins de 10 k€ | Jusqu'à 40 k€ | Au-delà |
| Décaler une étape | Moins de deux semaines | Jusqu'à six semaines | Au-delà |
| Accepter un défaut connu | Il existe un contournement essayé | Il touche un client | Il touche la sécurité d'une personne : **jamais sans Hélène Fabre** |
| Arrêter | Elle peut demander | Il peut suspendre | Elle arrête |

La dernière colonne de la quatrième ligne contient un **veto**. Il en faut peu, ils doivent être nominatifs, et leur périmètre doit être écrit. Un veto général s'appelle un blocage. Un veto sur la sûreté d'un patient est une protection.

Hors de ces seuils, on applique une règle de délai. Si le décideur ne répond pas dans les cinq jours, l'équipe applique sa recommandation et l'écrit. Pour tout ce qui relève d'un veto, la règle est inverse : sans réponse, on ne fait pas.

## 32.5 L'information qui s'adoucit en montant

Revenons au responsable des données. Il a dit : *« On n'y arrivera pas. »* Son chef : *« Il y a des difficultés. »* Le chef de projet : *« Un point d'attention. »* La diapositive : *« Sans impact à date. »*

Personne n'a menti. À chaque étage, quelqu'un a ajouté de l'espoir. Celui qui transmet une mauvaise nouvelle craint d'en être tenu responsable, et la prudence lui fait choisir un mot plus doux. Après trois étages, l'alerte a disparu.

Deux explications s'affrontent, avec deux remèdes différents. Si c'est un problème de **courage**, il faut des gens plus francs. Si c'est un problème de **conséquences**, il faut changer ce qui arrive à ceux qui parlent. Cherchez ce qui est arrivé à la dernière personne qui a annoncé un retard. La réponse est en général connue de toute l'entreprise, et elle règle la question.

Le cas de la banque TSB montre ce que coûte le silence. Avant la migration de 2018, les tests de charge devaient porter sur deux centres de données fonctionnant ensemble. Quelques semaines avant l'échéance, l'équipe a accepté de n'en tester qu'un. Selon le superviseur britannique, cette décision a été prise de façon informelle, sans être documentée ni remontée aux comités qui devaient en connaître. Des erreurs de configuration liées au fonctionnement des deux centres sont apparues après la bascule[^c32-tsb]. Les comités existaient. Ils ont délibéré sans savoir.

```mermaid
flowchart TD
    A["Quelqu'un voit un problème"] --> B["Il l'écrit en une phrase :<br/>fait, conséquence, date limite pour agir"]
    B --> C{"Son responsable<br/>répond en 2 jours ?"}
    C -- "oui, avec une action" --> D["Traité, et visible de tous"]
    C -- "non, ou désaccord" --> E["Il va au sponsor,<br/>et prévient son responsable"]
    E --> F["Le sponsor décide et répond par écrit"]
    F --> G["La phrase d'origine est lue au comité<br/>sans reformulation"]
```


*Le point décisif est la dernière case. Une alerte transmise dans ses propres mots ne peut pas être adoucie.*

Trois pratiques ajoutées chez HELIOMED. L'ordre du jour commence par *les deux choses qui peuvent faire échouer le projet*. Un projet « vert » trois fois de suite fait l'objet d'une visite. Et la couleur est attribuée selon des critères écrits à l'avance, jamais selon une impression.

## 32.6 Une méthode : la note de décision et le registre

Aucun sujet n'arrive au comité sans une page qui contient : la **question**, formulée pour que la réponse soit un choix ; deux ou trois **options** ; la **recommandation** ; ce que l'on **ignore** ; la **date** après laquelle le choix n'existe plus. Le comité la lit en silence pendant dix minutes, puis discute.

Chaque décision entre dans un **registre** : date, choix, raisons, options écartées, objections, et *ce qui nous ferait changer d'avis*. Ce registre a deux usages. Il évite de rejuger tous les deux mois la même question. Et il permettra un an plus tard de distinguer une mauvaise décision d'une bonne décision qui a mal tourné.

**Là où la méthode se retourne.** Une gouvernance lourde peut tuer un petit projet. Trois personnes qui se voient chaque matin n'ont besoin ni de matrice ni de comité ; une règle sur ce qu'elles ne peuvent pas décider seules suffit. Une hiérarchie très forte neutralise aussi tout circuit d'alerte sur le papier, parce que chacun sait ce qui arrive à ceux qui l'empruntent. À Rivemont, Mme Leroux ne contredira pas un élu en réunion. Il faut aller lui demander, seul à seul, et rapporter le fait sans la nommer.

Un dernier cas dépasse la gouvernance de projet. Si une alerte porte sur un crime, un délit ou une menace pour l'intérêt général, la loi protège, sous conditions, la personne qui la signale. Le chapitre 78 y revient.

## 32.7 Exercice : réparer une diapositive

Voici la diapositive présentée à la direction : *« Avancement global : 82 %. Statut : VERT. Point d'attention : la reprise des données nécessite une vigilance particulière. Prochaine étape : consolidation du planning. »* Et voici ce que sait l'équipe : 31 % des fiches testées sont fausses ; le contrôle manuel demande 60 jours de travail ; l'équipe en a 20 ; la bascule est dans sept semaines ; personne n'a décidé quelles fiches corriger en premier.

**À produire :** la page qui doit remplacer la diapositive, et la décision demandée.

??? success "Corrigé"

    > **Question.** Comment basculer dans sept semaines avec des données que nous ne pouvons pas toutes corriger ?
    >
    > **Fait.** 31 % des fiches testées sont fausses. Tout corriger demande 60 jours de travail ; nous en avons 20.
    >
    > **Options.**
    > A. *Décaler de huit semaines* et tout corriger.
    > B. *Basculer à la date prévue avec un tiers des fiches corrigées*, choisies parmi celles des clients les plus exposés. Les autres portent la mention « non vérifiée » et sont contrôlées à chaque intervention.
    > C. *Renforcer l'équipe* de deux personnes des services clients pendant cinq semaines, et retarder d'autant les interventions planifiées.
    >
    > **Recommandation.** B, à condition que les clients critiques représentent moins d'un tiers des fiches. Nous le saurons vendredi.
    >
    > **Ce que nous ignorons.** La nature des erreurs : une adresse fausse et une version fausse n'ont pas la même gravité.
    >
    > **Date limite.** Vendredi prochain. Après, l'option C n'aura plus le temps de produire son effet.

    Recommander A ou C est recevable. Ce qui compte : la direction reçoit un choix, avec ses coûts, à un moment où elle peut encore choisir.

    Les « 82 % » disparaissent. Ils additionnaient des écrans terminés et des données fausses.

    **Erreur fréquente.** Passer la pastille au rouge et garder le même texte.

## 32.8 À retenir

Un comité se juge au nombre de ses décisions. Le RACI répartit le travail, et un tableau de seuils répartit les décisions. Une personne répond de l'effet, et l'on sait ce qu'elle a abandonné pour lui. L'information s'adoucit en montant : on transmet l'alerte dans ses mots d'origine. Les vetos sont rares, nominatifs, et bornés.

**Question de transfert.** Qu'est-il arrivé à la dernière personne qui a annoncé un retard dans votre organisation ?

**Pour continuer.** Chapitre 48 pour le rôle du sponsor, chapitre 78 pour porter une contradiction, chapitre 66 pour l'acceptation d'un risque.

**Bibliographie commentée.** *Évaluation publique :* le rapport de la Cour des comptes, p. 55 et 56, avec son encadré sur le prélèvement à la source. *Décision de sanction :* l'avis final de la PRA contre TSB, lisible et précis ; l'établissement a accepté de régler l'affaire, et le texte expose la position de l'autorité.

[^c32-pas]: Cour des comptes, [*La conduite des grands projets numériques de l'État*](https://www.ccomptes.fr/fr/publications/la-conduite-des-grands-projets-numeriques-de-letat), communication à la commission des finances du Sénat, juillet 2020, p. 19-20 (ONP) et p. 55-56 (prélèvement à la source).
[^c32-tsb]: Prudential Regulation Authority, [*Final Notice, TSB Bank plc*](https://www.bankofengland.co.uk/-/media/boe/files/prudential-regulation/regulatory-action/final-notice-from-pra-to-tsb-bank.pdf), décembre 2022.

---
