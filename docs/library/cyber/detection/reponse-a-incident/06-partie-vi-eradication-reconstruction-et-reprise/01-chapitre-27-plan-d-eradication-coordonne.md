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

Nettoyer machine par machine ne marche pas : l'attaquant revient depuis celles qui restent. On agit **en une fois**, dans une fenêtre courte et préparée.

Le plan tient dans un tableau, relu à voix haute avant de commencer :

| N° | Heure | Action | Responsable | Vérification | Retour arrière |
|---|---|---|---|---|---|
| 1 | 22:00 | Isoler le contrôleur pivot | Admin AD | Plus aucun flux vers l'ancien réseau | Rebrancher |
| 2 | 22:15 | Désactiver les comptes de l'attaquant | Admin AD | Export des groupes privilégiés | Réactiver |
| 3 | 22:30 | Retirer la stratégie malveillante | Admin AD | Absente de l'annuaire **et** de SYSVOL | Copie conservée |

Conditions pour lancer :

- [ ] porte d'entrée connue et fermée ;
- [ ] liste des persistances stable depuis 24 à 48 heures ;
- [ ] preuves collectées ;
- [ ] sauvegardes à l'abri et testées ;
- [ ] comptes de secours prêts ;
- [ ] assistance et métiers prévenus.

> **Piège fréquent :** l'éviction partielle. L'ANSSI la déconseille : chaque tentative ratée apprend à l'attaquant ce que vous savez, et use les équipes[^c27-evi].

## 27.2 Suppression des mécanismes de persistance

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

Le mot de passe du compte **krbtgt** protège tous les tickets Kerberos du domaine. Qui le possède fabrique les tickets qu'il veut.

**Pourquoi deux changements ?** Active Directory accepte le mot de passe actuel **et le précédent** :

| Moment | Actuel | Précédent | Ticket forgé avec le secret volé |
|---|---|---|---|
| Avant | volé | ancien | Accepté |
| Après le 1er changement | nouveau 1 | **volé** | **Toujours accepté** |
| Après le 2e changement | nouveau 2 | nouveau 1 | Refusé |

**Combien de temps entre les deux ?** Au moins la durée de vie maximale d'un ticket, soit **10 heures** par défaut, et seulement après que la réplication a atteint tous les contrôleurs[^c27-krb]. Trop tôt, on casse les sessions légitimes.

**Quand le faire ?**

- Après avoir retiré les accès de l'attaquant à l'annuaire. Sinon il relit le nouveau secret.
- Sur un contrôleur sain. L'ANSSI recommande de **réinstaller tous les contrôleurs de domaine** quand le cœur de l'annuaire est compromis[^c27-t0]. Changer krbtgt ne remplace pas cette étape.

La procédure complète est au chapitre 49.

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
