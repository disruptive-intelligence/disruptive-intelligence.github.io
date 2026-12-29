---
title: Chapitre 27 — Plan d'éradication coordonné
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - Partie VI — Éradication, reconstruction et reprise
  - index.md
---

## 27.1 Éradication simultanée, pas séquentielle

Si l'éradication est menée machine par machine, l'attaquant réinfecte les machines nettoyées depuis les machines non encore traitées. Le plan d'éradication doit être coordonné : un « jour J » est planifié (typiquement quelques jours après la fin de l'investigation, le temps de préparer toutes les actions), et toutes les mesures d'éradication sont exécutées simultanément dans une fenêtre courte (4 à 8 heures).

Le plan d'éradication liste exhaustivement toutes les actions à mener, l'ordre d'exécution (certaines actions dépendent d'autres : inutile de changer tous les mots de passe tant que l'attaquant garde la main sur l'annuaire), les responsables de chaque action, et les validations post-exécution (comment vérifie-t-on que chaque action a réussi ?).

Ce plan se relit à voix haute avant de commencer, avec toutes les personnes concernées dans la pièce. C'est à ce moment-là que quelqu'un remarque que l'action 4 suppose un accès que l'action 2 vient de supprimer. Une colonne « retour arrière » évite de découvrir à minuit qu'on ne sait pas revenir en arrière.

| N° | Heure | Action | Responsable | Vérification | Retour arrière |
|---|---|---|---|---|---|
| 1 | 22:00 | Isoler le contrôleur pivot | Admin AD | Plus aucun flux vers l'ancien réseau | Rebrancher |
| 2 | 22:15 | Désactiver les comptes de l'attaquant | Admin AD | Export des groupes privilégiés | Réactiver |
| 3 | 22:30 | Retirer la stratégie malveillante | Admin AD | Absente de l'annuaire **et** de SYSVOL | Copie conservée |

Avant de lancer, plusieurs conditions doivent être réunies. Si l'une manque, il vaut mieux décaler que tenter :

- [ ] porte d'entrée connue et fermée ;
- [ ] liste des persistances stable depuis 24 à 48 heures ;
- [ ] preuves collectées ;
- [ ] sauvegardes à l'abri et testées ;
- [ ] comptes de secours prêts ;
- [ ] assistance et métiers prévenus.

Le piège à éviter est l'**éviction partielle** : couper trois accès le mardi et garder les autres pour le vendredi. L'ANSSI la déconseille, car chaque tentative ratée apprend à l'attaquant ce que vous savez, lui laisse le temps de changer de méthode, et use les équipes[^c27-evi].

La même logique s'applique au choix du soir. On préfère une nuit où l'équipe est reposée et le prestataire présent à la première date disponible, même si la direction s'impatiente.

## 27.2 Suppression des mécanismes de persistance

