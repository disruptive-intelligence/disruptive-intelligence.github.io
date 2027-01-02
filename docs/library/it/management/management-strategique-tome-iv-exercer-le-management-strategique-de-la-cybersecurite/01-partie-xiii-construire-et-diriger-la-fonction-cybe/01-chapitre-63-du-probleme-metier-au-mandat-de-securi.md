---
title: Chapitre 63 — Du problème métier au mandat de sécurité
source: IT/10 Management & stratégie/Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité.md
note: Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité
up:
- - Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité
  - ../index.md
- - Partie XIII — Construire et diriger la fonction cyber
  - index.md
---

## 63.1 « Au niveau »

M31. Pierre Vasseur sort d'un dîner avec d'autres dirigeants. L'un d'eux a été paralysé douze jours par un rançongiciel. Le lendemain, il écrit à Claire Nadeau : *« Je veux que nous soyons au niveau en sécurité. Dis-moi ce qu'il te faut. »*

Claire vous transmet le message avec une question : *« Que lui répond-on ? »*

Vous avez une liste toute prête, avec des prix. L'envoyez-vous ?

## 63.2 Pourquoi la liste serait une erreur

« Au niveau » de quoi ? Du confrère, d'une norme, de la menace ? La phrase exprime une peur et n'énonce aucun objectif. Une liste de produits y répondrait par des dépenses. Elle serait peut-être acceptée, puisque la peur est fraîche. Dans six mois, la peur aura passé, et personne ne saura plus pourquoi l'on a acheté.

Un **mandat** est un accord écrit entre la direction et la fonction de sécurité. Il dit ce qu'elle doit rendre possible, ce qu'elle décide seule, ce qu'elle doit demander, ce qu'on lui donne et ce que la direction garde pour elle. Sans lui, la sécurité est responsable de tout ce qui arrive et n'a autorité sur rien.

## 63.3 Partir de ce que l'entreprise cherche à faire

On prend les objectifs de l'entreprise, trois au plus, et l'on pose toujours les mêmes questions.

| Objectif de l'entreprise | Ce qui peut l'empêcher | Résultat attendu de la sécurité | Ce que la direction doit décider |
|---|---|---|---|
| **Croissance :** vendre la garantie en Belgique et en Allemagne | Un hôpital refuse une connexion qu'il ne peut pas contrôler | Répondre en dix jours à toute question de sécurité d'un client, preuve à l'appui | Refuser les ventes qui exigent une connexion sans identité |
| **Continuité :** produire et dépanner | Un arrêt général de plusieurs jours | Redémarrer la production en moins de quatre jours | Quels systèmes passent en premier, et lesquels attendront |
| **Confiance :** rester un fabricant dont les appareils sont sûrs | Une pompe modifiée, ou simplement soupçonnée de l'être | Détecter et prouver toute modification | Qui peut suspendre une mise à jour, même contre l'avis commercial |

Lisez la deuxième colonne. Elle parle de ventes, d'usine et de patients. Le mot « rançongiciel » n'y figure pas : il est une cause possible, parmi d'autres, de l'arrêt de plusieurs jours.

La troisième colonne emploie des délais. C'est volontaire. *« Améliorer notre posture »* ne se vérifie jamais. *« Redémarrer en moins de quatre jours »* se vérifie lors d'un exercice, et se rate.

La quatrième colonne est celle que l'on oublie. Elle contient des décisions que **personne ne peut prendre à la place de la direction**. Si elle ne veut pas les prendre, la sécurité ne peut pas produire les résultats de la troisième.

## 63.4 Ce que la loi demande à la direction

La direction a longtemps pu déléguer la sécurité et l'oublier. Le droit européen l'en empêche de plus en plus.

La directive dite **NIS 2** impose des mesures de sécurité à de nombreuses entités et confie aux organes de direction le soin de les approuver et de superviser leur mise en œuvre[^c63-nis2]. En France, elle a été transposée par la loi du 23 décembre 2026[^c63-loi]. Selon le texte adopté par le Parlement, les organes de direction approuvent et supervisent les mesures de pilotage, et leurs membres doivent être formés. Il prévoit aussi d'alerter l'autorité dans les **24 heures** après la connaissance d'un incident important, puis de compléter sous 72 heures.

