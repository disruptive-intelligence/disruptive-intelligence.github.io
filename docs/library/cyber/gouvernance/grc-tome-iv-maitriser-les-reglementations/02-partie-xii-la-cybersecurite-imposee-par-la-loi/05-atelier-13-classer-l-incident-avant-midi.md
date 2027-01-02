---
title: Atelier 13 — Classer l'incident avant midi
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome IV, Maîtriser les réglementations.md
note: GRC — Tome IV, Maîtriser les réglementations
up:
- - GRC — Tome IV, Maîtriser les réglementations
  - ../index.md
- - Partie XII — La cybersécurité imposée par la loi
  - index.md
---

*Temps conseillé : 1 heure. Livrable : un classement motivé et un calendrier de déclaration.*

**La situation.** Crédence (fictive) est un établissement de paiement présent en France et en Belgique. 620 000 clients, 90 000 opérations par jour. Un mardi :

- 7 h 40 : la supervision signale que l'application mobile ne répond plus.
- 8 h 15 : l'astreinte confirme. Les paiements par carte fonctionnent. Les virements depuis l'application sont impossibles.
- 9 h 30 : le prestataire d'hébergement reconnaît une erreur de configuration. Aucun signe de malveillance.
- 11 h 20 : retour à la normale. Environ 145 000 clients ont essayé de se connecter sans succès, dans les deux pays. 11 000 virements ont été reportés. Trois articles de presse.

La direction a classé « virements par application » comme fonction importante. Elle dit : « C'est réparé, donc il n'y a rien à déclarer. »

Pour l'exercice, retenez ces seuils, simplifiés d'après le règlement délégué : clients touchés, plus de 10 % des utilisateurs du service ou plus de 100 000 ; indisponibilité de plus de 2 heures pour un service soutenant une fonction importante ; au moins deux États membres touchés ; écho dans les médias ; effet économique supérieur à 100 000 euros.

**Votre travail.** L'incident est-il majeur ? Si vous le classez à 11 h 45, quelles sont les échéances ? Que répondez-vous à la direction ? Que demandez-vous au prestataire ?

??? success "Corrigé commenté"
    **Le classement.** Le service soutient une fonction importante : la condition d'entrée est remplie. Clients : 145 000, seuil dépassé. Durée : de 7 h 40 à 11 h 20, soit 3 h 40, seuil dépassé. Géographie : deux États, seuil atteint. Médias : atteint. Il suffisait de deux critères. L'incident est **majeur**, sans malveillance et même s'il est terminé.

    **Les échéances.** Notification initiale au plus tard à 15 h 45, soit quatre heures après le classement. La limite de 24 heures après la détection (mercredi, 7 h 40) est plus lointaine : la première échéance l'emporte. Rapport intermédiaire dans les 72 heures qui suivent la notification initiale. Rapport final dans le mois qui suit le rapport intermédiaire.

    **À la direction.** « Le règlement ne demande pas si c'est réparé. Il demande combien de clients, combien de temps et où. Nous dépassons au moins quatre seuils. La déclaration part avant 15 h 45, et je vous la montre à 14 heures. »

    **Au prestataire.** La chronologie exacte, la cause, la liste des autres clients touchés si elle explique la durée, la mesure corrective et sa date, et la raison pour laquelle il a mis près de deux heures à reconnaître l'erreur.

    **Le piège.** Retarder volontairement le classement pour gagner du temps. On note l'heure à laquelle les informations étaient disponibles. Un superviseur comparera.

    **Critères d'évaluation** (sur 20) : la condition de fonction importante est vérifiée d'abord (4) ; les critères sont appliqués un par un (6) ; la première échéance est la bonne (4) ; la réponse à la direction est claire et calme (3) ; la demande au prestataire est précise (3).
