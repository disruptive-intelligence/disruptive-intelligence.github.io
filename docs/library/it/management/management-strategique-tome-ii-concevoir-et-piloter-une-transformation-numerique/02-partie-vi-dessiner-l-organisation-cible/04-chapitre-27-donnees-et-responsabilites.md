---
title: Chapitre 27 — Données et responsabilités
source: IT/10 Management & stratégie/Management stratégique — Tome II, Concevoir et piloter une transformation numérique.md
note: Management stratégique — Tome II, Concevoir et piloter une transformation numérique
up:
- - Management stratégique — Tome II, Concevoir et piloter une transformation numérique
  - ../index.md
- - Partie VI — Dessiner l'organisation cible
  - index.md
---

## 27.1 Trois hôpitaux qui n'en font qu'un

M7. Le fichier des clients contient 236 lignes. HELIOMED a 210 établissements. *« Centre hospitalier de Valmont »*, *« CH VALMONT »* et *« Valmont – site B »* désignent deux lieux, dont l'un a fermé. Le nouvel outil doit les connaître avant la bascule.

Vous demandez qui peut dire laquelle des trois lignes est la bonne. L'informatique répond que c'est au commerce. Le commerce, aux services clients. Les services clients, à l'informatique.

Comment sortez-vous de ce cercle ?

## 27.2 Quatre rôles autour d'une donnée

Une donnée n'appartient à personne au sens de la propriété. Elle a besoin que quatre responsabilités soient attribuées.

**Le responsable de la donnée** (*data owner*) est un cadre métier. Il décide de sa définition, de son niveau de qualité et de qui peut l'utiliser. Il répond de ses erreurs.

**L'intendant** (*data steward*) la tient à jour au quotidien. Il traite les anomalies.

**L'exploitant** technique la conserve, la protège et la sauvegarde.

**L'utilisateur** s'en sert, et signale ce qui lui paraît faux.

Le cercle du début vient de la confusion entre le premier et le troisième. L'informatique *héberge* le fichier. Elle ne peut pas savoir si Valmont a fermé. Attribuer la donnée « établissement » à Inès Caron, et son intendance à une personne des services clients, prend une heure. Cette heure fait défaut dans un nombre surprenant de projets.

## 27.3 La donnée qui fait foi

Une **donnée de référence** (*master data*) est partagée par plusieurs systèmes : client, produit, site, personne. Pour chacune, il faut dire **quel système fait foi**. Les autres en reçoivent une copie et ne la modifient pas.

La qualité se décrit par des critères séparés, parce qu'ils ne se corrigent pas de la même façon.

| Critère | Question | Mesure sur le parc d'HELIOMED |
|---|---|---|
| Complétude | Manque-t-il des valeurs ? | 7 % des pompes sans numéro de version |
| Exactitude | Est-ce vrai ? | 6 erreurs sur 100 pompes vérifiées sur place |
| Unicité | Y a-t-il des doublons ? | 26 lignes de trop sur 236 |
| Fraîcheur | À quel point est-ce en retard ? | Jusqu'à 11 jours |
| Cohérence | Deux systèmes disent-ils la même chose ? | 4 % d'écarts entre Registre et Iris |

Seule l'exactitude oblige à sortir du bureau. C'est donc elle que l'on oublie. Un fichier peut être complet, sans doublon, cohérent partout, et faux.

Jusqu'où pousser la qualité ? Viser 100 % coûte une fortune. Le bon niveau dépend de l'**usage**. Une adresse légèrement fausse dans une enquête de satisfaction n'a pas d'importance. Une version de logiciel fausse conduit Bastien à appliquer la mauvaise procédure à une pompe.

## 27.4 Les usages permis

Une donnée collectée pour une raison ne peut pas servir librement à une autre. Pour les données personnelles, le règlement général sur la protection des données (RGPD) en fait un principe : la **limitation des finalités**[^c27-rgpd]. Or les traces d'intervention sont des données personnelles, puisqu'elles disent qui a fait quoi et à quelle heure.

La même trace sert à prouver ce qui a été fait sur un dispositif médical, à enquêter sur un incident et à améliorer le processus. Elle *pourrait* servir à comparer la vitesse des techniciens. Les trois premiers usages sont prévus. Le quatrième ne l'est pas, et Léa Cassin, la déléguée à la protection des données, demande qu'on l'écrive. Si l'on n'écrit rien, quelqu'un l'utilisera un jour de bonne foi, et la confiance sera perdue. L'atelier 10 est consacré à cette négociation.

## 27.5 Migrer, c'est réconcilier

Transférer des données d'un système à l'autre paraît être une opération technique. C'est surtout une suite de **décisions** : que fait-on des 26 lignes de trop ? des pompes sans version ? de celles qui ont été jetées il y a six ans ? Chacune revient au responsable de la donnée.

La **réconciliation** prouve que rien ne s'est perdu. Elle compare la source et la destination à trois niveaux.

1. **Les comptes.** Combien de lignes avant, combien après, et chaque différence est-elle expliquée ?
2. **Les totaux de contrôle.** La somme des pompes par établissement est-elle la même ? Le nombre de pompes par version ?
3. **Les cas.** On tire au hasard cinquante fiches et l'on compare champ par champ, puis l'on ajoute vingt cas difficiles choisis exprès.