Pour chaque mécanisme identifié au Ch.20 : suppression des tâches planifiées malveillantes (vérification sur tout le parc via Velociraptor ou GPO de nettoyage), désinstallation des services Windows parasites (identification par nom, chemin, et hash), nettoyage des clés de registre Run/RunOnce, désactivation puis suppression des comptes créés par l'attaquant (après documentation — les comptes sont une preuve), retrait de la GPO malveillante (suppression complète, pas simple désactivation), suppression des règles de forwarding email (vérification de toutes les boîtes mail du domaine, pas seulement celles identifiées), révocation de tous les tokens cloud (M365, Azure, AWS — forcer une réauthentification complète), retrait des clés SSH non autorisées (vérification de tous les serveurs Linux), et correction des ACL/DACL modifiées sur l'AD (retour aux permissions d'origine, documentées).

Le tableau suivant reprend chaque mécanisme avec le geste attendu, et surtout l'endroit que l'on oublie de vérifier. Une clé `Run` nettoyée dans un profil peut subsister dans dix autres ; une stratégie supprimée de l'annuaire peut laisser son script dans SYSVOL.

| Persistance | Geste | Vérifier aussi |
|---|---|---|
| Tâche planifiée | Exporter puis supprimer | Tout le parc, pas seulement les machines connues |
| Service | Arrêter, supprimer, garder le fichier | Nom, chemin et hash |
| Clés `Run`, abonnements WMI | Exporter puis supprimer | Tous les profils utilisateurs |
| Compte créé | **Désactiver d'abord**, supprimer après l'enquête | Groupes, délégations, clés SSH |
| Stratégie de groupe | Sauvegarder, délier, supprimer | Contenu de SYSVOL |
| Droits sur l'annuaire | Remettre les droits d'origine | `AdminSDHolder`, racine du domaine |
| Règle de messagerie | Supprimer | Toutes les boîtes, plus les règles de transport |
| Application cloud autorisée | Bloquer la connexion, retirer les droits | Secrets et certificats ajoutés |
| Outil d'accès distant | Désinstaller, bloquer | Tous les produits du même genre |
| Clé SSH, certificat, clé d'API | Révoquer | Tous les serveurs qui l'acceptent |

## 27.3 Le cas du krbtgt compromis

Quand le hash du krbtgt est compromis (DCSync confirmé), l'attaquant peut forger des Golden Tickets — des TGT qui ne seront pas invalidés par un simple reset des mots de passe utilisateurs. Le seul remède est le **double reset du krbtgt** : deux resets du mot de passe du compte krbtgt, espacés d'au moins la durée de vie maximale d'un ticket.

Pourquoi deux resets ? Active Directory conserve le mot de passe actuel du krbtgt **et le précédent**, pour permettre la transition sans interruption de service. Après le premier reset, le mot de passe volé devient le « précédent » : les tickets forgés avec lui sont donc toujours acceptés. Le second reset le chasse définitivement, et tous les Golden Tickets tombent avec lui.

| Moment | Actuel | Précédent | Ticket forgé avec le secret volé |
|---|---|---|---|
| Avant | volé | ancien | Accepté |
| Après le 1er changement | nouveau 1 | **volé** | **Toujours accepté** |
| Après le 2e changement | nouveau 2 | nouveau 1 | Refusé |

Combien de temps faut-il laisser entre les deux ? Au moins la durée de vie maximale d'un ticket, soit **10 heures** par défaut, et seulement après que la réplication a atteint tous les contrôleurs[^c27-krb]. Beaucoup d'équipes retiennent 12 ou 24 heures pour garder une marge. Trop tôt, on casse les sessions légitimes.

La procédure tient en quatre temps : premier reset du krbtgt, vérification du fonctionnement de l'authentification Kerberos (les perturbations sont normalement limitées mais possibles, il faut surveiller les tickets de service), second reset après le délai, puis nouvelle vérification.

Le double reset du krbtgt impacte le fonctionnement de Kerberos pendant la transition — après le second reset, les TGT émis avant l'opération deviennent invalides et doivent être renouvelés. L'impact est généralement transparent (les systèmes renouvellent automatiquement) mais peut causer des dysfonctionnements sur les systèmes legacy ou mal configurés. Le reset doit être planifié dans la fenêtre d'éradication avec une surveillance active des dysfonctionnements.

Reste à savoir **quand** le faire. Après avoir retiré les accès de l'attaquant à l'annuaire, sinon il relit le nouveau secret aussi facilement que l'ancien. Et sur un contrôleur sain : quand le cœur de l'annuaire est compromis, l'ANSSI recommande de **réinstaller tous les contrôleurs de domaine**[^c27-t0]. Changer le krbtgt ne remplace pas cette étape, il la complète. La procédure complète est au chapitre 49.

## 27.4 Fil rouge — BLACKTIDE : le jour J

> **🔍 BLACKTIDE — Épisode 27**
>
> **Mardi 17 mars, préparation.** Un serveur neuf, DC-PIVOT, est installé dans un réseau isolé. Les comptes de secours sont créés, les métiers prévenus.
>
> **Mercredi 18 mars, 20h00.** Équipe : 4 analystes internes, 2 consultants PRIS, 3 admins système.
>
> 1. 20h00 : arrêt des serveurs. Seul DC01 reste allumé, avec tous les rôles.
> 2. 20h45 : DC-PIVOT est promu et répliqué depuis DC01, puis **isolé**. DC01 est éteint et conservé pour l'enquête.
> 3. 21h30 : Léa contrôle DC-PIVOT : tâches, services, flux réseau. Rien d'anormal.
> 4. 22h00 : premier changement du mot de passe krbtgt, sur DC-PIVOT.
> 5. 22h15 : désactivation des 3 comptes cachés (`svc_monitor01`, `svc_backup_ext`, `svc_audit_temp`) et de `svc_deploy`.
> 6. 22h30 : suppression de la GPO « Windows Update Configuration », dans l'annuaire et dans SYSVOL.
> 7. 22h45 : correction des ACL sur l'OU des serveurs critiques.
> 8. 23h15 : révocation des sessions M365, suppression de la règle de transfert.
> 9. 00h00 : rotation des mots de passe des 25 comptes de service.
> 10. 01h30 : premier contrôleur neuf promu depuis DC-PIVOT, réplication vérifiée.
> 11. 02h00 : retrait des tâches malveillantes sur les 40+ machines connues, au fur et à mesure de leur retour.
>
> **Jeudi 19 mars, 10h00.** Réplication vérifiée : second changement krbtgt, 12 heures après le premier.
>
> **Jeudi 19 mars, 12h00.** Changement du mot de passe des 12 000 comptes utilisateurs, par vagues, avec une assistance renforcée. L'accès VPN de GestPaie, coupé dès le 14 mars, reste fermé.

[^c27-evi]: ANSSI, [Piloter la remédiation](https://messervices.cyber.gouv.fr/documents-guides/20231218_Volet_operationnel_cyberattaquesetremediation_a5_v1j.pdf), partie sur l'éviction.
[^c27-krb]: Microsoft, [Resetting the krbtgt password](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/forest-recovery-guide/ad-forest-recovery-reset-the-krbtgt-password)
[^c27-t0]: ANSSI, [La remédiation du tier 0 Active Directory](https://messervices.cyber.gouv.fr/documents-guides/20231218_Volet_technique_cyberattaquesetremediation_a5_v1h.pdf), volet technique, décembre 2023.

---
