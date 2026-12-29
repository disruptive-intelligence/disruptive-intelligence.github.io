---
title: Chapitre 26 — Décider sous incertitude
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - Partie V — Confinement, décision et préservation de preuve
  - index.md
---

## 26.1 La réalité de la prise de décision en IR

Personne n'a jamais toutes les informations. La méthode en quatre lignes :

1. ce qu'on **sait** ;
2. ce qu'on **suppose**, avec un niveau de confiance ;
3. ce qu'on **ignore**, et quand on le saura ;
4. ce qui se passe **si l'on attend**.

Si attendre coûte plus cher que se tromper, décider maintenant.

## 26.2 Arbitrage sécurité vs production

Les deux camps ont raison. La direction tranche, à partir d'options comparables. Pour chacune :

- le risque de sécurité accepté ;
- le coût pour l'activité ;
- ce qui se passe si elle échoue ;
- la possibilité de revenir en arrière.

## 26.3 Erreurs réversibles vs irréversibles

| Réversible | Difficile ou impossible à défaire |
|---|---|
| Isoler une machine par l'EDR | Éteindre sans collecte |
| Désactiver un compte | Supprimer un compte (l'identifiant est perdu) |
| Couper Internet | Restaurer par-dessus un système compromis |
| Suspendre une tâche planifiée | Publier un communiqué |
| Dire « nous vérifions » | Payer une rançon |

À sécurité comparable, choisir **le geste réversible**.

## 26.4 Documentation des décisions

Une décision tient en cinq lignes dans la main courante :

```text
DÉCISION n° 04      14/03 00:30 UTC
Quoi        : couper Internet et les liens des sites de Fos, Lyon et Cologne
Qui         : RSSI, sur proposition de l'IR lead
Pourquoi    : chiffrement en cours sur 3 serveurs de fichiers
Écarté      : isolement des seules machines connues (périmètre incertain)
Révision    : à 06:00 UTC, ou si une machine d'un autre site est touchée
```


Elle protège les personnes, nourrit le RETEX et prouve la bonne foi.

## 26.5 Comment formuler des options à la direction

Une page, trois options, une recommandation :

| Option | Arrêt | Risque restant | Retour à la normale |
|---|---|---|---|
| **A — Reprise immédiate** depuis les sauvegardes | 2 jours | Très élevé : l'attaquant est encore dans l'annuaire | Incertain, rechute probable |
| **B — Reprise contrôlée**, après éviction | 5 à 12 jours | Modéré, surveillance renforcée | Progressif, par priorité |
| **C — Reconstruction complète** | 4 à 8 semaines | Faible | Long |

Ce sont les trois options présentées à la direction d'Arvantis. Elles rejoignent les trois scénarios de l'ANSSI[^c26-strat] :

1. **restaurer au plus vite des services vitaux** : peu coûteux au départ, risque de rechute élevé ;
2. **reprendre le contrôle du système d'information** : retour rapide à l'état antérieur, sécurisation étalée ensuite ;
3. **saisir l'opportunité pour préparer une maîtrise durable** : plus cher au départ, plus solide.

![Trois courbes de coût dans le temps : pics répétés et croissants, pics décroissants, un seul pic puis un niveau stable](../../../../assets/reponse-a-incident-couts-trois-scenarios.webp)

*Allure du coût dans le temps, à titre illustratif. Redémarrer au plus vite coûte peu, puis revient plusieurs fois. Courbes : [ANSSI, Les clés de décision](https://messervices.cyber.gouv.fr/documents-guides/20231218_Volet_strat%C3%A9gique_cyberattaquesetrem%C3%A9diation_v1g.pdf), [Licence ouverte 1.0](https://www.etalab.gouv.fr/licence-ouverte-open-licence/), réunies en une image.*

Toujours dire son **niveau de confiance**, et ce qui ferait changer d'avis.

## 26.6 Fil rouge — BLACKTIDE : les arbitrages du COMEX

> **🔍 BLACKTIDE — Épisode 26**
>
> Samedi 10h00. Réunion de la cellule de crise exécutive. Le CEO, Pierre Gautier, pose la question directe : « On redémarre quand ? »
>
> Marc (RSSI) présente les trois options du § 26.5. Le CEO choisit l'option B (reprise contrôlée, J+5 à J+12). La décision est documentée dans le PV de la réunion de crise, avec les réserves du RSSI (« le risque résiduel de l'option B n'est pas nul — nous recommandons un threat hunting post-reprise de 4 semaines ») et la signature du CEO.
>
> Deuxième arbitrage : la demande de rançon de 4,2 M€ arrivée à 09h00 via le portail de négociation PhantomCrypt. Le RSSI recommande de ne pas payer (les sauvegardes offline sont intactes, la production peut reprendre sans les données chiffrées). Le directeur juridique confirme qu'il n'y a pas d'obligation de payer, et que le paiement pourrait exposer Arvantis à des risques si l'opérateur est sanctionné par l'OFAC. Le CEO valide : pas de paiement. Décision documentée.

[^c26-strat]: ANSSI, [Cyberattaques et remédiation : les clés de décision](https://messervices.cyber.gouv.fr/documents-guides/20231218_Volet_strat%C3%A9gique_cyberattaquesetrem%C3%A9diation_v1g.pdf), décembre 2023.

---