| | Source | Destination | Écart | Explication |
|---|---:|---:|---:|---|
| Établissements | 236 | 210 | −26 | 21 doublons fusionnés, 5 fermés |
| Pompes | 6 412 | 6 388 | −24 | 19 mises au rebut ; **5 sans explication** |
| Passerelles | 731 | 731 | 0 | |

Cinq pompes sur 6 412, moins d'un pour mille. Le chef de projet propose de passer outre. Hélène Fabre refuse. Une pompe disparue du registre est une pompe que l'on ne saura pas rappeler en cas de défaut. On les retrouve en deux jours : elles étaient prêtées. L'information manquante était *« prêt »*, un statut que le nouvel outil ne prévoyait pas.

Un écart inexpliqué de cinq lignes vaut davantage qu'un écart expliqué de cinq cents. Il signale une règle que l'on ignore.

```mermaid
flowchart TD
    A["Extraire la source, la figer"] --> B["Nettoyer : le responsable métier décide"]
    B --> C["Charger dans la destination"]
    C --> D{"Comptes, totaux, cas :<br/>tout écart est-il expliqué ?"}
    D -- non --> E["Chercher la règle oubliée"]
    E --> B
    D -- oui --> F["Le responsable signe la réconciliation"]
    F --> G["Source en lecture seule, puis archivée"]
```


*La signature est celle du métier. L'informatique atteste du transfert, pas de la vérité des données.*

## 27.6 Deux conceptions

Pour certains, il faut nettoyer les données **avant** tout projet : on ne construit pas sur du sable. Pour d'autres, des données ne se nettoient que lorsqu'on s'en sert, car personne n'a d'intérêt à corriger un fichier qui ne lui rend aucun service.

Les deux ont raison à leur moment. Un grand chantier de qualité sans usage s'essouffle. Un outil livré avec des données fausses perd la confiance des utilisateurs en une semaine, et ne la regagne pas. Le compromis est de nettoyer *ce qui sert à la première étape*, à fond, et de traiter le reste à l'occasion de chaque intervention : Bastien confirme la version de la pompe qu'il répare, en un geste.

## 27.7 Une méthode : la fiche de donnée

Une page par donnée importante : nom et **définition** en une phrase ; responsable et intendant ; système qui fait foi ; qualité exigée pour l'usage le plus critique ; usages autorisés et interdits ; durée de conservation ; et **chemin d'une erreur** : qui la signale, qui la corrige, sous quel délai, qui prévient ceux qui s'en sont servis.

La dernière ligne distingue un vrai dispositif d'un document. Une erreur signalée et jamais corrigée apprend à tout le monde à ne plus signaler.

**Là où la méthode se retourne.** Nommer des responsables pour quatre cents données crée une administration que personne ne fera vivre. On commence par cinq. Chez Atelier Martin, la donnée critique est la liste des mesures de chaque client. Elle est dans un carnet, et le carnet est dans une camionnette. Le responsable est évident ; il manque une photocopie.

## 27.8 Exercice : la reprise des bénéficiaires

Rivemont migre 9 840 dossiers d'aide. Après chargement : 9 612 dossiers. Le prestataire fournit cette explication : « 201 doublons supprimés automatiquement ; 27 rejets techniques ». Vous vérifiez dix doublons : dans trois cas, il s'agissait de jumeaux.

**À produire :** le contrôle des comptes, la décision, et la règle à corriger.

??? success "Corrigé"

    *Comptes :* 9 840 − 201 − 27 = 9 612. Ils sont justes, et la migration est mauvaise. Un écart *chiffré* n'est pas un écart *expliqué*.

    *Décision :* suspendre. Trois erreurs sur dix laissent penser que des dizaines de familles ont perdu un dossier. Sur un si petit tirage, la proportion réelle est très incertaine, et la conclusion ne dépend pas de sa valeur exacte : il faut relire les 201. Cela représente une journée de travail pour deux personnes qui connaissent les familles.

    *Règle à corriger :* le prestataire fusionnait probablement les dossiers ayant même nom, même adresse et même date de naissance. Aucune fusion ne doit être automatique sans un identifiant certain. Les cas douteux vont à une personne.

    Les 27 rejets doivent être nommés un par un. « Technique » n'est pas une cause ; c'est peut-être un nom avec un accent ou une apostrophe.

    *Et ensuite :* prévenir les familles si une aide a été retardée.

    **Erreur fréquente.** Accepter parce que 97,7 % des dossiers sont passés.

## 27.9 À retenir

Une donnée a un responsable métier, un intendant, un exploitant et des utilisateurs. Un seul système fait foi. Le niveau de qualité dépend de l'usage le plus grave. Migrer oblige à décider, et se termine par une réconciliation signée où tout écart est expliqué. Les usages interdits s'écrivent aussi.

**Question de transfert.** L'inventaire des équipements de votre organisation est-il exact ? Quand quelqu'un est-il allé vérifier sur place pour la dernière fois ?

**Pour continuer.** Chapitre 38 pour la qualité des données à la bascule, chapitre 40 pour la conservation.

**Bibliographie commentée.** *Référentiel professionnel :* DAMA International, *DAMA-DMBOK : Data Management Body of Knowledge*, complet et volumineux. *Texte applicable :* RGPD, articles 5 et 6 ; la CNIL publie des [fiches pratiques](https://www.cnil.fr/fr/reglement-europeen-protection-donnees).

[^c27-rgpd]: Règlement (UE) 2016/679, article 5, paragraphe 1, point b. [Texte sur EUR-Lex](https://eur-lex.europa.eu/eli/reg/2016/679/oj?locale=fr).

---
