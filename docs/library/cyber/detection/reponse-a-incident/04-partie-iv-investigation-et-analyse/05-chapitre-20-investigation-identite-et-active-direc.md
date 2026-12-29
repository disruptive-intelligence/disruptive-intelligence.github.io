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

Dans la quasi-totalité des compromissions Windows, l'objectif stratégique de l'attaquant est le contrôle de l'Active Directory. L'AD gère l'authentification de tous les utilisateurs, les autorisations sur toutes les ressources, le déploiement de logiciels et de configurations via GPO, et les secrets (hashes NTLM, clés Kerberos, et parfois mots de passe récupérables). Compromettre l'AD signifie contrôler l'ensemble du SI Windows — c'est pourquoi l'investigation AD est la composante la plus critique de l'IR dans un environnement Windows.

Concrètement, celui qui le contrôle peut se faire passer pour n'importe quel compte, déployer un rançongiciel sur tout le parc par stratégie de groupe, désactiver les défenses partout à la fois, et laisser derrière lui des accès discrets qui survivent aux changements de mots de passe. Ce dernier point explique pourquoi une remédiation d'annuaire ne ressemble à aucune autre.

## 20.2 Techniques d'attaque AD et leur détection

**Kerberoasting :** l'attaquant demande des TGS (Ticket Granting Service) pour des comptes de service ayant un SPN (Service Principal Name), puis cracke les tickets offline pour obtenir le mot de passe en clair. Détection : Event ID 4769 avec encryption type RC4 (0x17), en volume anormal depuis un même compte. Le chiffrement AES n'exclut pas un Kerberoasting, il ralentit seulement le cassage ; il ne faut donc pas chercher uniquement le RC4. Implication IR : un compte de service demandé, doté de droits élevés et d'un mot de passe faible, est à considérer comme compromis.

**DCSync :** l'attaquant simule un contrôleur de domaine pour demander la réplication des hashes NTLM de tous les comptes, y compris le krbtgt. Détection : Event ID 4662 avec les GUID de réplication (`1131f6ad-...` et `1131f6aa-...`), provenant d'une machine qui n'est pas un DC. Implication IR : si le DCSync a réussi, TOUS les hashes sont compromis — y compris le krbtgt (Golden Ticket possible).

**Golden Ticket :** l'attaquant forge un TGT (Ticket Granting Ticket) avec le hash du compte krbtgt, lui donnant un accès illimité au domaine, sans expiration normale. Détection : demandes de tickets de service (4769) sans demande de TGT correspondante (4768), nom de compte ou de domaine incohérent, alerte d'un outil spécialisé comme Defender for Identity. La durée de vie du ticket, souvent citée, n'apparaît pas dans les journaux des contrôleurs : un ticket valable dix ans se voit avec `klist` sur la machine qui le détient, pas dans l'événement 4769. Implication IR : si un Golden Ticket a été créé, l'attaquant peut s'authentifier comme n'importe quel utilisateur du domaine, même après un reset des mots de passe — seul un double reset du krbtgt invalide les Golden Tickets.

**Modifications d'ACL/DACL :** l'attaquant modifie les permissions sur des objets AD (OU, groupes, comptes) pour se donner des droits persistants (GenericAll, WriteDACL, AddMember). Elles laissent un événement 5136 sur l'attribut `nTSecurityDescriptor` si l'audit est actif. Sans lui, ces modifications sont subtiles et difficiles à détecter sans un audit AD dédié. Outils de détection : BloodHound (visualisation des chemins d'attaque), PingCastle (score de sécurité AD et identification des faiblesses), Purple Knight (audit automatisé).

**Abus d'AD CS :** l'autorité de certification interne est devenue une cible à part entière. Une mauvaise configuration des modèles permet d'obtenir un certificat au nom d'un autre, y compris d'un administrateur. Détection : événements 4886 et 4887 sur le serveur de certification. Implication IR : il faut **révoquer** le certificat, car il continue de fonctionner après le changement du mot de passe du compte.

**Stratégies de groupe malveillantes :** l'attaquant utilise le mécanisme de déploiement de l'entreprise pour pousser un script ou une tâche planifiée. Détection : événements 5136 et 5137, fichiers récents dans SYSVOL. Implication IR : il faut dresser la liste des machines qui ont appliqué cette stratégie, et pas seulement la supprimer.

En résumé, pour chaque technique, la trace à chercher et la conclusion à en tirer :

| Technique | Ce que fait l'attaquant | Trace | Ce qu'il faut en conclure |
|---|---|---|---|
| **Kerberoasting** | Demande des tickets de service, casse le mot de passe hors ligne | 4769 en nombre depuis un même compte, chiffrement `0x17` (RC4) | Changer le mot de passe des comptes demandés, surtout les privilégiés |
| **DCSync** | Imite un contrôleur de domaine pour obtenir les secrets | 4662 avec les droits de réplication, par un compte qui n'est pas un contrôleur | Tous les secrets du domaine sont perdus, krbtgt compris |
| **Golden Ticket** | Fabrique un ticket avec le secret de krbtgt | 4769 sans demande 4768 correspondante ; compte ou domaine incohérent ; alerte Defender for Identity | Deux changements du mot de passe krbtgt |
| **Droits modifiés** | S'ajoute des permissions sur un objet | 5136 sur `nTSecurityDescriptor` | Comparer aux droits d'origine |
| **AD CS** | Obtient un certificat au nom d'un autre | 4886 et 4887 sur l'autorité | Révoquer : un certificat survit au changement de mot de passe |
| **Stratégie de groupe** | Pousse un script ou une tâche | 5136, 5137, fichiers récents dans SYSVOL | Lister les machines qui l'ont appliquée |

## 20.3 Évaluation de la profondeur de compromission

Les questions critiques que l'investigateur doit trancher pour déterminer le plan d'éradication :

Le **krbtgt est-il compromis ?** Un DCSync réussi, une copie du fichier `ntds.dit` ou un seul contrôleur de domaine compromis suffisent à le considérer comme perdu. Le double reset est alors obligatoire (Ch.27). Un seul reset ne suffit pas, car Active Directory conserve les 2 derniers mots de passe du krbtgt : les tickets forgés avec l'ancien resteraient valables jusqu'au second changement.

Des **comptes admin cachés** ont-ils été créés ? Vérification de tous les groupes privilégiés (Domain Admins, Enterprise Admins, Schema Admins, Administrators, mais aussi les groupes avec des délégations non standard) et de toutes les créations de comptes récentes.

Des **GPO malveillantes** existent-elles ? Revue de toutes les GPO créées ou modifiées récemment — une GPO malveillante peut déployer du malware, désactiver des défenses, ou modifier des configurations de sécurité sur tout le parc.

Les **ACL/DACL** ont-elles été modifiées ? Des permissions anormales sur des objets critiques (OU des DC, OU des serveurs, comptes de service) peuvent permettre une re-compromission même après éradication.

Quatre recoins sont régulièrement oubliés, et permettent à l'attaquant de revenir après un nettoyage que l'on croyait complet. Les **relations d'approbation** avec d'autres domaines, d'abord : une filiale compromise suffit. L'**autorité de certification** ensuite, avec ses modèles modifiés et ses certificats délivrés pendant la période. Le serveur **Entra Connect**, dont la compromission oblige à vérifier aussi le cloud. Et le mot de passe de secours **DSRM** des contrôleurs de domaine, avec la valeur de registre `DsrmAdminLogonBehavior`, qui permet de l'utiliser à distance.

La liste complète des vérifications, à cocher une par une :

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
