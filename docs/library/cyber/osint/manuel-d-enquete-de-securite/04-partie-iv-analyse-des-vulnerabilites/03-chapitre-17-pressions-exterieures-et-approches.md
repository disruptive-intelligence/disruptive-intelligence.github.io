---
title: Chapitre 17 — Pressions extérieures et approches
source: Cyber/02 OSINT/Méthode & enquête/Manuel d'enquête de sécurité.md
note: Manuel d'enquête de sécurité
up:
- - Manuel d'enquête de sécurité
  - ../index.md
- - Partie IV — Analyse des vulnérabilités
  - index.md
---

Personne ne se présente en disant : « Bonjour, je voudrais des secrets. » Une approche ressemble à une chance. C'est ce qui la rend difficile à reconnaître, et ce qui explique que des gens intelligents s'y laissent prendre.

## 17.1 Influence, ingérence, espionnage

Une circulaire du ministère de la Justice de janvier 2026 rappelle les traits habituels de l'**ingérence étrangère** : un caractère clandestin, une intention hostile et la volonté de peser sur la vie politique, l'opinion ou, plus largement, la souveraineté du pays. Elle la distingue de l'**influence**, qui peut être transparente et positive.[^t1-v17-just] Un centre culturel, une ambassade ou une fondation étrangère qui défendent ouvertement leurs idées exercent une influence. L'ingérence, elle, dissimule son origine ou son but.

Depuis la loi du 25 juillet 2024, commettre certaines infractions pour le compte d'une puissance étrangère constitue une circonstance aggravante. Un répertoire public des activités d'influence étrangère est par ailleurs tenu par la Haute Autorité pour la transparence de la vie publique, avec une obligation d'inscription applicable depuis le 1er octobre 2025.[^t1-v17-hatvp]

Dans l'entreprise, la menace la plus fréquente est moins spectaculaire. Un concurrent, un escroc ou un intermédiaire veut un prix, un plan, un nom. Les techniques se ressemblent, quel que soit le commanditaire.

## 17.2 Trois histoires rendues publiques

La DGSI diffuse aux entreprises de courts récits anonymes. Celui de novembre 2025 concerne les réseaux professionnels.[^t1-v17-dgsi]

Dans le premier, un cabinet de conseil étranger propose un investissement au dirigeant d'une jeune société en difficulté. L'offre est généreuse, et le cabinet ne pose presque aucune question financière. Une vérification juridique montre que ni le cabinet ni le fonds n'ont d'existence légale. Dans le deuxième, un faux représentant d'une célébrité promet à un chercheur de financer ses travaux, puis demande le paiement préalable d'une taxe. Dans le troisième, un faux profil se fait passer pour un collègue et obtient d'un salarié récemment recruté des informations sur le calendrier et les progrès techniques.

Leur point commun n'est pas la naïveté des victimes. Chaque récit part d'un **besoin réel** : trouver de l'argent, financer une recherche, bien s'intégrer dans une nouvelle équipe. Une approche ne crée pas un désir. Elle le trouve, souvent dans ce que la personne a elle-même publié.

## 17.3 Le déroulement habituel

```mermaid
flowchart TB
    A["Repérage<br/>profil, publication, salon"] --> B["Contact flatteur<br/>offre, invitation"]
    B --> C["Petite demande<br/>sans risque apparent"]
    C --> D["Contrepartie<br/>argent, service, estime"]
    D --> E["Demande plus précise"]
    E --> F["Difficulté à refuser<br/>gêne, crainte, dette"]
    B -.-> S["Signalement possible<br/>à chaque étape"]
    C -.-> S
    D -.-> S
    E -.-> S
    F -.-> S
```


Les flèches en pointillé comptent plus que les autres. On peut sortir de cette histoire à **chaque** étape. La plus dangereuse est la dernière, parce que la personne pense avoir déjà commis une faute. Une organisation bien conduite répète donc une promesse qu'elle tient : celui qui vient parler tôt sera aidé.

## 17.4 La sollicitation d'Alexandre Martin

Pendant l'entretien, à la cinquième question du mandat, Alexandre Martin raconte de lui-même.

> « En novembre, une personne m'a écrit sur mon profil professionnel. Elle disait travailler pour un cabinet étranger qui cherchait des experts. Elle proposait 400 euros pour une heure d'appel sur les capteurs maritimes. J'ai trouvé cela bien payé. J'ai demandé qui était le client final. Elle a répondu que c'était confidentiel. J'ai cessé de répondre. »

Salomé ne dit pas « vous avez été approché par un service de renseignement ». Elle n'en sait rien. Il existe des cabinets de mise en relation d'experts parfaitement légitimes. Elle note ce qui est établi, un message conservé et ses termes, puis ce qui appelle l'attention : un montant élevé, un sujet lié à son métier, un client final tu.

Elle demande s'il accepte de transmettre une copie du message. Elle le remercie. Elle informe Bruno Tessier, qui décidera d'un signalement. La DGSI encourage les organismes sensibles à prendre contact avec elle dans ce genre de cas.

**Comment ce fait est-il apprécié ?** Comme un facteur **protecteur**. Le candidat a été sollicité, ce qui décrit son attractivité et non sa faiblesse. Il a posé la bonne question, il s'est arrêté et il l'a raconté. Le compter comme un risque apprendrait à tous les futurs candidats à se taire.

