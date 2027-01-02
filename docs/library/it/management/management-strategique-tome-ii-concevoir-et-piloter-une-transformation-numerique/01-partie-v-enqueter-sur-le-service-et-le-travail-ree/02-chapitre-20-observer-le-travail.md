---
title: Chapitre 20 — Observer le travail
source: IT/10 Management & stratégie/Management stratégique — Tome II, Concevoir et piloter une transformation numérique.md
note: Management stratégique — Tome II, Concevoir et piloter une transformation numérique
up:
- - Management stratégique — Tome II, Concevoir et piloter une transformation numérique
  - ../index.md
- - Partie V — Enquêter sur le service et le travail réel
  - index.md
---

## 20.1 Ce que la procédure ne dit pas

M1. La procédure d'intervention à distance tient en neuf étapes. Vous demandez à Bastien Roche s'il la suit. *« Oui, bien sûr. »* Vous passez la nuit avec lui.

À 22 h 40, une demande arrive. Il ouvre la procédure, puis un tableur nommé *« vrai_suivi_v7 »*. Il y cherche le nom de l'hôpital et lit une remarque : *« appeler Jeanne, pas le standard »*. Il téléphone à Jeanne. Il ouvre une messagerie personnelle et demande à un technicien de Norélis si « c'est encore l'alimentation ». La réponse arrive en deux minutes. Il répare. Puis il ouvre l'outil officiel et remplit les neuf étapes, avec des horaires ronds.

Vous notez tout. Que faites-vous de ce que vous venez de voir ?

## 20.2 Le travail prescrit et le travail réel

L'ergonomie de langue française a établi depuis longtemps une distinction qui devrait figurer en tête de tout projet. Le **travail prescrit** est ce que l'on demande de faire. Le **travail réel** est ce que les gens font pour y arriver, compte tenu de ce que personne n'avait prévu[^c20-ergo]. L'écart entre les deux n'est pas un défaut. C'est l'endroit où se loge la compétence.

Dans *vrai_suivi_v7*, il y a quatre ans d'apprentissage : les bons interlocuteurs, les pannes récurrentes, les heures où un service ne veut pas être dérangé. Le projet de remplacement n'en sait rien, puisque le cahier des charges a été rédigé à partir de la procédure.

Quand un outil ignore le travail réel, trois choses peuvent se produire. Les gens continuent à côté, et l'on a payé un système de plus. Ils s'y plient, et la qualité baisse sans que l'on comprenne pourquoi. Ou ils partent.

L'anthropologue Lucy Suchman, en observant des utilisateurs devant un photocopieur, a montré que les plans ne déterminent pas l'action : ils sont une ressource parmi d'autres, que l'on ajuste sans cesse à la situation[^c20-suchman]. Une procédure ressemble davantage à une carte qu'à des rails.

## 20.3 Le contournement, faute ou renseignement ?

Un ingénieur en sécurité voit dans cette nuit quatre écarts : un fichier non maîtrisé, une messagerie personnelle, une information transmise à un prestataire, des horaires reconstitués. Ce sont de vrais risques.

Il y a deux façons de réagir. La première considère que la règle est bonne et que l'écart est un manquement : on rappelle, on bloque, on sanctionne. Elle a pour elle la clarté, et elle est parfois obligatoire.

La seconde considère que l'écart renseigne sur la règle. Un **contournement** (*workaround*) répété par des gens compétents signale un besoin que l'outil officiel ne sert pas. Elle demande : *qu'est-ce que ce fichier fait que notre système ne fait pas ?*

Le fait qui les départage est la fréquence. Un écart isolé renseigne sur une personne. Un écart partagé par toute une équipe renseigne sur l'organisation.

Les deux lectures se combinent dans l'action, à condition de respecter un ordre : **comprendre, remplacer, puis interdire**. Interdire la messagerie personnelle avant d'avoir offert un moyen de joindre Norélis la nuit ralentirait les réparations et rendrait la pratique invisible. Un point échappe à cet ordre. Les horaires reconstitués dans un dossier qui touche un dispositif médical ne peuvent pas attendre. Vous en parlez à Hélène Fabre dès le lendemain, avec l'accord de Bastien, et en présentant le problème comme ce qu'il est : *un outil qui ne permet pas de saisir pendant qu'on répare.*

## 20.4 Observer sans nuire

Être observé change le comportement, et peut inquiéter à juste titre. Le technicien se demande qui lira vos notes. Cinq règles sont à respecter, et elles conditionnent tout le reste.

- **Dire pourquoi vous êtes là**, et ce que vous ne ferez pas : aucune évaluation individuelle.
- **Demander l'accord** de la personne, et prévenir son responsable et les représentants du personnel quand l'observation est organisée à l'échelle d'un service.
- **Ne rien rapporter de nominatif.** « Un technicien de nuit » suffit. Dans une équipe de trois personnes, même cela désigne quelqu'un : il faut alors regrouper.
- **Revenir montrer vos notes** avant de les utiliser. La personne corrigera des erreurs, et retirera peut-être une phrase.
- **S'arrêter** si votre présence gêne une opération délicate.