HELIOMED est-elle concernée ? La directive vise la fabrication de dispositifs médicaux parmi les secteurs critiques, et l'entreprise dépasse largement cinquante salariés. C'est donc très probable. La liste précise des activités dépend d'un décret que nous n'avons pas pu consulter. Rivemont dépasse le seuil de 30 000 habitants retenu pour les communes. Atelier Martin n'est pas visée, mais ses clients pourront lui demander des garanties.

Deux attitudes sont possibles. La première brandit la loi : *« vous êtes obligés »*. Elle obtient un budget et une direction agacée, qui fera le minimum. La seconde s'en sert comme d'un rendez-vous : *« vous devez approuver ces mesures ; autant que ce soient les vôtres »*. Les deux sont exactes en droit. La seconde produit un mandat.

## 63.5 Écrire le mandat

Voici celui qu'a signé Pierre Vasseur, en version courte.

> **Mandat de la fonction sécurité d'HELIOMED**
>
> *Raison d'être.* Permettre à l'entreprise de garantir ses délais, de produire et de rester digne de confiance, y compris quand on l'attaque.
>
> *Résultats attendus sous dix-huit mois.* (1) Réponse à un client en dix jours. (2) Production redémarrée en moins de quatre jours, prouvé par exercice. (3) Toute action sur une pompe attribuée à une personne.
>
> *La fonction décide seule* des règles d'accès, de la coupure immédiate d'un compte ou d'une connexion dangereuse, et du déclenchement de la cellule de crise.
> *Elle donne un avis obligatoire* sur les contrats qui donnent accès à nos systèmes et sur les projets touchant un appareil.
> *Elle ne décide pas* de prendre un risque pour l'entreprise. Ce rôle revient au directeur concerné, ou au comité au-delà de 500 k€ de perte possible.
>
> *La direction s'engage à* examiner ces résultats chaque trimestre, classer les systèmes à redémarrer, suivre une formation annuelle et répondre sous dix jours à une demande d'arbitrage.
>
> *Moyens :* sept personnes, 620 k€ par an hors salaires. *Réexamen :* dans douze mois.

La phrase la plus discutée fut *« elle ne décide pas de prendre un risque »*. Claire y tenait. Un responsable de sécurité qui accepte un risque au nom des autres en devient l'unique coupable. Un directeur qui le fait lui-même commence à poser des questions.

```mermaid
flowchart TD
    O["Ce que l'entreprise veut faire"] --> E["Ce qui peut l'en empêcher"]
    E --> R["Résultat attendu,<br/>vérifiable par un exercice ou un délai"]
    R --> D{"Qui doit décider quoi<br/>pour que ce soit possible ?"}
    D --> F["La sécurité décide"]
    D --> A["La sécurité conseille"]
    D --> X["La direction décide"]
    F --> M["Mandat signé, daté, réexaminé"]
    A --> M
    X --> M
```


*Les mesures techniques n'apparaissent pas encore. Elles viendront au chapitre 65, une fois que l'on saura à quoi elles servent.*

## 63.6 Une méthode : trois entretiens et une page

1. **Trois entretiens** de quarante minutes, avec la direction générale, un directeur opérationnel et la finance. Deux questions : *« Qu'est-ce qui doit absolument réussir dans les dix-huit mois ? Qu'est-ce qui serait insupportable ? »* N'évoquez aucune solution.
2. **Le tableau** à quatre colonnes, rempli par vous, corrigé par eux.
3. **Une page**, avec une phrase sur laquelle vous savez qu'ils vont hésiter. Si personne n'hésite, le texte ne dit rien.
4. **Une signature**, et une date de réexamen.

Comptez trois semaines. La difficulté n'est pas la rédaction. C'est d'obtenir la quatrième colonne.

