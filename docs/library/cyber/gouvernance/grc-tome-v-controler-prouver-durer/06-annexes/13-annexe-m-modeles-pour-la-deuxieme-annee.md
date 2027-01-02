---
title: Annexe M — Modèles pour la deuxième année
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/GRC — Tome V, Contrôler, prouver, durer.md
note: GRC — Tome V, Contrôler, prouver, durer
up:
- - GRC — Tome V, Contrôler, prouver, durer
  - ../index.md
- - Annexes
  - index.md
---

## Fiche de tri d'un projet

```text
Projet :                              Responsable métier :
Date d'ouverture prévue :             Prestataire :
 1. Données personnelles ?            non / oui, lesquelles :
 2. Données de santé, financières
    ou confidentielles ?              non / oui
 3. Accessible depuis Internet ?      non / oui
 4. Utilisateurs extérieurs ?         non / oui
 5. Prestataire impliqué ?            non / oui
 6. Lien avec un système critique ?   non / oui, lequel :
 7. Arrêt d'une journée supportable ? oui / non
 8. Composant d'IA ?                  non / oui
 9. Remplace un service ?             non / oui, arrêt prévu le :
10. Obligation particulière ?         non / oui, laquelle :
Parcours retenu :                     léger / normal / renforcé
Décision, nom et date :
```


## Plan de contrôle : quinze premières lignes

| Mesure | Vérification | Rythme |
|---|---|---|
| EDR | Écart entre l'inventaire et les machines vues par la console | Hebdomadaire, automatique |
| MFA | Comptes sans second facteur, exceptions comprises | Hebdomadaire, automatique |
| Comptes d'administration | Liste comparée à la liste approuvée | Mensuel |
| Départs | Départs RH comparés aux comptes actifs | Hebdomadaire, automatique |
| Correctifs exposés | Services visibles d'Internet avec une vulnérabilité exploitée connue | Quotidien, automatique |
| Sauvegardes | Restauration complète d'un serveur tiré au sort | Trimestriel |
| Copie isolée | Tentative de suppression avec un compte d'administration ordinaire | Semestriel |
| Journaux | Sources muettes depuis 24 heures | Quotidien, automatique |
| Détection | Attaque simulée connue, mesure du délai de réaction | Trimestriel |
| Filtrage | Essai de connexion entre deux zones qui doivent rester séparées | Trimestriel |
| Certificats | Échéances à moins de 30 jours, équipements de sécurité compris | Hebdomadaire, automatique |
| Accès des prestataires | Comptes actifs comparés aux contrats en cours | Mensuel |
| Exceptions | Dérogations dont la date est dépassée | Mensuel |
| Locaux | Badges actifs comparés aux effectifs | Trimestriel |
| Contacts de crise | Appel réel de trois numéros de la liste | Trimestriel |

## Journal d'un contrôle par une autorité

```text
Autorité :                 Références :           Début :
Agents (nom, qualité) :
Objet annoncé :
Personne qui accompagne :  Personne qui note :

Heure | Demande | Répondu par | Document ou système montré | Copie remise
------|---------|-------------|----------------------------|-------------

Réponses promises (quoi, qui, pour quand) :
Observations portées au procès-verbal :
```


---
