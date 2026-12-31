---
title: Chapitre 2 — Le mandat et les limites
source: Cyber/02 OSINT/Méthode & enquête/Manuel d'enquête de sécurité.md
note: Manuel d'enquête de sécurité
up:
- - Manuel d'enquête de sécurité
  - ../index.md
- - Partie I — Méthodologie d'enquête
  - index.md
---

Une recherche sur une personne commence par une autorisation écrite. Sans elle, le même geste, taper un nom et noter ce que l'on trouve, passe du travail à l'indiscrétion.

## 2.1 Qui peut demander quoi

| Cadre | Qui décide | Ce qui est possible |
|---|---|---|
| Recrutement ordinaire | L'employeur | Vérifier ce qui a un lien direct et nécessaire avec le poste |
| Poste sensible dans une entreprise | L'employeur, avec un cadre renforcé | La même règle, appliquée à des enjeux plus élevés, avec une déclaration d'intérêts |
| Enquête administrative de sécurité | L'autorité publique désignée par les textes | Consultation de fichiers, entretiens, avis (tome II) |
| Habilitation au secret | L'autorité d'habilitation, après l'avis d'un service enquêteur | Notice, enquête, décision (tome II) |
| Vérification d'un dirigeant avant une opération | L'acheteur ou l'investisseur | Sources publiques et documents remis, dans le cadre de la mission |
| Enquête après un incident | L'employeur | Établir un fait précis (tome III) |

Une entreprise ne devient pas une autorité publique parce que son activité touche à la défense. L'enquête d'habilitation appartient à l'État. L'employeur vérifie, de son côté, ce qui relève de lui. Les deux démarches peuvent se dérouler en même temps. Elles ne partagent ni les mêmes moyens, ni les mêmes dossiers.

## 2.2 Les textes qui bornent la recherche

Trois articles du code du travail suffisent à éviter la plupart des fautes au recrutement. L'article **L. 1221-6** limite les questions à ce qui permet d'apprécier la capacité à occuper l'emploi, avec un **lien direct et nécessaire**. L'article **L. 1221-8** impose d'informer le candidat des méthodes employées avant de les utiliser. L'article **L. 1221-9** interdit de collecter des informations par un dispositif qui ne lui a pas été annoncé.

La CNIL en tire une conséquence claire pour Internet.[^t1-m2-cnil] Consulter les publications d'un candidat constitue un traitement de données. On se limite aux contenus en rapport avec l'activité professionnelle. Le guide recommande d'écarter **par principe** les sources qui ne sont pas consacrées à des échanges professionnels, et de justifier toute exception par la nature du poste. Il signale aussi le risque d'erreur en cas d'homonymie. Les références auprès d'anciens employeurs sont permises, à condition que la personne en ait été informée auparavant.

S'y ajoutent les règles générales du RGPD : une finalité écrite, une base légale, des données limitées, une durée, une information claire et le respect des droits. Le guide de la CNIL précise que ni le consentement ni les mesures précontractuelles ne fournissent, en règle générale, une base adaptée à l'évaluation des candidats. On s'appuie le plus souvent sur l'**intérêt légitime**, que l'on met en balance avec les droits de la personne. Un candidat n'est pas vraiment libre de refuser : son accord ne régularise donc pas une recherche excessive.

Le **casier judiciaire** obéit à la même logique. En l'absence de texte particulier, un recruteur ne peut en principe pas demander l'extrait de casier d'un candidat. Certains métiers le prévoient expressément. On consulte alors ce qui est autorisé et l'on note « vérifié », sans archiver le document. Quant aux fichiers de police, aucun employeur n'y a accès, et aucune société sérieuse ne propose de les consulter à sa place.

Certaines informations sont écartées dès le départ. La santé, les opinions politiques, la religion, l'origine, l'orientation sexuelle ou l'appartenance syndicale n'ont pas leur place dans un tel dossier. Si l'on en rencontre une par hasard, on ne la note pas.

## 2.3 Ce que « public » autorise

Une page visible de tous reste protégée par le droit. Trois questions permettent de décider.