Ce que l'on apprend sous la promesse de ne pas sanctionner ne doit jamais servir à sanctionner. Une seule entorse et plus personne ne vous montrera rien. La promesse a toutefois une limite, que l'on annonce *avant* : un danger immédiat pour une personne sera signalé.

## 20.5 Quatre sources, aucune suffisante

Chaque façon de connaître le travail a son angle mort. On les croise.

| Source | Ce qu'elle donne | Ce qu'elle cache |
|---|---|---|
| Entretien | Le sens, les raisons, l'histoire | Ce que l'on fait sans s'en apercevoir |
| Observation | Les gestes, les interruptions, les outils réels | Les cas rares, et ce que l'on évite devant vous |
| Traces informatiques | Les heures, les volumes, la durée | Ce qui s'est passé hors du système, et l'heure vraie de la saisie |
| Analyse d'incident | Le fonctionnement sous tension | Les jours où tout s'est bien passé |

Dans notre nuit, la trace officielle indique une réparation de 23 h 00 à 23 h 30. Vos notes disent de 22 h 52 à 23 h 04, puis dix-huit minutes de saisie. La trace n'est pas fausse par malveillance. Elle décrit ce que l'outil permettait d'écrire.

## 20.6 Quand on croit la machine plutôt que les gens

Cette question a connu une réponse tragique. À partir de 2000, les agences du Post Office britannique utilisent le système Horizon, fourni par Fujitsu, pour tenir leurs comptes. Des gérants constatent des manquants qu'ils ne s'expliquent pas. Ils appellent l'assistance. Ils protestent. L'entreprise leur oppose les chiffres du système, leur réclame l'argent et en poursuit un grand nombre pour vol ou fausse comptabilité.

En décembre 2019, le juge Fraser rend une décision très détaillée sur le fonctionnement de Horizon. Il conclut que des erreurs du logiciel pouvaient créer des écarts apparents dans les comptes des agences, et que **cela s'était effectivement produit, à de nombreuses reprises**. La première version du système n'était, selon ses termes, pas « remotely robust ». Horizon n'alertait pas les gérants de ces erreurs. Fujitsu pouvait accéder aux données à distance. Et le Post Office dépendait de Fujitsu pour savoir si un écart venait d'un défaut du système[^c20-bates].

Le premier volume du rapport de l'enquête publique, en juillet 2025, estime probable qu'environ **1 000 personnes** ont été poursuivies et condamnées au Royaume-Uni sur la base d'éléments issus de Horizon, et qu'entre 50 et 60 autres ont été poursuivies sans être condamnées. Il rapporte que, selon leurs familles, treize personnes se sont donné la mort à cause de ces événements ; le président de l'enquête précise qu'il ne peut établir ce lien avec certitude, et qu'il ne l'exclut pas comme réelle possibilité[^c20-horizon]. Les volumes consacrés aux responsabilités n'étaient pas publiés au moment où ce cours a été arrêté. Il faut donc distinguer ce qui est établi, les défauts du logiciel et l'ampleur des dommages, de ce qui reste à trancher, la part de chacun.

Pour qui enquête sur le travail, ce cas donne trois règles.

1. **Un témoignage qui contredit une trace est un signal à instruire**, et non une erreur à corriger. Plusieurs témoignages semblables sont une alerte.
2. **Celui qui conteste doit pouvoir accéder aux données** qui lui sont opposées. Les gérants ne le pouvaient pas.
3. **Celui qui exploite le système ne peut pas être seul juge de ses défauts.**

```mermaid
flowchart TD
    E["Un écart entre ce que dit le système<br/>et ce que dit la personne"] --> Q1{"D'autres personnes<br/>signalent-elles la même chose ?"}
    Q1 -- oui --> S["Suspecter d'abord le système :<br/>faire examiner par un tiers"]
    Q1 -- "non, ou on ne sait pas" --> Q2{"La personne a-t-elle accès<br/>aux données qui l'accusent ?"}
    Q2 -- non --> A["Lui donner accès avant toute conclusion"]
    Q2 -- oui --> R["Reconstituer ensemble le déroulement"]
    A --> R
    R --> C["Conclure, avec ce qui reste incertain"]
```


*Une démarche simple. Sa première question suppose que quelqu'un centralise les signalements, ce qui manquait.*

## 20.7 Une méthode : la journée d'observation

Préparez une feuille de quatre colonnes : **heure, ce qui se passe, outil ou personne sollicitée, remarque**. Notez les faits et gardez vos interprétations dans la dernière colonne. Comptez trois choses : les interruptions, les changements d'outil, les ressaisies. Posez une seule question, au bon moment : *« Comment avez-vous su que… ? »* Elle révèle le savoir que la personne ne pense pas à mentionner.

