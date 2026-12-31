---
title: Annexe C — Calendrier type et checklists
source: Cyber/07 Vulnérabilités & MCS/Maintenir dans la durée/Guide des mises à jour Windows et WSUS.md
note: Guide des mises à jour Windows et WSUS
up:
- - Guide des mises à jour Windows et WSUS
  - ../index.md
- - Annexes
  - index.md
---

**C.1 Calendrier mensuel (J = Patch Tuesday)**

| Jour | Action | Fait |
|---|---|---|
| J soir | synchronisation WSUS ; lecture gravités et *Exploited* (MSRC) ; alertes et avis CERT-FR éventuels | ☐ |
| J+1 | fiche de veille ; qualification ; applicatifs → pilote ; voie d'urgence si P0 | ☐ |
| J+1 à J+8 | suivi des retours (support, communauté, *known issues*) | ☐ |
| J+8 | applicatifs → production ; système → pilote | ☐ |
| J+15 | système → production postes ; serveurs par vagues | ☐ |
| J+22 | sauvegarde de SUSDB, nettoyage WSUS, réindexation ; rapport de conformité ; préversion sur pilote IT | ☐ |
| En continu | Edge (2 passes/semaine) ; Defender (automatique) ; OOB | ☐ |
| Janvier | publier le calendrier annuel en tenant compte des jours fériés et congés | ☐ |
| Chaque trimestre | droits WSUS, certificat, fins de support | ☐ |

**C.2 Fiche de veille mensuelle**

```
Mois : ____________   Patch Tuesday : ___/___/______   Rédigé par : __________

CVE exploitées (Exploited = Yes) ou divulguées :
  CVE              Produit / composant   Présent chez nous ?   Exposé ?   Priorité (P0-P3)
  ______________   ___________________   _________________     ________   ________________

KB du mois par produit :
  Windows 11 24H2/25H2/26H2 : KB________   Windows 10 ESU : KB________
  Server 2016 (SSU + LCU) : KB________ / KB________   Server 2019 : KB________
  Server 2022 : KB________   Server 2025 : KB________   .NET : KB________

Known issues lues (KB + release health) : ☐ oui   Points d'attention : ______________
Décision CAB / RSSI : ___________________________   Date : ___/___/______
```


**C.3 Checklist avant déploiement**

- ☐ Dernière version du mois retenue (OOB ?)
- ☐ Page KB lue, *Known issues* et prérequis (SSU, checkpoint) vérifiés
- ☐ Windows release health consulté pour chaque version du parc
- ☐ Retours du pilote collectés (référents métier) ; aucun ticket corrélé ouvert
- ☐ Approbation sur le **bon groupe** (jamais *Tous les ordinateurs* par défaut)
- ☐ Échéance et comportement de redémarrage conformes à la politique
- ☐ Fenêtres de maintenance serveurs confirmées ; sauvegardes/instantanés vérifiés
- ☐ Communication aux utilisateurs si redémarrage forcé

**C.4 Checklist après déploiement**

- ☐ Taux d'installation par groupe (WSUS) à J+1, J+3, J+7
- ☐ Échecs analysés (code, journal) et regroupés par cause
- ☐ Redémarrages en attente > 3 jours relancés
- ☐ UBR vérifié sur un échantillon et par l'inventaire
- ☐ Machines silencieuses (> 14 jours) listées
- ☐ Dérogations mises à jour

**C.5 Modèle de dérogation**

```
Référence : DER-AAAA-NNN          Demandeur : ______________   Date : ___/___/______
Machines concernées : ________________________________________________
Correctif(s) non installé(s) : KB________ (CVE principales : ______________)
Raison : _____________________________________________________________
Mesures compensatoires : ☐ isolement réseau  ☐ service désactivé  ☐ surveillance SOC renforcée
                         ☐ autre : ____________________________________
Date de fin (obligatoire) : ___/___/______    Revue à chaque cycle : ☐
Validation RSSI : ______________   Date : ___/___/______
```


**C.6 Voie d'urgence (mémo)**

1. Qualification P0 écrite (CVE, exposition, actifs) — H+4 au plus.
2. Décision RSSI ; information du CAB.
3. Import si besoin (catalogue), approbation pilote IT, tests de fumée.
4. Production avec échéance courte et redémarrage forcé ; mesures temporaires en parallèle.
5. Vérification (UBR, WSUS, scanner) ; compte rendu.

**C.7 Fenêtre de maintenance d'un serveur**

- ☐ Rôle, propriétaire et dépendances connus ; métier prévenu
- ☐ Sauvegarde vérifiée ; accès console disponible (hyperviseur, carte de gestion)
- ☐ **Aucun redémarrage déjà en attente** avant de commencer
- ☐ Espace disque suffisant ; liste des services démarrés relevée
- ☐ Installation, redémarrage, second passage de recherche
- ☐ UBR relevé ; services comparés ; **test applicatif fait par le métier**
- ☐ Supervision réactivée ; heure de fin et écarts notés

**C.8 Mise à niveau de version**

- ☐ Compatibilité matérielle contrôlée ; applications critiques validées par un référent
- ☐ Incompatibilités connues lues dans Windows release health
- ☐ Espace libre, WinRE actif, clé BitLocker sauvegardée
- ☐ Vagues définies ; critère d'arrêt chiffré (exemple : plus de 5 % d'échecs)
- ☐ Date limite de retour arrière notée (10 jours par défaut)
- ☐ Produit de la **nouvelle** version coché dans WSUS **avant** la première vague

**C.9 Transfert vers un réseau isolé**

- ☐ Mêmes langues et mêmes options de fichiers sur les deux serveurs
- ☐ Contenu copié **avant** l'import des métadonnées
- ☐ Support dédié, analysé, empreintes calculées avant et vérifiées après
- ☐ Approbations refaites côté isolé ; date du dernier transfert affichée
- ☐ Transfert consigné : qui, quand, quoi

---
