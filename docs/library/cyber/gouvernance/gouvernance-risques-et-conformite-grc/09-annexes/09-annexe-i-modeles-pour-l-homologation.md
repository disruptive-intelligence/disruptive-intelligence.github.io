---
title: Annexe I — Modèles pour l'homologation
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Gouvernance, risques et conformité (GRC).md
note: Gouvernance, risques et conformité (GRC)
up:
- - Gouvernance, risques et conformité (GRC)
  - ../index.md
- - Annexes
  - index.md
---

## Document d'accompagnement (deux pages au plus)

```
SYSTÈME : [nom]                      VERSION DU DOSSIER : [n°, date]
AUTORITÉ D'HOMOLOGATION : [fonction]
NIVEAU DE DÉMARCHE : [simplifié / intermédiaire / renforcé]
   Criticité : [mineure à maximale]   Exposition : [nulle à totale]

1. À QUOI SERT LE SYSTÈME
   [Trois phrases, sans jargon. Combien d'utilisateurs, lesquels ?]

2. PÉRIMÈTRE
   Inclus : [...]
   Exclu mais nécessaire : [authentification, hébergement, réseau...]

3. DONNÉES TRAITÉES
   [Nature, sensibilité, volume, données personnelles, AIPD]

4. TEXTES APPLICABLES
   [NIS 2, PSSIE, II 901, HDS, article 31 de la loi SREN...]

5. ARCHITECTURE EN UN SCHÉMA
   [Composants, flux, hébergeur, administrateurs]

6. COMMENT LA SÉCURITÉ A ÉTÉ VÉRIFIÉE
   [Analyse de risques, audit, dates, principaux constats]

7. RISQUES RESTANTS
   | Risque | Conséquence | Niveau | Mesure prévue | Échéance |

8. RÉSERVES ET CONDITIONS D'EMPLOI PROPOSÉES
   [...]

9. AVIS DU COMITÉ
   [Prêt / prêt sous réserve / pas prêt, avec les motifs]
```


## Décision d'homologation

```
DÉCISION D'HOMOLOGATION DE SÉCURITÉ

L'autorité d'homologation, [fonction], désignée par [acte],
Vu [textes applicables],
Vu le dossier d'homologation version [n°] du [date],
Vu l'avis du comité d'homologation du [date],

DÉCIDE

Article 1. Le système d'information [nom], dans le périmètre décrit au
dossier, est homologué pour une durée de [durée, trois ans au plus]
à compter du [date].

Article 2. Les risques résiduels décrits dans le dossier sont acceptés.

Article 3. Cette décision est prise sous les réserves suivantes, à lever
avant le [date, douze mois au plus] : [liste, avec un responsable].

Article 4. Conditions d'emploi : [utilisateurs, interconnexions,
restrictions].

Article 5. Toute évolution notable du système ou de son environnement
est portée à la connaissance de l'autorité avant sa mise en œuvre.

Fait à [lieu], le [date]                     [Nom, fonction, signature]
```


## Questions que l'autorité peut poser

- Que se passe-t-il pour les usagers ou les clients si ce système s'arrête une semaine ?
- Quelle est la pire chose qu'un attaquant pourrait faire avec ces données ?
- Quel est le risque que vous aimeriez me voir remarquer ?
- Qui surveille, la nuit et le week-end ?
- Quand avez-vous restauré une sauvegarde pour la dernière fois ?
- Qu'est-ce qui, dans le plan d'action, n'est pas encore financé ?
- Que se passe-t-il si je refuse, ou si je reporte d'un mois ?

## Tableau de suivi

| Système | Niveau | Autorité | Décision | Fin de validité | Réserves ouvertes | Prochaine revue |
|---|---|---|---|---|:---:|---|
| Téléservice habitat | Renforcé | DGS | 03/2026 | 09/2027 | 0 | 03/2027 |
| Gestion du temps | Intermédiaire | DRH | 11/2025 | 11/2028 | 1 | 11/2026, en retard |
| Site institutionnel | Simplifié | Dircom | À faire | — | — | Comité de janvier |

La dernière ligne est la plus utile du tableau. Un système en service sans décision y reste visible jusqu'à ce que quelqu'un s'en occupe.

---
