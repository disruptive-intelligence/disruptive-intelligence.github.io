---
title: Chapitre 22 — Gestion des incidents de sécurité vue GRC
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Gouvernance, risques et conformité (GRC).md
note: Gouvernance, risques et conformité (GRC)
up:
- - Gouvernance, risques et conformité (GRC)
  - ../index.md
- - Partie V — Résilience et continuité
  - index.md
---

*Ce chapitre couvre le processus, les obligations et la coordination de la gestion d'incident. La bascule vers la gestion de crise, quand l'incident dépasse la capacité de gestion normale, est traitée au Ch.24. La distinction est structurante.*

## 22.1 Événement vs incident

Un **événement de sécurité** est un fait observable qui peut ou non indiquer une menace : une alerte du SIEM, un courriel suspect signalé par un utilisateur. Un **incident de sécurité** est un événement confirmé qui porte atteinte à la confidentialité, à l'intégrité ou à la disponibilité des actifs, ou qui menace de le faire.

On classe les incidents par gravité, afin que le niveau de mobilisation ne dépende pas de l'humeur de la personne d'astreinte :

| Niveau | Description | Exemples | Mobilisation |
|---|---|---|---|
| **P1 — Critique** | Impact majeur sur l'activité | Rançongiciel actif, fuite massive, annuaire compromis | Cellule de crise, notifications probables |
| **P2 — Élevé** | Impact significatif | Serveur compromis, phishing réussi avec accès aux données | Investigation approfondie, confinement immédiat |
| **P3 — Modéré** | Impact limité | Logiciel malveillant isolé sur un poste | Traitement standard |
| **P4 — Informatif** | Aucun impact constaté | Scan détecté, tentative bloquée | Documentation |

Chaque niveau se définit avec des critères propres à l'organisation : nombre de personnes concernées, type de données, durée d'arrêt, service touché. Une règle utile consiste à classer au niveau supérieur en cas d'hésitation. Il est facile de redescendre, alors que des heures perdues ne se rattrapent pas.

## 22.2 Le processus

Le déroulé classique va de la détection au retour d'expérience. La **détection** vient du SOC, des utilisateurs ou d'un tiers. La **qualification** confirme l'incident, sa gravité et son périmètre ; le RSSI tranche pour P1 et P2, le SOC pour P3 et P4. Le **confinement** isole les machines et bloque les comptes. L'**éradication** supprime les accès de l'attaquant, corrige la vulnérabilité et renouvelle les secrets. La **récupération** remet les services en marche après vérification. Le **retour d'expérience**, sans recherche de coupable, reconstruit la chronologie, relève ce qui a fonctionné ou échoué, et met à jour le registre des risques.

La référence du NIST a changé de forme. La révision 3 du SP 800-61, parue en avril 2025, ne décrit plus un cycle isolé en quatre phases : elle intègre la réponse aux incidents dans les six fonctions du CSF 2.0, de la gouvernance au rétablissement[^c22-nist]. Le message est important pour la GRC. Une réponse efficace se prépare des mois à l'avance, avec un inventaire, des contrats, des journaux et des décisions déjà prises. Le détail technique est dans le cours Réponse à incident de la bibliothèque.

## 22.3 Obligations de notification

Un même incident peut obliger à prévenir plusieurs autorités, avec des délais et des destinataires différents.

| Fondement | Délai | Destinataire | Contenu |
|---|---|---|---|
| RGPD | 72 heures après en avoir pris connaissance, si un risque existe pour les personnes | CNIL, et personnes concernées si le risque est élevé | Nature, données, conséquences, mesures |
| RGPD, en tant que sous-traitant | Dans les meilleurs délais, ou délai du contrat | Le client, responsable de traitement | Faits connus, données touchées |
| Loi Résilience (NIS 2) | 24 heures, 72 heures, puis un mois | ANSSI, et destinataires du service si nécessaire | Notification initiale, intermédiaire, rapport final |
| DORA | 4 heures après le classement comme majeur, et 24 heures au plus après la détection ; puis 72 heures ; puis un mois | Autorité financière compétente | Notification initiale, rapport intermédiaire, rapport final |
| Opérateurs d'importance vitale | Sans délai | ANSSI | Incident touchant un système d'importance vitale |
| PCI DSS | Immédiat, selon le contrat | Banque et réseaux de cartes | Compromission de données de carte |
| Assurance | Plainte dans les 72 heures après connaissance de l'atteinte | Police ou gendarmerie, puis assureur | Dépôt de plainte, déclaration de sinistre |
| Contrats | Celui du contrat | Clients, partenaires | Selon la clause |

Le point de départ de chaque délai se note dans la main courante, avec l'heure et la personne. « Prendre connaissance » ne signifie pas « avoir tout compris » : pour la CNIL, c'est le moment où l'on a un degré de certitude raisonnable qu'une violation s'est produite. On notifie avec ce que l'on sait, puis on complète. Attendre d'avoir un dossier parfait est l'erreur la plus courante.

Une administration de l'État ajoute la remontée par sa chaîne de sécurité, du RSSI au fonctionnaire de sécurité des systèmes d'information puis à l'ANSSI. Toute victime peut aussi obtenir une première assistance auprès du service 17Cyber[^c22-17].

![Frise des délais de notification par autorité](../../../../assets/gouvernance-risques-et-conformite-grc-22-horloge-notifications.svg)

*Un même incident déclenche plusieurs horloges. La colonne « contrats » s'y ajoute, avec ses propres délais.*

## 22.4 La coordination GRC-SOC-IR

Le RSSI coordonne : il garde la vision globale, arbitre et informe la direction. Le SOC détecte et investigue. L'équipe de réponse confine et remédie. Le DPO évalue la violation de données et prépare la notification à la CNIL. Le service juridique qualifie les obligations et protège les intérêts de l'organisation. La communication s'adresse à l'interne et à l'externe. Le RSSI ne fait pas tout, il orchestre.

Deux tensions reviennent dans presque tous les incidents. La première oppose la reprise rapide à la préservation des preuves : le métier veut réinstaller, l'enquête veut copier. Elle se règle à l'avance, par une consigne simple, comme celle de copier un échantillon de machines avant toute réinstallation. La seconde oppose la discrétion à la transparence : prévenir trop tôt peut alerter l'attaquant, prévenir trop tard fait perdre la confiance. La décision appartient à la direction, sur proposition du RSSI et du juriste, et elle est écrite.

## 22.5 Faire parler les incidents

Un incident coûte cher, autant qu'il serve. Le retour d'expérience se tient dans les deux semaines, avec tous ceux qui ont agi, et répond à cinq questions. Que s'est-il passé, heure par heure ? Comment l'a-t-on su, et aurait-on pu le savoir plus tôt ? Qu'est-ce qui a aidé, qu'est-ce qui a gêné ? Pourquoi était-ce possible ? Que change-t-on, qui s'en charge et pour quand ?

La dernière question fait la différence. Trois actions tenues valent mieux que vingt recommandations. Le comité de sécurité les suit comme n'importe quel plan d'action, et le registre des risques est mis à jour : le scénario s'est réalisé, sa vraisemblance n'est plus une hypothèse.

[^c22-nist]: NIST, [SP 800-61 Rev. 3, Incident Response Recommendations and Considerations for Cybersecurity Risk Management](https://csrc.nist.gov/pubs/sp/800/61/r3/final), avril 2025.
[^c22-17]: [17Cyber](https://17cyber.gouv.fr/), service public d'assistance aux victimes.

---
