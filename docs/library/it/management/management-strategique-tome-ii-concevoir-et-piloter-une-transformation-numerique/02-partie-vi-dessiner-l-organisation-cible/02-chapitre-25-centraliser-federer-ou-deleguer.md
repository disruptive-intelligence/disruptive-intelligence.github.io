---
title: Chapitre 25 — Centraliser, fédérer ou déléguer
source: IT/10 Management & stratégie/Management stratégique — Tome II, Concevoir et piloter une transformation numérique.md
note: Management stratégique — Tome II, Concevoir et piloter une transformation numérique
up:
- - Management stratégique — Tome II, Concevoir et piloter une transformation numérique
  - ../index.md
- - Partie VI — Dessiner l'organisation cible
  - index.md
---

## 25.1 L'exception de Nantes

M5. La règle proposée est simple : tout accès distant passe par le service commun de Lyon. Yann Prigent, à Nantes, refuse. *« Mes développeurs se connectent cinquante fois par jour à des pompes de test. Si chaque connexion passe par Lyon, j'arrête de livrer. »*

Thomas Berger, à l'usine, demande la même exception. Puis l'équipe commerciale, pour ses démonstrations.

Accordez-vous l'exception à Nantes ? Et que répondez-vous aux deux suivants ?

## 25.2 Une question de décisions, plus que de lieux

« Faut-il centraliser ? » est mal posé. On centralise ou non **une décision**, et il y en a toujours plusieurs dans un même sujet. Pour les accès distants, en voici cinq : définir la règle, choisir l'outil, accorder un accès, contrôler, et accepter une exception. Rien n'oblige à les loger au même endroit.

Trois organisations se présentent.

**Centraliser**, c'est confier la décision à un point unique. On obtient la cohérence, des achats groupés, des experts réunis. On paie en délai et en éloignement du terrain.

**Déléguer**, c'est la confier à chaque site. On obtient la vitesse et l'adaptation. On paie en doublons et en divergences, et l'on découvre un jour quatre annuaires.

**Fédérer**, c'est partager : un cadre commun décidé ensemble, une application locale. On obtient un compromis souvent meilleur, à condition de payer le prix de la discussion permanente.

Peter Weill et Jeanne Ross, à partir d'études d'organisations dans de nombreux pays, ont montré que la gouvernance informatique se décrit bien en croisant *qui décide* et *de quoi*, et que les entreprises les plus performantes ne partagent pas un modèle unique : il dépend de ce qu'elles cherchent[^c25-weill].

## 25.3 Quatre critères

Pour chaque décision, posez quatre questions.

1. **Interdépendance.** Un mauvais choix local nuit-il aux autres ? Si oui, on centralise la règle. Un compte mal protégé à Nantes peut ouvrir la porte de l'usine.
2. **Information.** Qui sait ce qu'il faut savoir pour décider ? Lyon ignore si une pompe est en cours de test. Nantes le sait.
3. **Vitesse.** La décision supporte-t-elle une heure d'attente ?
4. **Rareté.** La compétence peut-elle exister partout ?

Les deux premiers s'opposent souvent, et c'est le cœur du sujet : celui qui subit les conséquences n'est pas celui qui détient l'information. La solution consiste alors à **séparer la décision** : la règle au centre, l'application sur place, et une trace commune qui permet de vérifier.

