---
title: Chapitre 29 — Mettre les contraintes dans le cahier des charges
source: IT/10 Management & stratégie/Management stratégique — Tome II, Concevoir et piloter une transformation numérique.md
note: Management stratégique — Tome II, Concevoir et piloter une transformation numérique
up:
- - Management stratégique — Tome II, Concevoir et piloter une transformation numérique
  - ../index.md
- - Partie VI — Dessiner l'organisation cible
  - index.md
---

## 29.1 « La solution devra être sécurisée »

M9. Le cahier des charges est prêt à partir. Le chapitre 11, intitulé « Exigences non fonctionnelles », tient sur une demi-page : *« La solution devra être sécurisée, respectueuse du RGPD, accessible, éco-responsable et réversible. »*

Les quatre fournisseurs répondront oui. Vous le savez déjà.

Comment réécrire cette phrase pour qu'un fournisseur puisse répondre non ?

## 29.2 Ce qu'est une exigence vérifiable

Une exigence est utile si deux personnes qui ne s'aiment pas, l'une chez le client et l'autre chez le fournisseur, arrivent à la même conclusion après l'avoir testée. Elle contient : une **situation**, un **résultat observable**, un **seuil** et une **façon de vérifier**.

| Formule creuse | Exigence vérifiable | Vérification |
|---|---|---|
| « Sécurisée » | Un compte de prestataire désactivé perd tout accès en moins de 5 minutes, sessions ouvertes comprises | Essai en recette, sur trois comptes |
| « Respectueuse du RGPD » | Les traces d'intervention sont effacées ou rendues anonymes après la durée fixée par HELIOMED, avec un relevé mensuel | Examen du relevé et d'un échantillon |
| « Accessible » | Une personne aveugle peut déclarer une panne sans aide, avec un lecteur d'écran courant | Essai par deux personnes concernées, et audit selon le référentiel applicable |
| « Éco-responsable » | L'application fonctionne sur les terminaux actuels des techniciens, achetés il y a cinq ans | Essai sur ces terminaux |
| « Réversible » | L'ensemble des données est restitué dans un format documenté en moins de 10 jours, et relu par un outil tiers | **Essai réel** avant la fin du pilote |
| « Disponible » | Interruption cumulée inférieure à 4 heures par mois, mesurée côté utilisateur | Sonde indépendante |

La colonne de droite a un effet immédiat. Deux fournisseurs sur quatre ont demandé à « préciser » l'essai de restitution. C'était la réponse la plus instructive de la consultation.

## 29.3 Six familles à ne pas oublier

**La sécurité.** On part des scénarios redoutés : un compte de prestataire volé, un administrateur malveillant, un fournisseur compromis. Chaque scénario donne une ou deux exigences. Recopier un catalogue de deux cents mesures produit deux cents « oui ».

**La vie privée.** Le RGPD demande la protection des données **dès la conception et par défaut** (article 25), et une analyse d'impact lorsque le traitement présente un risque élevé pour les personnes (article 35). Léa Cassin intervient *avant* le choix de l'outil.

**La sûreté** (*safety*) protège les personnes contre les conséquences d'un dysfonctionnement. La sécurité (*security*) protège le système contre des malveillances. Les deux se rencontrent sur une pompe à perfusion. Le règlement européen sur les dispositifs médicaux impose des exigences de sécurité informatique aux logiciels concernés, et des lignes directrices européennes les détaillent[^c29-mdcg].

**L'accessibilité.** En France, les services en ligne publics et ceux de certaines grandes entreprises doivent être accessibles aux personnes handicapées, en application de l'article 47 de la loi du 11 février 2005, et le référentiel d'évaluation s'appelle le **RGAA**. Depuis le 28 juin 2025, des obligations issues d'une directive européenne visent aussi plusieurs services privés, comme le commerce en ligne. Pour les outils internes, pensez aux vôtres : un technicien qui distingue mal le rouge du vert existe déjà dans l'équipe.

**La sobriété.** Un équipement conservé deux ans de plus compte en général davantage qu'une page web allégée. La question prioritaire est donc : *cette solution nous oblige-t-elle à renouveler du matériel qui fonctionne ?* Un référentiel public d'écoconception des services numériques, le RGESN, aide à formuler le reste.

**La réversibilité.** Elle se teste avant d'en avoir besoin. Le chapitre 34 en donne les clauses.

## 29.4 Quand les contraintes se contredisent

Ces familles ne sont pas des cases à cocher côte à côte. Elles se heurtent.

*Traçabilité contre vie privée.* Hélène Fabre veut conserver chaque geste pendant la vie du dispositif. Léa Cassin veut conserver le moins possible. Les deux s'appuient sur un texte. **Résolution :** séparer les deux données. Ce qui a été fait à la pompe est conservé longtemps. L'identité de l'intervenant l'est aussi dans le dossier réglementaire, avec un accès restreint et motivé. Les indicateurs de durée par personne ne sont pas produits.

*Authentification contre accessibilité.* Une application sur téléphone avec reconnaissance du visage exclut ceux qui portent un masque, n'ont pas de téléphone récent ou ne peuvent pas s'en servir. **Résolution :** deux moyens équivalents en sécurité, dont une clé physique, dès l'ouverture.

*Disponibilité contre sobriété.* Un second centre de données double une partie de la consommation. **Résolution :** le secours ne couvre que les fonctions critiques, et le reste accepte une journée d'arrêt.

*Sécurité contre sûreté.* Si l'authentification tombe en panne, faut-il bloquer l'accès à une pompe, ou l'ouvrir ? Côté sécurité, on bloque. Côté sûreté, un patient attend. **Résolution :** un accès de secours, sous scellé, tracé, dont chaque usage est examiné le lendemain.

