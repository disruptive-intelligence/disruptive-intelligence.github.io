---
title: Chapitre 18 — Exposition, fiabilité et appréciation d'ensemble
source: Cyber/02 OSINT/Méthode & enquête/Manuel d'enquête de sécurité.md
note: Manuel d'enquête de sécurité
up:
- - Manuel d'enquête de sécurité
  - ../index.md
- - Partie IV — Analyse des vulnérabilités
  - index.md
---

## 18.1 L'exposition informationnelle

La quatrième question du mandat protège autant le candidat que l'entreprise. On se demande ce qu'un inconnu apprendrait en lisant ses publications professionnelles.

Salomé relit le profil et les actes de colloque avec une grille courte.

| Élément visible | Utilité légitime | Utilité pour un tiers malveillant | Suite |
|---|---|---|---|
| Nom de l'employeur et fonction | Forte | Faible | Conserver |
| « Trois programmes de surveillance » | Faible | Moyenne | Généraliser |
| Nom interne d'un banc d'essai | Aucune | Forte, il rend un faux message crédible | Retirer |
| Photographie devant un équipement | Faible | Moyenne | À vérifier avec l'employeur actuel |
| Mention « habilitation en cours » | Aucune | Forte, elle désigne une cible | Retirer |

Le dernier point est clair dans les textes : on ne se prévaut pas publiquement de son habilitation. Beaucoup de candidats l'inscrivent pourtant de bonne foi, parce qu'une offre d'emploi le demandait.

On ne modifie rien soi-même. On ne demande pas non plus un « nettoyage » complet, qui serait suspect et inutile. On indique trois lignes à changer et pourquoi. L'exposition se réduit en vingt minutes. Le cours [OPSEC & privacy](../../../cti/opsec-privacy/index.md) approfondit cette démarche, qui vaut pour chacun.

L'exposition vient souvent **de l'employeur** : organigramme détaillé, offre d'emploi qui énumère les logiciels, photographie de badge lors d'un événement. Il serait injuste de reprocher au salarié ce que le service de communication a publié. Le constat va alors dans une recommandation générale.

## 18.2 La fiabilité documentaire

On n'évalue pas ici la sincérité d'une âme. On répond à une question limitée : **les déclarations dont dépend la sécurité du poste sont-elles exactes et complètes ?**

Quatre critères y suffisent. L'écart porte-t-il sur un point **important** pour le poste ? Est-il **expliqué** par une pièce ou par une raison plausible ? Se **répète**-t-il toujours dans le même sens, par exemple en faveur de la personne ? A-t-il été **corrigé** dès qu'on l'a signalé ?

| Écart | Important ? | Expliqué ? | Même sens ? | Corrigé ? |
|---|---|---|---|---|
| Deux mois chez Dorsale | Non | Oui, recherche d'emploi | Favorable | Oui |
| Direction des essais | Un peu | Oui, intérim puis nomination | Favorable | Oui |
| Mandat de Cobaltine | Oui | Oui, retard de dépôt | Neutre | Sans objet |
| Complément de prix omis | Oui | Oui, clause oubliée, formulaire sans question | Favorable | Oui, acte remis le lendemain |

Trois écarts sur quatre vont dans un sens favorable au candidat. Il faut le voir et l'écrire. Il faut aussi remarquer que chacun a été corrigé immédiatement, pièce à l'appui, et que le plus important tient en partie à un formulaire incomplet. Une tendance à embellir un curriculum vitæ est très répandue. Elle ne démontre pas une volonté de tromper sur la sécurité.

Qu'est-ce qui aurait conduit à une autre appréciation ? Une réponse fausse **après** la question précise. Une pièce modifiée. Un refus répété d'expliquer un intérêt actuel. L'analyste écrit ces conditions **avant** l'entretien, pour ne pas ajuster ses critères à la sympathie que lui inspire la personne.

## 18.3 L'appréciation d'ensemble

On réunit les vulnérabilités dans un seul tableau. Chacune y est décrite avec ses protections et le risque qui demeure **après** les mesures.

