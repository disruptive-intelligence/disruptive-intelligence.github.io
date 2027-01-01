---
title: 'Chapitre 44 — Cas complet : un prestataire informatique face à DORA'
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Gouvernance, risques et conformité (GRC).md
note: Gouvernance, risques et conformité (GRC)
up:
- - Gouvernance, risques et conformité (GRC)
  - ../index.md
- - Partie VIII — Les chantiers de la deuxième année
  - index.md
---

*Cas fictif. Numérys, 140 salariés, infogérance et sauvegarde externalisée. Son premier client est une mutuelle d'assurance, qui représente 30 % de son chiffre d'affaires.*

## 44.1 Le courrier

En février, Numérys reçoit de la mutuelle un avenant de quarante pages et un tableau de trois cents questions, à retourner sous trente jours. Le dirigeant pense d'abord à une erreur : son entreprise n'est pas une banque.

Il a raison sur ce point. DORA s'applique aux entités financières. Il ne soumet directement à une surveillance européenne que les prestataires désignés comme **critiques** pour tout le secteur : dix-neuf l'ont été par la décision publiée le 16 décembre 2026, parmi lesquels Amazon Web Services, Google Cloud et Microsoft[^c44-ctpp]. Numérys n'en est pas. En revanche, la mutuelle doit inscrire certaines clauses dans tous ses contrats informatiques, et répond de ce que font ses prestataires. L'obligation arrive donc par le contrat.

![Tour Europlaza à La Défense](../../../../assets/gouvernance-risques-et-conformite-grc-44-tour-europlaza.webp)

*La tour Europlaza, à La Défense, siège de l'Autorité bancaire européenne, qui participe à la surveillance des prestataires critiques. Crédit : Arthur Weidmann, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Tour_Europlaza.jpg), CC BY-SA 2.0, recadrée.*

## 44.2 Trier les demandes

Numérys aurait pu répondre « oui » partout ou refuser en bloc. La responsable qualité classe les demandes en quatre familles.

| Famille | Exemples | Réponse |
|---|---|---|
| **Exigé par DORA pour tout contrat** (article 30, paragraphe 2) | Description du service, lieux de traitement, protection et restitution des données, niveaux de service, aide en cas d'incident, coopération avec les autorités, droits de résiliation | Accepter, après vérification des délais |
| **Exigé si la fonction est critique ou importante** (article 30, paragraphe 3) | Droits d'accès, d'inspection et d'audit, plan de continuité testé, participation aux tests d'intrusion, plan de sortie | Demander si le service est classé ainsi, puis négocier les modalités |
| **Exigence propre au client** | Certification ISO 27001 sous six mois | Discuter du calendrier et du prix |
| **Sans rapport avec le service** | Questions sur des cartes bancaires que Numérys ne traite pas | Répondre « sans objet » et expliquer |

La première question à poser au client est donc : *notre service soutient-il une fonction critique ou importante ?* La réponse figure dans le **registre d'informations** que DORA oblige la mutuelle à tenir sur tous ses contrats informatiques. Ici, la sauvegarde du système de gestion des contrats est classée critique. L'infogérance des postes du siège ne l'est pas. Deux annexes différentes remplacent l'avenant unique.

## 44.3 Les quatre points durs

**L'audit.** La clause accorde à la mutuelle et à son autorité un droit d'accès sans restriction. Numérys, dont les serveurs hébergent trente clients, ne peut pas laisser chacun se promener partout. Le texte admet des solutions de remplacement lorsque les droits d'autres clients sont touchés. Le contrat prévoit un audit mutualisé chaque année, réalisé par un tiers et partagé avec tous les clients financiers, et maintient une visite possible en cas d'incident ou de demande de l'autorité.

**La notification.** La mutuelle doit déclarer un incident majeur dans les quatre heures qui suivent son classement, et au plus tard 24 heures après l'avoir détecté (Ch.12). Elle demande donc à être prévenue sous deux heures. Numérys accepte pour une première alerte de cinq lignes, par téléphone et par écrit, et s'engage sur un point détaillé sous douze heures. Il faut pour cela une astreinte que l'entreprise n'avait pas. Son coût est chiffré et discuté.

**La sous-traitance.** Numérys loue une partie de son stockage à un centre de données. Le règlement délégué (UE) 2025/532 précise ce qui est attendu quand la chaîne soutient une fonction critique[^c44-sub] : le prestataire identifie ses sous-traitants, reste responsable de leur travail, leur impose les mêmes droits d'audit et de continuité, et prévient le client avant un changement significatif. Numérys découvre que son contrat avec le centre de données ne lui donne aucun droit d'audit. C'est la négociation la plus longue du dossier.

**La sortie.** La mutuelle veut pouvoir partir sans interrompre son activité. Numérys rédige un plan de sortie de six pages : formats, volumes, durée du transfert, assistance, preuve de destruction. Un essai sur une petite partie des données révèle qu'il faudrait neuf semaines là où le contrat en annonçait quatre. Le contrat est corrigé, et non le compte rendu d'essai.

## 44.4 Le calendrier tenu

| Mois | Réalisation |
|---|---|
| M1 | Classement des services avec le client, réponses avec preuves, écarts reconnus par écrit |
| M2 à M3 | Astreinte, procédure d'alerte, premier exercice commun avec la mutuelle |
| M4 | Avenant avec le centre de données |
| M5 | Test de restauration complet et essai de sortie |
| M6 | Signature des deux annexes, dossier de preuves commun à tous les clients financiers |
| M12 | Premier audit mutualisé |

## 44.5 Ce que l'entreprise en retire

Le travail a représenté environ cent vingt jours, une dépense réelle pour une structure de cette taille. Deux choix l'ont rendue supportable. Le premier a été de construire un **dossier réutilisable** : descriptif des mesures, attestations, comptes rendus de tests, liste des sous-traitants. Les deux clients financiers suivants ont reçu une réponse en une semaine. Le second a été de refuser les engagements impossibles à tenir. Un prestataire qui signe « deux heures » sans astreinte se met en faute dès le premier incident de nuit.

Numérys fournit aussi des services informatiques gérés à d'autres entreprises, et compte entre 50 et 250 salariés. Elle est donc une entité importante au sens de NIS 2, avec le règlement d'exécution (UE) 2024/2690 (Ch.11). L'astreinte, le test de restauration et l'évaluation du centre de données lui serviront une seconde fois.

[^c44-ctpp]: Autorité bancaire européenne, [19 prestataires tiers critiques désignés au titre de DORA](https://www.eba.europa.eu/publications-and-media/press-releases/eba-eiopa-and-esma-designate-19-ict-third-party-providers-critical-based-their-2026-dora-designation), 16 décembre 2026.
[^c44-sub]: [Règlement délégué (UE) 2025/532](https://eur-lex.europa.eu/legal-content/FR/TXT/HTML/?uri=OJ:L_202500532) du 24 mars 2025, articles 3 à 5.

---
