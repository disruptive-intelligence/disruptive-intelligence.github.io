---
title: Annexe B — Checklists opérationnelles
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - Annexes
  - index.md
---

## Checklist des 30 premières minutes

- [ ] Confirmer que l'alerte est réelle (maintenance et erreur exclues)
- [ ] Noter l'heure, en précisant le fuseau
- [ ] Lister les machines et comptes visiblement touchés
- [ ] Chiffrement ou vol en cours ? **Si oui, couper d'abord** (chapitre 47 ou 51)
- [ ] Donner une gravité provisoire (P1 à P4)
- [ ] Exporter les journaux avant leur écrasement
- [ ] Ne pas redémarrer, ne pas nettoyer, ne pas se connecter avec un compte d'administrateur du domaine
- [ ] Vérifier que les sauvegardes sont hors d'atteinte
- [ ] Appeler l'IR lead
- [ ] Ouvrir le canal de secours et la main courante, hors du système touché

## Checklist de confinement

- [ ] Décision validée, notée avec sa raison
- [ ] Collecte faite avant l'isolation, sauf chiffrement en cours
- [ ] Sauvegardes déconnectées
- [ ] Accès Internet coupé ou filtré, entrant **et** sortant
- [ ] Machines isolées, isolement **vérifié**
- [ ] Comptes désactivés, sessions et jetons révoqués
- [ ] Accès des prestataires coupés
- [ ] Exclusions et politiques de l'EDR vérifiées
- [ ] Surveillance renforcée sur les indicateurs connus
- [ ] Point de situation envoyé

## Checklist de collecte forensic

- [ ] Heure de la machine comparée à l'heure réelle
- [ ] Machine virtuelle : instantané avec la mémoire
- [ ] Sinon : mémoire (WinPmem, DumpIt), écrite sur un support externe
- [ ] Triage (KAPE, Velociraptor, DFIR-ORC, UAC)
- [ ] Image disque si nécessaire
- [ ] SHA-256 calculé tout de suite
- [ ] Fiche de preuve remplie (Annexe C)
- [ ] Deux copies : une scellée, une de travail
- [ ] Fichier malveillant isolé dans une archive avec mot de passe

## Checklist de validation post-éradication

- [ ] EDR actif sur 100 % du parc, exceptions listées
- [ ] Indicateurs recherchés partout
- [ ] Tâches, services et clés de démarrage relus
- [ ] Groupes privilégiés justifiés un par un
- [ ] Stratégies de groupe et droits de l'annuaire relus
- [ ] Mot de passe krbtgt changé deux fois, si l'annuaire était touché
- [ ] Règles de messagerie et applications cloud revues
- [ ] Aucun flux vers les destinations de l'attaquant
- [ ] Équipements de bordure à jour, secrets changés
- [ ] Audit d'annuaire refait et comparé
- [ ] Recherche ciblée lancée pour quatre semaines

## Checklist de clôture

- [ ] Surveillance terminée sans alerte
- [ ] Services validés par les métiers
- [ ] Mesures provisoires supprimées
- [ ] Notifications complètes : ANSSI, CNIL, assureur
- [ ] Plainte déposée, récépissé archivé
- [ ] Rapport final remis
- [ ] Accès du prestataire fermés
- [ ] Preuves archivées, durée de conservation fixée
- [ ] Actions restantes : un nom, une date
- [ ] RETEX planifié, deux à quatre semaines après

---