| Vulnérabilité | Fait établi | Scénario | Protections existantes | Mesure | Risque restant |
|---|---|---|---|---|---|
| Intérêt dans Cobaltine | DOC-011, DOC-012 | Avis technique orienté | Double validation | Déport jusqu'au 30 juin 2028 | Faible |
| Conjoint chez Fennel | Déclaration, achats | Décision d'avril influencée | Déclaration spontanée | Déport permanent, revu chaque année | Faible |
| Participation dans Estuaire | Déclaration | Besoin rédigé en sa faveur | Aucune relation actuelle | Déclaration, déport si consultation | Faible |
| Exposition publique | Profil relu | Message piégé crédible | Aucune | Trois lignes modifiées, sensibilisation | Faible à moyen |
| Sollicitation rapportée | Message conservé | Nouvelle approche après la prise de poste | Signalement spontané | Contact désigné, sensibilisation | Moyen, extérieur à la personne |

La dernière ligne reste à « moyen », et c'est honnête. Un responsable d'ingénierie dans ce secteur **sera** sollicité. Aucune mesure ne l'empêchera. L'écrire évite de laisser croire que le dossier est « sans risque ».

## 18.4 Pourquoi l'on ne donne pas de note

Un score unique, « risque : 37 sur 100 », séduit les décideurs. Il cumule des choses qui ne s'additionnent pas. Il dissimule les raisons. Il colle à une personne comme une étiquette, alors que quatre des cinq lignes disparaissent avec un simple courriel de déport.

La réglementation sur les données personnelles encadre en outre les décisions fondées sur un profilage automatisé. Une appréciation rédigée, relue par un humain et discutée avec la personne, reste la forme la plus solide.

On utilise plutôt trois formulations de conclusion, qui rappellent les avis officiels sans prétendre les remplacer : **aucun élément défavorable identifié**, **favorable sous réserve de mesures**, **éléments incompatibles en l'état**. Chacune s'accompagne de ses raisons.

## 18.5 S'exercer sur soi

Avant de relire l'exposition de quelqu'un, on relit la sienne. Consacrez une demi-heure à vos propres publications professionnelles. Notez ce qu'un inconnu apprend de votre employeur, de vos outils, de vos projets et de vos déplacements. Rédigez ensuite le courriel piégé le plus crédible que l'on pourrait vous adresser avec ces éléments. Ne l'envoyez à personne.

L'exercice a deux effets. Il montre que l'exposition naît de détails anodins, rarement d'une faute. Et il rend plus humble : la plupart des analystes trouvent chez eux au moins une chose qu'ils auraient relevée chez un autre.

## 18.6 Exercice

**Mission.** Vous évaluez Milo Santerre, futur administrateur des sauvegardes d'une clinique fictive. Établi : son profil public nomme le logiciel de sauvegarde et la version utilisés par la clinique, où il travaille déjà comme prestataire. Établi : son curriculum vitæ mentionne une certification « obtenue en 2023 » ; l'organisme indique qu'elle a **expiré** en 2025. Déclaré : il administre bénévolement le site d'une association. Rapporté par un collègue : « il s'est vanté d'avoir accès à tout ». Une autre pièce, l'annonce d'emploi publiée par la clinique, cite le même logiciel et la même version. Remplissez le tableau d'appréciation et concluez.

**Corrigé.** L'exposition est réelle, et la clinique en est elle-même à l'origine par son annonce : la mesure vise les deux. La certification a bien été obtenue ; le curriculum vitæ est exact mais incomplet. On vérifie si une certification **valide** est requise par le poste. L'activité bénévole est sans rapport. Le propos rapporté ne prouve rien, mais il soulève une bonne question sur les **droits** : un prestataire a-t-il réellement accès à tout ?

**Appréciation.** Favorable sous réserve de mesures : version retirée du profil et de l'annonce, certification renouvelée si elle est nécessaire, accès réduits au strict besoin et suppression des sauvegardes soumise à deux personnes. Cette dernière mesure protège la clinique contre tout le monde, y compris un pirate qui volerait le compte de Milo.
