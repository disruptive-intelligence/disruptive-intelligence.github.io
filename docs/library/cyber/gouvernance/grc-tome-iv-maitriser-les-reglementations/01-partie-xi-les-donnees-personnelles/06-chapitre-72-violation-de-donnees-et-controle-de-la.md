---
title: Chapitre 72 — Violation de données et contrôle de la CNIL
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome IV, Maîtriser les réglementations.md
note: GRC — Tome IV, Maîtriser les réglementations
up:
- - GRC — Tome IV, Maîtriser les réglementations
  - ../index.md
- - Partie XI — Les données personnelles
  - index.md
---

Vendredi, 18 h 20. Une assistante a envoyé un tableau à 340 destinataires en copie visible. Il contient les noms et les motifs d'absence de toute une classe. « Ce n'est pas un piratage », dit-elle. Non. C'est une violation de données, et l'horloge tourne.

## 72.1 L'heure zéro

Le délai de 72 heures court à partir du moment où l'organisme a une **certitude raisonnable** qu'une violation a eu lieu. Une alerte ambiguë n'y suffit pas, mais on ne peut pas repousser l'enquête pour gagner du temps. Le week-end compte.

On écrit donc trois heures différentes dès le départ : quand l'événement a eu lieu, quand quelqu'un l'a vu, quand on a su que des données personnelles étaient touchées. Ce sont les premières questions que l'on posera.

## 72.2 Évaluer le risque en cinq questions

Quelles données ? Combien de personnes, et lesquelles ? Peut-on les identifier facilement ? Que peut-il leur arriver ? Qui détient les données maintenant ?

Le dernier point change beaucoup de choses. Un courriel envoyé par erreur à un confrère qui confirme l'avoir effacé ne pèse pas comme le même fichier sur un forum criminel. À l'inverse, un fichier de 40 personnes suffit à créer un risque élevé s'il révèle un suivi psychiatrique.

| Situation | Registre interne | CNIL | Personnes |
|---|:---:|:---:|:---:|
| Portable volé, disque chiffré, clé non compromise | Oui | En général non | Non |
| Facture envoyée à un autre client, effacement confirmé | Oui | Selon le contenu | En général non |
| Mots de passe et courriels volés | Oui | Oui | Oui, si réutilisation probable |
| Motifs médicaux diffusés à des tiers | Oui | Oui | Oui |
| Base de santé chiffrée par un rançongiciel, restaurée en 2 heures | Oui | À évaluer, la fuite n'étant pas exclue | À évaluer |

Ces réponses sont des tendances. Chaque cas se motive par écrit. Le registre interne, lui, se remplit **toujours**. C'est le premier document que l'on demande.

## 72.3 Notifier, puis compléter

On ne dispose jamais de tout en trois jours. La notification initiale dit ce que l'on sait, ce que l'on ignore et ce que l'on cherche. On la complète ensuite. Une notification tardive s'accompagne des motifs du retard.

Attention aux mots. « Aucune donnée n'a été compromise » se transforme souvent, dix jours plus tard, en démenti douloureux. « Nous n'avons à ce stade pas constaté d'extraction. L'analyse continue » reste vrai.

Pour les personnes, on écrit court : ce qui s'est passé, quelles données, ce qui peut arriver, ce qu'elles peuvent faire, ce que nous faisons, qui appeler. On évite la formule « nous prenons votre sécurité très au sérieux ». Elle n'aide personne.

## 72.4 Le même incident, plusieurs guichets

Une attaque peut déclencher en même temps la CNIL, l'ANSSI au titre de NIS 2, un régulateur financier, des clients, un assureur et une plainte. Les délais et les critères diffèrent. On prépare une seule **fiche de faits**, tenue à jour, d'où partent toutes les déclarations. Deux versions contradictoires, envoyées à deux autorités, se retrouvent un jour sur le même bureau.

| Destinataire | Délai | Déclencheur |
|---|---|---|
| CNIL | 72 heures | Risque pour les personnes |
| Responsable de traitement, si l'on est sous-traitant | Meilleurs délais, ou heures fixées au contrat | Toute violation |
| ANSSI (NIS 2) | 24 heures, puis 72 heures, puis un mois | Incident important |
| Autorité financière (DORA) | 4 heures après classement, 24 heures au plus après détection | Incident majeur |
| Police ou gendarmerie | 72 heures | Condition d'indemnisation par une assurance cyber |
| Assureur | Selon le contrat | Sinistre ou menace de sinistre |

## 72.5 Le jour où la CNIL se présente

Un contrôle peut avoir lieu sur place, en ligne, sur audition ou sur pièces. Il suit une plainte, une violation, l'actualité ou un programme annuel. Pour 2026, la CNIL avait annoncé consacrer une grande part de ses contrôles à la sécurité des données.

Les agents se présentent et montrent leur ordre de mission. On prévient le DPO, le juriste et la direction. On désigne une personne qui les accompagne et note tout : questions, documents remis, copies, essais. On répond à la question posée, avec exactitude. « Je ne sais pas, je vérifie et vous réponds demain » est une bonne phrase. On n'efface rien, on n'arrange rien. Entraver un contrôle est un délit.

Un procès-verbal clôt la visite. On le relit ligne à ligne avant de le signer, et l'on fait inscrire ses observations. Suivent parfois des demandes complémentaires, puis une clôture, un rappel, une mise en demeure ou une procédure de sanction. Entre la visite et la décision, tout ce que l'on corrige compte.

## 72.6 Ce qui se prépare avant

Une page suffit : qui accueille, qui appeler, dans quelle salle, où trouver le registre, l'analyse d'impact, les contrats, le journal des violations. Marine fait l'essai un mardi matin, avec une collègue dans le rôle de l'inspectrice. Il faut deux heures et quarante minutes pour retrouver les contrats des prestataires. Le mois suivant, onze minutes.
