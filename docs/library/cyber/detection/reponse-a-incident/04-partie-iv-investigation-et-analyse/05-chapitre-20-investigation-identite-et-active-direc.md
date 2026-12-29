---
title: Chapitre 20 — Investigation identité et Active Directory
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - Partie IV — Investigation et analyse
  - index.md
---

## 20.1 Pourquoi l'AD est la cible ultime

L'Active Directory décide qui entre où, et pousse logiciels et réglages sur tout le parc. Qui le contrôle peut :

- se faire passer pour n'importe quel compte ;
- déployer un rançongiciel par stratégie de groupe ;
- désactiver les défenses partout ;
- laisser des accès discrets qui survivent aux changements de mots de passe.

## 20.2 Techniques d'attaque AD et leur détection

| Technique | Ce que fait l'attaquant | Trace | Ce qu'il faut en conclure |
|---|---|---|---|
| **Kerberoasting** | Demande des tickets de service, casse le mot de passe hors ligne | 4769 en nombre depuis un même compte, chiffrement `0x17` (RC4) | Changer le mot de passe des comptes demandés, surtout les privilégiés |
| **DCSync** | Imite un contrôleur de domaine pour obtenir les secrets | 4662 avec les droits de réplication, par un compte qui n'est pas un contrôleur | Tous les secrets du domaine sont perdus, krbtgt compris |
| **Golden Ticket** | Fabrique un ticket avec le secret de krbtgt | 4769 sans demande 4768 correspondante ; compte ou domaine incohérent ; alerte Defender for Identity | Deux changements du mot de passe krbtgt |
| **Droits modifiés** | S'ajoute des permissions sur un objet | 5136 sur `nTSecurityDescriptor` | Comparer aux droits d'origine |
| **AD CS** | Obtient un certificat au nom d'un autre | 4886 et 4887 sur l'autorité | Révoquer : un certificat survit au changement de mot de passe |
| **Stratégie de groupe** | Pousse un script ou une tâche | 5136, 5137, fichiers récents dans SYSVOL | Lister les machines qui l'ont appliquée |

Deux précisions utiles :

- la **durée de vie d'un ticket n'apparaît pas** dans les journaux des contrôleurs. Un ticket de dix ans se voit sur la machine qui le détient (`klist`), pas dans l'événement 4769 ;
- le chiffrement AES n'exclut pas un Kerberoasting, il le ralentit.

## 20.3 Évaluation de la profondeur de compromission

- [ ] **krbtgt** : un DCSync, une copie de `ntds.dit` ou un contrôleur compromis suffisent à le considérer comme perdu ;
- [ ] **comptes** : membres des groupes privilégiés, comptes créés ou réactivés sur la période ;
- [ ] **stratégies de groupe** créées ou modifiées ;
- [ ] **droits** sur la racine du domaine, `AdminSDHolder`, l'OU des contrôleurs ;
- [ ] **relations d'approbation** avec d'autres domaines ;
- [ ] **AD CS** : modèles modifiés, certificats délivrés ;
- [ ] **Entra Connect** : serveur touché, donc cloud à vérifier ;
- [ ] **DSRM** : mot de passe de secours changé, valeur de registre `DsrmAdminLogonBehavior`.

Les requêtes PowerShell sont au chapitre 49.

## 20.4 Fil rouge — BLACKTIDE : la profondeur de la compromission AD

> **🔍 BLACKTIDE — Épisode 20**
>
> Samedi 14h00. Léa (PRIS, spécialiste AD) présente ses conclusions à la cellule technique.
>
> **DCSync confirmé** sur DC01 à J-14. L'attaquant a obtenu tous les hashes NTLM du domaine, y compris le hash du krbtgt. **→ Golden Ticket possible et probable.**
>
> **Golden Ticket utilisé.** Les trois contrôleurs ont émis des tickets de service (4769) pour un compte sans aucune demande initiale (4768) correspondante. Sur FS01-Cologne, `klist` montre un ticket valable dix ans, alors que la politique du domaine est de 10 heures.
>
> **3 comptes admin cachés** créés à J-12 dans l'OU `OU=ServiceAccounts,OU=IT,DC=arvantis,DC=local` : `svc_monitor01`, `svc_backup_ext`, `svc_audit_temp`. Noms choisis pour se fondre dans les comptes de service légitimes. Tous membres du groupe Domain Admins.
>
> **1 GPO malveillante** : « Windows Update Configuration » créée à J-0, liée aux OU des serveurs de fichiers, exécutant le ransomware PhantomCrypt via un script de démarrage.
>
> **Modification des ACL** : GenericAll attribué au compte `svc_deploy` (le compte compromis) sur l'OU des serveurs critiques — permettant à ce compte de modifier n'importe quel objet dans cette OU.
>
> **DSRM password** : non modifié par l'attaquant (il n'en a pas eu besoin — le Golden Ticket lui suffisait).
>
> **Conclusion de Léa :** « L'AD est compromis en profondeur. Un simple reset de mots de passe ne suffit pas. Il faut réinstaller les trois contrôleurs de domaine à partir d'un contrôleur pivot isolé, changer deux fois le mot de passe krbtgt, supprimer les 3 comptes cachés, retirer la GPO et corriger les ACL. Repartir d'un annuaire vide n'est pas nécessaire si tout cela est fait proprement, mais le risque résiduel n'est pas nul. »

---
