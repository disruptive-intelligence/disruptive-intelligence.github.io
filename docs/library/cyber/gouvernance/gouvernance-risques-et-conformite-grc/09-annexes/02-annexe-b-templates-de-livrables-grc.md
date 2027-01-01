---
title: Annexe B — Templates de livrables GRC
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Gouvernance, risques et conformité (GRC).md
note: Gouvernance, risques et conformité (GRC)
up:
- - Gouvernance, risques et conformité (GRC)
  - ../index.md
- - Annexes
  - index.md
---

## Structure type PSSI (sommaire)

```
1. Contexte et périmètre
2. Engagement de la direction (signature DG)
3. Objectifs de sécurité
4. Principes directeurs
5. Organisation et responsabilités (RACI)
6. Classification des données
7. Règles par domaine
   7.1 Gestion des accès
   7.2 Sécurité réseau
   7.3 Sécurité des postes et des serveurs
   7.4 Sécurité cloud
   7.5 Protection des données
   7.6 Gestion des tiers
   7.7 Gestion des incidents
   7.8 Continuité d'activité
8. Gestion des exceptions
9. Sanctions
10. Revue et mise à jour
Annexe : glossaire, contacts, références
```


## Registre des risques (colonnes)

```
ID | Description | Actif | Menace | Vulnérabilité | Vraisemblance (1-4) |
Impact (1-4) | Niveau | Traitement (réduire/transférer/éviter/accepter) |
Mesure(s) | Propriétaire | Statut | Risque résiduel | Date de revue
```


Une ligne remplie montre le niveau de détail attendu :

```
R-03 | Un attaquant accède aux dossiers patients par une faille du portail
       et les publie
Actif : base patients            Menace : vol de données
Vulnérabilité : pas de test d'intrusion depuis 2 ans, pas de limitation
Vraisemblance : 3    Impact : 4    Niveau : critique
Traitement : réduire
Mesures : test d'intrusion annuel, WAF, limitation des extractions, alerte
Propriétaire : directeur produit
Statut : en traitement, échéance M6
Risque résiduel attendu : 1 x 4, élevé, à accepter par le DG
Prochaine revue : M9
```


## Fiche incident (structure)

```
FICHE INCIDENT #[numéro]
Gravité : [P1/P2/P3/P4]    Date de détection : [date UTC]
Détecté par : [SOC/utilisateur/tiers]
Prise de connaissance (départ des délais) : [date et heure, par qui]

RÉSUMÉ : [2 lignes — quoi, qui, impact]
CHRONOLOGIE : [horodatée — chaque événement clé]
ACTIONS PRISES : [confinement, éradication, communication]
NOTIFICATION : [CNIL ? ANSSI ? Clients ? Assureur ? Plainte ?]
IMPACT : [données, services, financier, réglementaire]
CAUSE RACINE : [identifiée / en cours]
ACTIONS CORRECTIVES : [registre des risques mis à jour ?]
RETOUR D'EXPÉRIENCE : [ce qui a fonctionné / échoué / à améliorer]
```


## Demande d'exception

```
EXCEPTION #[numéro]
Mesure concernée : [référence dans la PSSI ou la DdA]
Système et périmètre : [...]
Pourquoi la mesure n'est pas applicable aujourd'hui : [...]
Risque qui en résulte : [une phrase, avec la conséquence métier]
Mesures compensatoires : [et contre quel scénario elles agissent]
Début : [date]        Fin : [date, obligatoire]
Plan de sortie : [action, responsable, budget]
Avis du RSSI : [favorable / réservé / défavorable, et pourquoi]
Propriétaire du risque : [nom, fonction, signature, date]
Renouvellements : [nombre et dates]
```


## Questionnaire fournisseur, version courte

```
 1. Quelles données et quels accès nous concernant détenez-vous ?
 2. Qui est responsable de la sécurité ? Nom et contact d'urgence.
 3. Quelles certifications, sur quel périmètre, jusqu'à quelle date ?
 4. La MFA protège-t-elle tous vos accès d'administration ? (preuve)
 5. Quelle est la date de votre dernier test d'intrusion ? (synthèse)
 6. Sous quel délai corrigez-vous une vulnérabilité critique ?
 7. Date et résultat du dernier test de restauration ? (procès-verbal)
 8. Sous quel délai et par quel canal nous prévenez-vous d'un incident ?
 9. Liste de vos sous-traitants ayant accès à nos données, et pays.
10. Comment récupérons-nous nos données, et comment prouvez-vous
    leur destruction ?
```


---
