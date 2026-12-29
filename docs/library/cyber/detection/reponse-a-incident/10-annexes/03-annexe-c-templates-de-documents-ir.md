---
title: Annexe C — Templates de documents IR
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - Annexes
  - index.md
---

## Template SitRep

```text
SITREP n° [N] - [NOM DE CODE] - [DATE HEURE, FUSEAU]
Diffusion : [TLP / destinataires]        Gravité : [P1-P4]

1. CE QU'ON SAIT (faits vérifiés)
   - ...
2. CE QU'ON NE SAIT PAS
   - ...
3. CE QU'ON FAIT (action, responsable, échéance)
   - ...
4. CE QU'ON ENVISAGE (options)
   - ...
5. CE DONT ON A BESOIN (décisions, moyens)
   - ...
6. ÉCHÉANCES LÉGALES : ANSSI [ ]  CNIL [ ]  assureur [ ]  plainte [ ]
7. PROCHAIN POINT : [date heure]

Rédigé par : [nom]        Validé par : [nom]
```


## Template journal d'incident

Une ligne par fait, action ou décision. On n'efface jamais : une erreur se corrige par une nouvelle ligne.

| Heure (UTC) | Auteur | Type | Machine ou compte | Description | Source ou preuve |
|---|---|---|---|---|---|
| 13/03 21:17 | K. B. | Fait | DC01 | Alerte EDR : PsExec depuis un dossier temporaire | EDR |
| 13/03 21:45 | K. B. | Action | | Appel de l'IR lead | |
| 14/03 00:30 | M. D. | Décision | Sites de Fos, Lyon, Cologne | Coupure Internet et inter-sites | Décision n° 04 |

## Template fiche de preuve

```text
FICHE DE PREUVE n° [BT-007]
Machine         : [nom, rôle, système]
Élément         : [mémoire / triage / image / export de journaux]
Collecte        : [date, heure UTC]   Écart d'horloge : [+/- s]
Réalisée par    : [nom]               Témoin : [nom]
Outil, version  : [...]
Commande        : [...]
Fichier, taille : [...]
SHA-256         : [...]
Stockage        : [support, numéro, lieu]

TRANSFERTS
Date / heure     Remis par        Reçu par         Motif        Empreinte vérifiée
.............    .............    .............    .........    [ ]
```


## Template notification CNIL (72h)

```text
NOTIFICATION DE VIOLATION DE DONNÉES PERSONNELLES (article 33 du RGPD)
[ ] initiale    [ ] complémentaire

1. VIOLATION
   Type : [ ] confidentialité  [ ] intégrité  [ ] disponibilité
   Faits : ...
   Début estimé : ...      Prise de connaissance : [date heure]
2. DONNÉES CONCERNÉES
   [identité, coordonnées, bancaires, santé, numéro de sécurité sociale...]
3. PERSONNES CONCERNÉES
   Nombre approximatif : ...    Catégories : [salariés, clients...]
4. CONSÉQUENCES PROBABLES
   ...
5. MESURES PRISES ET PRÉVUES
   ...
6. INFORMATION DES PERSONNES
   [ ] faite le ...  [ ] prévue le ...  [ ] non, parce que ...
7. CONTACT DU DPO
   ...
Motif du retard, si plus de 72 h : ...
```


---