| Décision | Lyon (commun) | Sites | Prestataires |
|---|---|---|---|
| Règle minimale (identité, trace, durée) | **Décide**, après avis des sites | Consultés | Informés |
| Choix de l'outil | **Décide** | Consultés | — |
| Accès courant à une machine de production | Contrôle par échantillon | **Décide** | Demande |
| Accès courant à une machine de test | Contrôle par échantillon | **Décide**, règle allégée | — |
| Acte à risque sur une pompe chez un client | **Décide** (expert d'astreinte) | Informé | Demande |
| Exception à la règle | **Décide**, avec date de fin | Propose | — |

Nantes obtient donc ce dont elle a besoin sans exception. Ses pompes de test sont une *catégorie* prévue par la règle, avec une identité nominative et une trace, et sans visa. L'équipe commerciale, dont les démonstrations se font chez de vrais clients, ne l'obtient pas.

## 25.4 L'exception et sa mort programmée

Un cadre commun sans exception sera contourné. Un cadre commun avec trop d'exceptions n'existe plus. Quatre règles rendent le système tenable.

*Une exception a un propriétaire, un motif, une mesure de compensation et une date de fin.* Sans date, elle devient la règle.

*Une exception demandée deux fois est une information.* À la troisième, ce n'est plus une exception, et c'est la règle qu'il faut revoir.

*Le nombre d'exceptions actives est publié.* Il mesure la qualité de la règle autant que la discipline des sites.

*Celui qui accorde n'est pas celui qui demande.*

## 25.5 Les services partagés et leur prix

Centraliser un travail (et non plus seulement une décision) crée un **centre de services partagés** : une équipe qui sert plusieurs directions. Le gain attendu vient du volume et de la spécialisation. Trois déceptions sont classiques.

*Les sites gardent leur équipe.* Ils ont connu un service local réactif et conservent une personne « au cas où ». On paie deux fois.

*Le service commun optimise son propre coût.* Il ferme ses dossiers vite et renvoie le travail aux demandeurs.

*Personne ne peut refuser.* Le client interne est captif, il n'a pas choisi, et ses plaintes n'ont pas de conséquence.

Faut-il facturer les services internes aux directions qui les utilisent ? Ceux qui sont pour soulignent que la gratuité encourage le gaspillage. Ceux qui sont contre observent que la facturation crée des négociations sans fin et pousse à éviter les services utiles, comme un avis de sécurité demandé tôt. Une position intermédiaire tient bien : **montrer le coût sans le facturer**, et garder la facturation pour ce que le demandeur peut réellement moduler.

## 25.6 Centraliser, est-ce reprendre la main ?

Derrière l'argument technique, il y a toujours une lutte d'influence, et il serait naïf de l'ignorer. Un site qui perd une décision perd du statut. Un siège qui centralise sous prétexte de cohérence cherche parfois surtout à contrôler.

Une lecture bienveillante dit que les sites défendent leur confort. Une lecture critique dit que le siège défend son pouvoir. Le fait qui départage est la **réciprocité** : le siège accepte-t-il d'être mesuré sur le service qu'il rend, et de rendre la décision s'il échoue ? Si la centralisation prévoit un engagement de délai, une revue à six mois et une clause de retour, elle est crédible. Sinon, les sites ont de bonnes raisons de se méfier.

## 25.7 Une méthode : le registre des décisions

Listez les vingt décisions les plus fréquentes ou les plus lourdes du service. Pour chacune : *qui décide seul, qui doit être consulté avant, qui est informé après, en combien de temps, et qui peut annuler.* Ajoutez une colonne que l'on oublie toujours : **que se passe-t-il si la personne ne répond pas ?**

Testez ensuite le registre sur dix cas passés. Chez HELIOMED, l'essai a montré que trois décisions de nuit n'avaient pas de remplaçant.

```mermaid
flowchart TD
    D["Une décision à placer"] --> I{"Un mauvais choix local<br/>nuit-il aux autres ?"}
    I -- non --> L["Décider sur place"]
    I -- oui --> S{"Le centre a-t-il<br/>l'information à temps ?"}
    S -- oui --> C["Décider au centre"]
    S -- non --> P["Séparer"]
    P --> R["Règle au centre"]
    P --> A["Application sur place"]
    P --> T["Trace commune, vérifiée"]
```


*La branche du bas est la plus fréquente en sécurité. Elle évite le choix entre un centre qui ignore tout et des sites qui font ce qu'ils veulent.*

**Là où la méthode se retourne.** Dans une crise, le registre doit céder à une chaîne de commandement courte, prévue d'avance ; c'est un autre document. Dans une commune, des compétences sont attribuées par la loi ou par délégation formelle du maire : on ne les redistribue pas dans un atelier. Chez Atelier Martin, tout remonte au patron, et la question utile est inverse : *quelles trois décisions peut-il cesser de prendre pour partir en vacances ?*

## 25.8 Exercice : les sauvegardes

Un groupe de cinq filiales laisse chacune gérer ses sauvegardes. Deux le font très bien. Une n'a jamais testé de restauration. Une autre utilise un outil que plus personne ne sait administrer. La direction propose de tout centraliser. La meilleure filiale menace de contester : elle restaure un serveur en quarante minutes, et le siège met quatre heures.

**À produire :** la répartition de quatre décisions (règle, outil, exécution, test), et la réponse à la meilleure filiale.

??? success "Corrigé"

    *Règle* (fréquence, copie hors ligne, délai de restauration) : centrale, car la défaillance d'une filiale peut coûter au groupe. *Test de restauration* : exigé par le centre, réalisé par la filiale, **vérifié par une autre filiale**. *Outil* : commun par défaut. *Exécution* : centrale pour les deux filiales en difficulté, locale pour les deux bonnes si elles respectent la règle.

    Les quatre décisions ne sont pas au même endroit, et c'est normal.

    *Réponse à la meilleure filiale :* « Vous gardez votre exécution tant que vos tests trimestriels le justifient. En échange, vous publiez vos résultats et vous nous aidez à passer de quatre heures à une. » Elle y gagne une reconnaissance. Le groupe y gagne un professeur.

    Centraliser entièrement est défendable si les compétences de cette filiale reposent sur une seule personne proche du départ.

    **Erreur fréquente.** Imposer à tous le niveau moyen, au nom de l'équité.

## 25.9 À retenir

On centralise des décisions, pas des sujets. La règle va là où les conséquences se propagent, l'application là où se trouve l'information, et une trace commune relie les deux. Une exception a un propriétaire et une date de fin. Un siège qui centralise s'engage sur un service, ou s'expose à une méfiance justifiée.

**Question de transfert.** Combien d'exceptions à la politique de sécurité sont actives chez vous, et combien ont une date de fin ?

**Pour continuer.** Chapitre 32 pour la gouvernance, chapitre 64 pour la sécurité entre un groupe et ses filiales.

**Bibliographie commentée.** *Étude :* Weill et Ross, 2004, à partir d'entreprises surtout grandes ; l'échelle des PME n'y est pas traitée. *Voir aussi* le cours [Gouvernance, risques et conformité (GRC)](../../../../cyber/gouvernance/gouvernance-risques-et-conformite-grc/index.md) pour les dérogations.

[^c25-weill]: P. Weill et J. W. Ross, *IT Governance: How Top Performers Manage IT Decision Rights for Superior Results*, Harvard Business School Press, 2004.

---
