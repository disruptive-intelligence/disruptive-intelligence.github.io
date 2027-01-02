---
title: Annexe E — Playbooks types détaillés
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - Annexes
  - index.md
---

Les playbooks complets sont structurés selon le format du Ch.7 : trigger, actions immédiates (0-15 min), actions d'investigation (15 min-4h), actions de confinement, critères d'escalade, communication, et clôture. Seuls les éléments clés de chaque playbook figurent ici, et chacun renvoie à la procédure détaillée de la partie IX. Les commandes exactes par outil (Splunk, CrowdStrike, Sentinel, Velociraptor) sont à adapter à l'environnement de chaque organisation.

## Playbook Ransomware — Éléments clés

**Trigger :** Détection EDR (chiffrement de fichiers, exécution de binaire suspect, suppression des copies de volume), ou découverte de fichiers chiffrés / note de rançon.

**Actions immédiates (0-15 min) :** Couper Internet. Mettre les sauvegardes hors d'atteinte (déconnexion physique immédiate du NAS réseau). Isoler les machines via l'EDR, la mise en pause ou la veille prolongée, et n'éteindre qu'en dernier recours, si le chiffrement continue. Alerter l'IR lead.

**Actions critiques (15 min à 4 h) :** Préserver un contrôleur de domaine. Trouver le moyen de déploiement (stratégie de groupe, télédéploiement, hyperviseur) et bloquer les comptes utilisés. Identifier le variant (note de rançon, extension des fichiers, hash du binaire). Évaluer l'étendue du chiffrement (combien de machines, quel pourcentage du parc). Vérifier l'intégrité des sauvegardes (sont-elles chiffrées ? antérieures à la compromission ?). Vérifier la compromission de l'AD (DCSync ? krbtgt ?). Estimer l'exfiltration (double extorsion ?). Garder la note de rançon et quelques fichiers chiffrés.

**Escalade :** P1 automatique si plus de 10 machines chiffrées OU si un contrôleur de domaine ou un hyperviseur est compromis OU si les sauvegardes sont touchées.

**Procédure détaillée :** chapitre 47.

## Playbook Compromission de compte — Éléments clés

**Trigger :** Alerte SIEM (connexions géographiquement impossibles, adresse IP suspecte, MFA non demandée, règle de transfert créée), ou signalement utilisateur.

**Actions immédiates :** Désactiver le compte. Changer le mot de passe. Révoquer toutes les sessions actives et les jetons d'actualisation.

**Investigation :** Revue de l'activité du compte sur les 30 derniers jours (Sign-in Logs, UAL). Recherche de règles de forwarding email. Recherche de consentements OAuth suspects, de délégations, de méthodes MFA et d'appareils ajoutés. Vérification : le phishing initial a-t-il touché d'autres utilisateurs ?

**Escalade :** compte à privilèges, membre de la direction ou des finances, ou plusieurs comptes touchés à la fois.

**Procédure détaillée :** chapitre 48.

## Playbook Exfiltration — Éléments clés

**Trigger :** Alerte DLP, volume anormal de trafic sortant, notification externe (données trouvées sur un forum).

**Actions immédiates :** Identifier le canal d'exfiltration (destination, protocole, outil). Bloquer le canal si identifié, après avoir conservé les journaux de flux.

**Investigation :** Identifier les données exfiltrées (quels partages accédés, quels fichiers, quel volume). Identifier la source (quelle machine, quel compte). Établir le volume minimal que l'on peut prouver. Remonter au point d'entrée.

**Notification :** CNIL sous 72h si la fuite de données personnelles présente un risque pour les personnes. Registre interne dans tous les cas.

**Escalade :** données personnelles, secrets d'affaires ou données de clients.

**Procédure détaillée :** chapitre 51.

## Playbook Annuaire compromis — Éléments clés

**Trigger :** DCSync détecté, copie de `ntds.dit`, compte d'administration inconnu, ou stratégie de groupe modifiée sans explication.

**Actions immédiates (0-15 min) :** Appeler l'IR lead. Ne pas se connecter aux contrôleurs avec un compte habituel, car l'attaquant le récupérerait. Exporter les journaux des contrôleurs, qui tournent vite.

**Actions critiques (15 min à 4 h) :** Préserver un contrôleur de domaine. Mesurer la profondeur de la compromission (groupes privilégiés, droits de réplication, `AdminSDHolder`, stratégies). Interdire Internet aux contrôleurs. Préparer l'éviction sans la commencer.

**Escalade :** P1 d'office, avec appel au prestataire.

**Procédure détaillée :** chapitre 49.

## Playbook Équipement de bordure — Éléments clés

**Trigger :** Faille exploitée annoncée par le CERT-FR ou l'éditeur, compte inconnu, fichier inattendu ou configuration modifiée sur l'équipement.

**Actions immédiates (0-15 min) :** Isoler l'équipement depuis un autre. Exporter son état, sa configuration et ses journaux avant tout redémarrage.

**Actions critiques (15 min à 4 h) :** Corriger ou réinstaller. Changer tous les secrets qu'il contenait. Chercher les connexions qu'il a ouvertes vers l'intérieur du réseau.

**Escalade :** compte de service de l'annuaire configuré sur l'équipement, ou trace d'un accès interne.

**Procédure détaillée :** chapitre 50.

---