Observez au moins une période normale, une période chargée et une nuit. Trois observations ne prouvent pas une fréquence. Elles donnent une liste de phénomènes, que l'on cherchera ensuite à compter dans les traces.

Résultat de trois jours chez HELIOMED : en moyenne sept changements d'outil par demande ; deux saisies de la même information ; un tableur parallèle dans *chacune* des trois équipes, avec des colonnes presque identiques. Les trois équipes ont inventé, sans se concerter, le même système manquant.

**Là où la méthode se retourne.** Observer suppose un travail visible. Une analyste qui réfléchit une heure devant un journal d'événements n'offre rien à voir. On lui demandera plutôt de commenter à voix haute un cas déjà traité. Et chez Atelier Martin, où chacun travaille à trois mètres des autres, une « journée d'observation » annoncée mettrait tout le monde mal à l'aise. Aidez à charger un camion, et posez vos questions.

## 20.8 Exercice : les deux versions

Une entreprise de transport a installé un outil qui mesure les temps de pause des préparateurs de commandes. L'outil signale 47 minutes de « pause non déclarée » pour une préparatrice, le 12. Elle affirme avoir travaillé sans arrêt. Pièces : le lecteur de codes de l'allée 7 est connu pour « décrocher » ; l'outil compte comme pause toute période de plus de cinq minutes sans lecture ; deux collègues ont eu le même écart en mars ; le responsable a déjà préparé un avertissement.

**À produire :** ce que mesure réellement l'outil, les vérifications à faire, et la réponse au responsable.

??? success "Corrigé"

    L'outil mesure l'absence de lecture de codes pendant plus de cinq minutes. Le mot « pause » est une interprétation ajoutée par le fournisseur. Une panne de lecteur, un rayonnage à réorganiser ou l'aide donnée à un collègue produisent la même trace.

    *Vérifications.* L'allée où elle travaillait le 12 ; les journaux techniques du lecteur ; les lectures des autres préparateurs dans la même allée au même moment ; les commandes qu'elle a terminées ce jour-là. Les données doivent lui être montrées.

    *Réponse.* « Je te demande de suspendre l'avertissement. Nous avons une panne connue dans l'allée 7 et deux écarts semblables en mars. Tant que nous n'avons pas regardé, la seule chose établie est un silence du lecteur. » Il faut ajouter une question plus large : les salariés et leurs représentants ont-ils été informés que cet outil servirait à contrôler les pauses ? Le chapitre 50 y revient.

    On peut retenir qu'une pause a bien eu lieu, si toutes les vérifications convergent. C'est l'ordre des opérations qui compte.

    **Erreur fréquente.** Demander à la préparatrice de *prouver* qu'elle travaillait.

## 20.9 À retenir

Le travail réel déborde toujours le travail prescrit, et l'écart contient une compétence. Un contournement partagé renseigne sur l'organisation : on comprend, on remplace, puis on interdit. Aucune source ne suffit seule. Une trace informatique est un témoignage parmi d'autres, produit par un système qui peut se tromper. Ce qui a été montré en confiance ne sert pas à punir.

**Question de transfert.** Quel tableur, dans votre organisation, arrêterait le service s'il disparaissait ce soir ?

**Pour continuer.** Chapitre 45 sur la qualité empêchée, chapitre 50 sur la surveillance des salariés, chapitre 58 sur les circuits parallèles.

**Bibliographie commentée.** *Décision de justice :* le jugement de 2019 est long et technique ; les paragraphes 960 et suivants en donnent la synthèse. *Enquête publique :* le volume 1 est consacré aux conséquences humaines et à l'indemnisation. *Ergonomie :* Guérin et ses coauteurs, manuel de référence. *Anthropologie :* Suchman, exigeante et fondatrice.

[^c20-ergo]: F. Guérin, A. Laville, F. Daniellou, J. Duraffourg et A. Kerguelen, *Comprendre le travail pour le transformer. La pratique de l'ergonomie*, Anact, 1991, plusieurs rééditions.
[^c20-suchman]: L. A. Suchman, *Plans and Situated Actions: The Problem of Human-Machine Communication*, Cambridge University Press, 1987.
[^c20-bates]: *Bates & Others v Post Office Limited (No 6: Horizon Issues)*, [2019] EWHC 3408 (QB), 16 décembre 2019, § 968-975, 991 et 995. [Texte du jugement](https://www.judiciary.uk/wp-content/uploads/2022/07/bates-v-post-office-judgment-1.pdf).
[^c20-horizon]: Post Office Horizon IT Inquiry, [*Report, Volume 1*, HC 1119](https://www.postofficehorizoninquiry.org.uk/reports-and-statements), 8 juillet 2025, § 3.8 à 3.12, 3.24 et 3.25. Les volumes suivants étaient annoncés sans date dans le point d'étape de juillet 2026.

---