**Pourquoi cette information a-t-elle été rendue publique ?** Un registre d'entreprises existe pour informer ceux qui traitent avec elles. Une photo de famille n'a jamais eu cet objet.

**La personne pouvait-elle s'attendre à cet usage ?** Un profil professionnel s'adresse à des recruteurs. Un commentaire vieux de douze ans sur un forum de jardinage, non.

**En ai-je besoin pour répondre à une question du mandat ?** Si la réponse est « on ne sait jamais », elle est non.

## 2.4 Rédiger le mandat

Le mandat tient sur une page. Il contient dix éléments.

| Élément | Contenu |
|---|---|
| Référence | Numéro du dossier, date |
| Commanditaire et décideur | Noms, fonctions |
| Analyste et relecteur | Noms, absence de lien avec la personne |
| Personne concernée | Identité, poste envisagé |
| Finalité | La décision que le travail doit éclairer |
| Questions | Cinq à huit, ouvertes, liées au poste |
| Sources autorisées | Documents remis, registres, publications, entretiens |
| Exclusions | Ce que l'on ne cherchera pas |
| Critères d'arrêt | Quand le travail s'achève ou se suspend |
| Données | Base légale, destinataires, durée, information de la personne |

Les **exclusions** protègent autant que les autorisations. « Les comptes personnels, la situation de santé, les opinions et la vie des proches sont exclus » est une phrase simple. Elle évite dix discussions.

Les **critères d'arrêt** sont le grand oubli de la profession. On s'arrête quand toutes les questions ont reçu une réponse ou une limite explicite. On s'arrête quand trois recherches successives n'apportent plus rien. On suspend si une information grave sort du mandat, et l'on revient vers le commanditaire. Sans ces critères, on cherche jusqu'à trouver quelque chose, ce qui garantit de trouver quelque chose d'inutile.

## 2.5 Refuser une partie de la demande

> **Demande reçue.** « Regarde tout ce que tu peux trouver sur lui, on ne veut pas de surprise. »
>
> **Réponse.** « Je peux établir l'exactitude de son parcours, ses mandats et intérêts liés au poste, et l'exposition publique de ses fonctions. J'exclus sa vie privée et celle de ses proches : ces éléments ne sont pas nécessaires et nous n'avons pas le droit de les recueillir. Merci de me confirmer les six questions jointes. »

Cette réponse ne refuse pas le travail. Elle le rend possible. Un commanditaire comprend très bien l'argument suivant : **ce que nous n'avons pas le droit de savoir pourrait annuler tout ce que nous avons le droit de savoir.**

## 2.6 Exercice

**Mission.** Une entreprise recrute un responsable des achats. On vous transmet cette liste de vérifications. Dites, pour chacune, si vous l'acceptez, la modifiez ou la refusez.

1. Confirmer ses deux derniers emplois auprès des employeurs.
2. Lire ses comptes personnels sur les réseaux sociaux.
3. Vérifier s'il dirige une société qui vend à l'entreprise.
4. Demander la profession de ses enfants majeurs.
5. Obtenir son casier judiciaire.
6. Vérifier son diplôme auprès de l'école.
7. Appeler un ancien collègue, trouvé par vos soins, sans le lui dire.

**Corrigé.** La première est acceptée, avec information préalable et seulement sur les dates et fonctions. La deuxième est refusée. La troisième est acceptée : le lien avec un poste d'acheteur est direct. La quatrième est refusée sous cette forme ; on la remplace par une question générale de la déclaration d'intérêts : « avez-vous connaissance d'une situation, y compris familiale, susceptible d'influencer vos décisions d'achat ? ». La personne décide de ce qu'elle doit déclarer. La cinquième est refusée en l'absence de texte particulier. La sixième est acceptée. La septième est refusée : il faut avoir informé le candidat, et il est préférable qu'il propose lui-même ses références.

[^t1-m2-cnil]: CNIL, [*Guide du recrutement*](https://www.cnil.fr/sites/cnil/files/atoms/files/guide_-_recrutement.pdf), janvier 2023, notamment les fiches n° 4, 5, 8, 14 et 16.