**Là où la méthode se retourne.** Un mandat ne protège pas d'une direction qui signe sans lire. Le vrai test viendra au premier arbitrage, et il faut le provoquer assez vite, sur un petit sujet. Un mandat trop précis devient aussi un prétexte : *« ce n'est pas écrit »*. Chez Atelier Martin, le mandat de l'informaticien à mi-temps tient en trois phrases, accrochées dans l'atelier : *« Il peut couper Internet sans demander. Il doit dire au patron ce qui coûte plus de 300 €. Le patron teste la sauvegarde avec lui, le premier lundi du mois. »* La troisième est la meilleure. Elle engage le patron.

## 63.7 Exercice : le mandat de Rivemont

La directrice générale des services de Rivemont vous dit : « Nous venons d'être victimes d'un faux virement de 84 000 €. Il nous faut un audit complet. » Vous savez que la ville verse des aides à 4 800 demandeurs, tient l'état civil, gère deux cantines et organise une élection dans sept mois.

**À produire :** les trois objectifs, le tableau pour deux d'entre eux et la décision que la directrice devra prendre elle-même.

??? success "Corrigé"

    *Objectifs :* verser les aides à la bonne date ; tenir l'élection ; garder la maîtrise de l'argent public. L'état civil est un autre choix possible.

    | Objectif | Empêchement | Résultat attendu | Décision de la direction |
    |---|---|---|---|
    | Aides versées | Logiciel indisponible à la date de paiement | Un versement de secours possible en deux jours, essayé une fois par an | Accepter de reverser les montants du mois précédent, quitte à corriger ensuite |
    | Argent public | Changement frauduleux de coordonnées bancaires | Aucun changement sans rappel au numéro déjà connu | **Interdire toute exception, même demandée par un élu** |

    La fraude s'est probablement jouée sur une procédure, et non sur un ordinateur. Un audit complet n'aurait rien changé à la ligne deux, qui se règle cette semaine, presque sans dépense.

    Accepter l'audit, mais limité à la chaîne de paiement, est une bonne réponse aussi.

    **Erreur fréquente.** Mettre « protéger les données » comme objectif. C'est un moyen : pour quoi faire ?

## 63.8 À retenir

« Être au niveau » n'est pas un objectif. On part de ce que l'entreprise veut faire et de ce qui l'en empêcherait. Un résultat attendu se vérifie. Le mandat sépare ce que la sécurité décide, ce qu'elle conseille et ce que la direction garde. La prise de risque appartient à celui qui en tire le bénéfice. La loi donne un rendez-vous, et non une stratégie.

**Question de transfert.** Si votre direction devait citer de mémoire deux résultats attendus de la sécurité, que dirait-elle ?

**Pour continuer.** Chapitre 64 pour le rattachement, chapitre 65 pour les services, chapitre 78 pour le dialogue avec le conseil. Les obligations détaillées sont dans [Gouvernance, risques et conformité (GRC)](../../../../cyber/gouvernance/gouvernance-risques-et-conformite-grc/index.md).

**Bibliographie commentée.** *Méthode :* ANSSI, *EBIOS Risk Manager*, dont le premier atelier part des missions de l'organisation avant les menaces ; gratuit et en français. *Cadre de référence :* le *Cybersecurity Framework 2.0* du NIST (2024) a ajouté une fonction « Gouverner », utile pour vérifier que rien n'a été oublié. *Texte applicable :* la loi, et ses décrets lorsqu'ils paraîtront.

[^c63-nis2]: Directive (UE) 2022/2555 du 14 décembre 2022, [EUR-Lex](https://eur-lex.europa.eu/eli/dir/2022/2555/oj?locale=fr), article 20 pour les organes de direction et annexe II pour la fabrication de dispositifs médicaux.
[^c63-loi]: Loi n° 2026-1234 du 23 décembre 2026 relative à la résilience des infrastructures critiques et au renforcement de la cybersécurité, [*Journal officiel* du 24 décembre 2026](https://www.legifrance.gouv.fr/jorf/jo/2026/12/24/0300). Nous avons consulté le [texte adopté provisoire publié par le Sénat](https://www.senat.fr/petite-loi-ameli/2026-2027/267.html), et non la version publiée au Journal officiel : la numérotation des articles, les sanctions et les dates d'application sont à vérifier sur Légifrance.

---
