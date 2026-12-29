---
title: Chapitre 23 — Stratégies de confinement et arbitrages
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - Partie V — Confinement, décision et préservation de preuve
  - index.md
---

## 23.1 Le dilemme fondamental

- Contenir **trop tôt** prévient l'attaquant : il accélère, efface, change de moyen d'accès.
- Contenir **trop tard** lui laisse le temps de chiffrer et de voler.

| Situation | Moment |
|---|---|
| Chiffrement en cours | Tout de suite, sans attendre la collecte |
| Vol de données en cours | Tout de suite |
| Compte utilisateur détourné | Tout de suite, c'est réversible |
| Espionnage ancien et discret | Coupure **préparée et simultanée**, après un temps d'observation borné |

L'observation n'est acceptable qu'avec trois garde-fous : une durée maximale, un seuil qui déclenche la coupure, et une validation écrite.

## 23.2 Confinement réseau

| Option | Ce qui s'arrête | Efficacité |
|---|---|---|
| **Isoler des machines** par l'EDR | Les services de ces machines | Bonne si le périmètre est connu |
| **Isoler un segment** | Les applications du segment | Bonne si le réseau est cloisonné |
| **Bloquer des destinations** | Presque rien | Faible seule : l'attaquant change d'adresse |
| **Couper Internet** | E-mail, VPN, services en ligne | Forte : prive l'attaquant de ses commandes |
| **Couper les liens entre sites** | Les échanges entre sites | Forte contre la propagation |

Pour un chiffrement en cours, le CERT-FR place quatre actions en **priorité absolue** : isoler d'Internet, préserver les sauvegardes, préserver les serveurs de fichiers non sauvegardés, isoler les machines infectées[^c23-rfx].

Après chaque coupure, **vérifier** : un test depuis l'intérieur, un test depuis l'extérieur, un coup d'œil aux flux. Une règle oubliée suffit à garder la porte ouverte.

## 23.3 Confinement des comptes

- désactiver les comptes dont l'usage malveillant est établi ;
- révoquer sessions et jetons : cloud, VPN, SSO ;
- changer les secrets de service et clés d'API exposés ;
- couper les accès des prestataires, puis les rouvrir un par un ;
- créer d'abord un compte de secours sain.

Deux pièges :

- **un changement de mot de passe massif trop tôt** : tant que l'attaquant contrôle l'annuaire, il récupère les nouveaux ;
- **le blocage général** : prévoir l'assistance, les télétravailleurs et les comptes de service avant de lancer.

## 23.4 Fil rouge — BLACKTIDE : la décision de confinement

> **🔍 BLACKTIDE — Épisode 23**
>
> Samedi 14 mars, 01h30. Le ransomware est en cours de déploiement. Nadia présente 3 options à la cellule de crise technique (Marc/RSSI valide).
>
> | Option | Action | Impact business | Risque sécurité |
> |--------|--------|----------------|----------------|
> | A — Chirurgical | Isoler les 3 DC + 40 machines identifiées via EDR | Production maintenue sauf serveurs de fichiers | Élevé — des machines compromises non identifiées restent actives |
> | B — Sites touchés | Coupure Internet + isolation inter-sites pour Fos, Lyon, Cologne | Production arrêtée sur 3 sites (40 % de la capacité) | Modéré — le confinement couvre le périmètre connu |
> | C — Total | Coupure réseau complète d'Arvantis | Production arrêtée partout (800 K€/jour) | Faible — tout est coupé |
>
> **Décision : Option B.** Les 3 sites touchés sont isolés (coupure Internet, isolation WAN inter-sites). Les 12 autres sites maintiennent leur activité avec surveillance renforcée et blocage des flux venant des 3 sites isolés. Le site OIV de Fos est isolé en priorité. La production est arrêtée sur les 3 sites impactés.

**Ce que l'équipe aurait pu gagner.** Les premiers fichiers chiffrés sont apparus vers 23 h 15, la coupure date de 1 h 30. Avec une délégation écrite, la personne d'astreinte pouvait isoler les serveurs de fichiers et mettre les sauvegardes à l'abri plus de deux heures plus tôt.

[^c23-rfx]: CERT-FR, [Chiffrement ou effacement en cours — Endiguement](https://cert.cyber.gouv.fr/fiche/CERTFR-2024-RFX-002/), version 2, 11 août 2025.

---