```mermaid
flowchart TD
    C["Deux contraintes s'opposent"] --> Q1{"L'une est-elle<br/>une obligation légale ?"}
    Q1 -- "une seule" --> P["Elle fixe la limite ;<br/>l'autre s'adapte à l'intérieur"]
    Q1 -- "les deux, ou aucune" --> Q2{"Peut-on les séparer :<br/>données, moments, personnes ?"}
    Q2 -- oui --> S["Séparer"]
    Q2 -- non --> Q3["Faire trancher par écrit<br/>par celui qui répond des conséquences"]
```


*La plupart des conflits se résolvent à la deuxième question. La troisième est une décision de direction, pas un arbitrage d'ingénieur.*

## 29.5 Exiger beaucoup, ou exiger juste ?

Certains acheteurs multiplient les exigences pour se protéger. Chacune réduit le nombre de fournisseurs capables de répondre et augmente le prix, et la masse dissimule les cinq qui comptent. D'autres en écrivent peu et s'en remettent à la confiance. Ils découvriront que rien ne les protège.

Le critère de tri est la **conséquence d'un refus**. Si un fournisseur répond non, l'écarte-t-on ? Si oui, l'exigence est *éliminatoire*, et il en faut moins de dix. Sinon, c'est un *critère de comparaison*, avec une note. Ce qui n'est ni l'un ni l'autre n'a rien à faire dans le document.

## 29.6 Une méthode : l'atelier des contradictions

Réunissez en deux heures ceux qui portent les contraintes : sécurité, protection des données, réglementaire, accessibilité, exploitation, et deux utilisateurs. Chacun apporte **trois** exigences au maximum, rédigées selon le modèle du § 29.2. On les affiche. On cherche les paires qui se contredisent. On résout, ou l'on note qui doit trancher.

La limite de trois oblige à choisir. L'atelier produit un effet secondaire précieux : Claire et Léa découvrent qu'elles demandent souvent la même chose avec des mots différents, comme savoir qui accède à quoi, et se mettent à présenter leurs exigences ensemble.

**Là où la méthode se retourne.** Une solution standard achetée par des milliers de clients ne s'adaptera pas à votre cahier des charges. Il faut alors inverser : lire ce que le contrat garantit, tester soi-même, et décider si l'écart est acceptable. C'est la situation d'Atelier Martin. Ses exigences tiennent en trois phrases, à vérifier lui-même pendant l'essai gratuit : *puis-je récupérer mes fichiers ? puis-je couper l'accès d'un salarié qui part ? qui répond si cela tombe en panne un lundi ?*

## 29.7 Exercice : réécrire

Réécrivez ces quatre phrases, puis trouvez une contradiction entre deux d'entre elles.

1. « Les mots de passe devront être complexes. »
2. « L'application sera simple d'utilisation pour les soignants. »
3. « Les sessions se fermeront rapidement en cas d'inactivité. »
4. « Le fournisseur assurera un support réactif. »

??? success "Corrigé"

    1. « L'authentification n'utilise aucun mot de passe seul. Un essai de connexion avec un mot de passe volé échoue. » L'exigence initiale décrivait un moyen ; celle-ci décrit un résultat.
    2. « Six infirmières sur huit, sans formation, enregistrent une perfusion en moins de 90 secondes. » Huit personnes ne donnent qu'une indication, et elles trouveront les plus gros défauts.
    3. « Sans action pendant *n* minutes, l'écran se verrouille ; la reprise prend moins de 5 secondes avec un badge. » La valeur de *n* se fixe avec les soignants.
    4. « Un technicien capable d'agir répond en moins de 30 minutes, 24 h/24, pour une panne qui empêche la prescription. Pénalité : … »

    *Contradiction :* 2 et 3. Une soignante interrompue dix fois par heure, obligée de se reconnecter dix fois, laissera sa session ouverte ou partagera son badge. Le verrouillage court affaiblit alors la sécurité qu'il visait. La résolution est dans la seconde moitié de la version réécrite : ce n'est pas la durée qui compte, c'est le coût de la reprise.

    **Erreur fréquente.** Ajouter des adjectifs : « très réactif », « particulièrement simple ».

## 29.8 À retenir

Une exigence décrit une situation, un résultat, un seuil et un essai. On part des scénarios, pas des catalogues. Les contraintes se contredisent, et la plupart des conflits se résolvent en séparant les données, les moments ou les personnes. Moins de dix exigences éliminatoires suffisent, et la réversibilité se teste avant d'en avoir besoin.

**Question de transfert.** Prenez la dernière exigence de sécurité que vous avez transmise à un fournisseur. Pouvait-il répondre non ?

**Pour continuer.** Chapitre 33 pour l'achat, chapitre 34 pour les clauses, chapitre 68 pour l'authentification et ses alternatives. [Architecture des systèmes d'information](../../../infrastructure/architecture-des-systemes-d-information/index.md) traite la disponibilité et la reprise.

**Bibliographie commentée.** *Textes applicables :* RGPD, articles 25 et 35 ; loi n° 2005-102, article 47 ; règlement 2017/745, annexe I. *Référentiels publics :* le [RGAA](https://accessibilite.numerique.gouv.fr/) et le RGESN, gratuits ; vérifiez la version en vigueur et votre situation, car les obligations dépendent de la nature et de la taille de l'organisme.

[^c29-mdcg]: Règlement (UE) 2017/745, annexe I, notamment le point 17 ; groupe de coordination en matière de dispositifs médicaux, *MDCG 2019-16 rev. 1, Guidance on Cybersecurity for medical devices*, juillet 2020. La qualification d'un logiciel de maintenance au regard de ce règlement est une question juridique à instruire au cas par cas.

---