## 17.5 Les autres pressions

Une pression n'est pas toujours étrangère, ni financière. Il peut s'agir d'un ancien associé qui menace de révéler un différend, d'un client qui exige une faveur, d'images intimes utilisées pour un chantage, d'un proche menacé. Dans tous ces cas, la personne est d'abord une **victime**.

| Réaction utile | Réaction nuisible |
|---|---|
| Écouter et remercier | Demander « pourquoi ne l'avez-vous pas dit plus tôt ? » |
| Conserver les messages tels quels | Faire effacer pour « tourner la page » |
| Orienter vers la police, un avocat, un service d'aide | Négocier soi-même avec le maître chanteur |
| Limiter l'information aux personnes nécessaires | Prévenir toute la hiérarchie |
| Adapter temporairement les accès, en l'expliquant | Retirer le poste comme une punition |

On ne monte pas de piège. On ne demande pas à la personne de continuer l'échange « pour voir ». Ces opérations appartiennent aux autorités, et une improvisation mettrait quelqu'un en danger.

## 17.6 Ce que l'on n'écrit pas

Trois formules reviennent dans les mauvais rapports. « Profil susceptible d'intéresser un service étranger » : tous les ingénieurs du secteur le sont. « A séjourné dans tel pays » : sans mécanisme ni date, l'information ne mène à rien. « Sa réserve lors de l'entretien interroge » : la timidité n'est pas un indice, et le chapitre 69 explique pourquoi.

## 17.7 Recevoir un signalement d'approche

Une personne vient vous voir et vous dit : « C'est peut-être rien, mais… » Les cinq minutes suivantes décident si d'autres viendront. On commence par remercier. On demande ensuite, calmement, six choses.

1. Que s'est-il passé, dans l'ordre ?
2. Par quel moyen, et avez-vous conservé les messages ?
3. Que voulait savoir cette personne, avec ses mots ?
4. Que lui avez-vous dit ou envoyé ? Ce n'est pas un reproche, j'en ai besoin pour protéger ce qui doit l'être.
5. D'autres collègues ont-ils été contactés ?
6. Comment vous sentez-vous, et avez-vous reçu une menace ?

On termine en expliquant la suite : qui sera prévenu, ce qu'il faut répondre ou ne pas répondre, quand on se reparlera. **On rappelle ensuite réellement la personne**, même pour lui dire qu'il ne s'est rien passé.

> **Réponse type à une sollicitation douteuse.** « Merci de votre message. Mon employeur demande que toute mission extérieure passe par lui. Vous pouvez lui écrire à l'adresse générale. » Elle est vraie, polie et n'apprend rien. Un interlocuteur sérieux écrira. Les autres disparaissent.

Il existe aussi une troisième possibilité : ne rien répondre. La DGSI conseille d'ailleurs d'**ignorer** une demande de contact douteuse sur un réseau professionnel plutôt que de la refuser, afin d'empêcher de nouvelles invitations.

## 17.8 Exercice

**Mission.** Trois messages parviennent à votre service. A : une chercheuse a donné une conférence à l'étranger ; l'organisateur a payé l'hôtel, puis lui a demandé, un mois plus tard, « juste les données brutes pour un étudiant ». B : un technicien a accepté une demande de contact d'un « nouveau comptable du siège » ; le service du personnel ne connaît pas cette personne. C : une directrice reçoit chaque semaine des offres d'emploi de chasseurs de têtes. La chercheuse écrit que la demande date de mars, mais le message joint porte la date de mai. Classez, évaluez et répondez.

**Corrigé.** B est prioritaire : le faux profil est établi par le service du personnel, d'autres collègues sont sans doute visés. On prévient tout le site, on signale le profil à la plateforme et on demande simplement au technicien ce qu'il a échangé. A présente un déroulement classique, prise en charge puis demande modeste. Il peut aussi s'agir d'une demande scientifique ordinaire. On vérifie si les données peuvent être partagées, on répond par le canal officiel et l'on conserve le message. L'écart entre mars et mai s'éclaircit en une question : la conférence avait lieu en mars. C ne présente rien d'anormal.

**Évaluation.** A : possible, à suivre. B : établi pour le faux profil, inconnu pour son auteur. C : écarté. On ne qualifie dans aucun cas l'origine étatique, faute d'élément.

[^t1-v17-just]: Ministère de la Justice, [circulaire JUSD2600489C relative à la lutte contre les ingérences étrangères](https://www.justice.gouv.fr/sites/default/files/2026-01/JUSD2600489C.pdf), janvier 2026.
[^t1-v17-hatvp]: Vie publique, [loi du 25 juillet 2024 visant à prévenir les ingérences étrangères en France](https://www.vie-publique.fr/loi/293529-prevenir-les-ingerences-etrangeres-loi-du-25-juillet-2024), et HATVP, [présentation de la mission relative à l'influence étrangère](https://www.hatvp.fr/rapports_activite/rapport_2024/pdf/Focus_Mission_encadrement_de_Influence_etrangere.pdf).
[^t1-v17-dgsi]: DGSI, [« flash ingérence » n° 116](https://iccf.uca.fr/medias/fichier/flash-ingerence-116-3_1765188591816-pdf), novembre 2025.
