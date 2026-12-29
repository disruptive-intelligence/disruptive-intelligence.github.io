---
title: Chapitre 24 — Confinement par type d'incident
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - Partie V — Confinement, décision et préservation de preuve
  - index.md
---

| Type | Premiers gestes | À ne pas faire |
|---|---|---|
| **Rançongiciel** | Couper Internet, mettre les sauvegardes hors d'atteinte, isoler, préserver un contrôleur de domaine | Restaurer trop tôt, éteindre sans réfléchir |
| **Compte ou messagerie** | Bloquer, révoquer les sessions, retirer règles et applications, prévenir les contacts | Se contenter d'un nouveau mot de passe |
| **Vol de données, espionnage** | Couper le canal connu, chercher les autres | Prévenir l'attaquant pour un gain minime |
| **Équipement de bordure** | Isoler, copier son état, changer les secrets qu'il contient | Appliquer le correctif et considérer l'affaire close |
| **Industriel (OT)** | Couper le lien avec l'informatique, passer en mode isolé, vérifier les automates | Redémarrer un automate sans la production |
| **Tiers compromis** | Couper son accès, révoquer clés et comptes | Rouvrir sur simple parole |

**Allumer, éteindre, mettre en veille ?**

| Machine | Geste préféré |
|---|---|
| Virtuelle | **Mettre en pause**, ou instantané avec la mémoire |
| Physique Windows | **Veille prolongée** : la mémoire est écrite sur le disque |
| Physique, veille impossible | Débrancher le réseau, laisser allumée |
| Chiffrement visible, rien d'autre possible | **Éteindre** : on perd la mémoire, on sauve des fichiers |

« Ne jamais éteindre » est donc une règle par défaut, pas une loi. Sauver les données d'un serveur peut valoir plus que sa mémoire. Ces choix suivent la fiche du CERT-FR[^c24-rfx].

Les gestes détaillés sont aux chapitres 46 à 52.

[^c24-rfx]: CERT-FR, [Chiffrement ou effacement en cours — Endiguement](https://cert.cyber.gouv.fr/fiche/CERTFR-2024-RFX-002/), mesure 2.

---
