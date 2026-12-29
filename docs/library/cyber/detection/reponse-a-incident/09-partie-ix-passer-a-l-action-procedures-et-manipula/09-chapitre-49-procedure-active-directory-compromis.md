---
title: 'Chapitre 49 — Procédure : Active Directory compromis'
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - 'Partie IX — Passer à l''action : procédures et manipulations'
  - index.md
---

*À mener avec un prestataire si l'équipe ne l'a jamais fait. Une erreur ici arrête toute l'organisation.*

## 49.1 Mesurer la profondeur

Depuis un poste sain, avec un compte dédié. Les groupes sont désignés par leur numéro, valable en français comme en anglais.

```powershell
Import-Module ActiveDirectory
$dom    = Get-ADDomain
$sid    = $dom.DomainSID.Value
$depuis = (Get-Date).AddDays(-60)

# Administrateurs du domaine (-512) et de l'entreprise (-519, domaine racine)
Get-ADGroupMember "$sid-512" -Recursive | Select-Object SamAccountName, objectClass
Get-ADGroupMember "$sid-519" -Recursive | Select-Object SamAccountName, objectClass

# Comptes créés récemment
Get-ADUser -Filter 'whenCreated -ge $depuis' -Properties whenCreated, adminCount, ServicePrincipalName |
  Sort-Object whenCreated | Select-Object whenCreated, SamAccountName, Enabled, adminCount

# krbtgt : date du dernier changement
Get-ADUser krbtgt -Properties PasswordLastSet, 'msDS-KeyVersionNumber' |
  Select-Object PasswordLastSet, 'msDS-KeyVersionNumber'

# Qui peut répliquer l'annuaire (droits utilisés par DCSync)
$rep = '1131f6aa-9c07-11d1-f79f-00c04fc2dcd2','1131f6ad-9c07-11d1-f79f-00c04fc2dcd2'
(Get-Acl "AD:\$($dom.DistinguishedName)").Access |
  Where-Object { $rep -contains $_.ObjectType.Guid } |
  Select-Object IdentityReference, AccessControlType, ObjectType

# Droits posés sur AdminSDHolder, recopiés sur tous les comptes protégés
(Get-Acl "AD:\CN=AdminSDHolder,CN=System,$($dom.DistinguishedName)").Access |
  Select-Object IdentityReference, ActiveDirectoryRights, AccessControlType
```


Dans la liste des droits de réplication, on attend les contrôleurs de domaine, les administrateurs, et le compte de Microsoft Entra Connect. **Tout autre nom s'explique ou s'élimine.**

## 49.2 Endiguer sans tout casser

- [ ] préserver un contrôleur (chapitre 47) ;
- [ ] interdire Internet aux contrôleurs de domaine ;
- [ ] désactiver les comptes **identifiés** comme utilisés par l'attaquant ;
- [ ] administrer uniquement depuis des postes neufs ;
- [ ] suspendre les stratégies suspectes, après copie ;
- [ ] surveiller les événements 4662, 4720, 4728, 4732, 4756, 5136 ;
- [ ] **ne pas encore** changer krbtgt ni tous les mots de passe : l'attaquant les relirait.

## 49.3 Évincer : la méthode du contrôleur pivot

L'ANSSI décrit cette opération pour une forêt à un seul domaine, avec interruption de service[^c49-t0] :

```mermaid
flowchart TB
    A["Serveur neuf, isolé :<br/>futur contrôleur pivot"] --> B["Arrêt du système d'information,<br/>sauf un contrôleur<br/>qui porte tous les rôles"]
    B --> C["Réplication vers le pivot"]
    C --> D["Pivot isolé,<br/>ancien contrôleur coupé"]
    D --> E["Contrôle du pivot<br/>et nettoyage de l'annuaire"]
    E --> F["Premier contrôleur neuf<br/>répliqué depuis le pivot"]
    F --> G["Pivot rétrogradé<br/>puis détruit"]
    G --> H["Autres contrôleurs neufs"]
    H --> I["Réouverture"]
```


![Quatre étapes : réplication vers le pivot, nettoyage en zone isolée, premier contrôleur neuf, autres contrôleurs](../../../../assets/reponse-a-incident-controleur-pivot.webp)

*Le contrôleur pivot n'est relié à l'ancien réseau que le temps d'une réplication. Schémas : [ANSSI, La remédiation du tier 0 Active Directory](https://messervices.cyber.gouv.fr/documents-guides/20231218_Volet_technique_cyberattaquesetremediation_a5_v1h.pdf), [Licence ouverte 1.0](https://www.etalab.gouv.fr/licence-ouverte-open-licence/), quatre figures réunies.*

Quatre points qui évitent un désastre :

- **éteindre tout le reste** avant de commencer, en particulier Exchange : il peut devenir irrécupérable s'il tourne sans contrôleur ;
- les nouveaux contrôleurs reprennent **les noms et adresses** des anciens ;
- **tous** les contrôleurs sont remplacés, sans exception ;
- le pivot contient les nouveaux secrets : il est détruit de façon sûre.

## 49.4 Les secrets à renouveler

- [ ] **krbtgt**, deux fois ;
- [ ] administrateur intégré du domaine (RID 500) ;
- [ ] mot de passe de restauration **DSRM** de chaque contrôleur ;
- [ ] comptes d'administration et comptes de service ;
- [ ] clé racine **KDS**, puis comptes gérés (gMSA) du niveau 0 ;
- [ ] secrets des **relations d'approbation** ;
- [ ] compte de synchronisation **Entra Connect** ;
- [ ] clés privées des autorités de certification ;
- [ ] comptes machines sensibles ;
- [ ] tous les utilisateurs, en dernier.

## 49.5 Changer le mot de passe krbtgt

1. Vérifier la réplication. Aucune erreur ne doit apparaître :

```powershell
repadmin /replsummary
repadmin /showrepl
```


2. Dans *Utilisateurs et ordinateurs Active Directory*, afficher les fonctionnalités avancées, puis réinitialiser le mot de passe de `krbtgt`. La valeur saisie importe peu : Windows en génère une forte[^c49-krb].
3. Vérifier que `PasswordLastSet` et le numéro de version ont changé sur **chaque** contrôleur.
4. Attendre **plus de 10 heures**, ou la durée de vie des tickets si elle a été modifiée.
5. Vérifier de nouveau la réplication, puis recommencer une fois.
6. Surveiller les échecs Kerberos. Redémarrer les services qui n'ont pas renouvelé leurs tickets.

S'il existe des contrôleurs en lecture seule, chacun a **son propre** compte `krbtgt_<numéro>`.

## 49.6 Après

- modèle d'administration en niveaux, postes dédiés ;
- comptes sensibles dans le groupe *Protected Users*, après essai ;
- alerte sur toute modification des groupes privilégiés ;
- krbtgt changé périodiquement, selon la même procédure ;
- audit régulier de l'annuaire.

[^c49-t0]: ANSSI, [La remédiation du tier 0 Active Directory](https://messervices.cyber.gouv.fr/documents-guides/20231218_Volet_technique_cyberattaquesetremediation_a5_v1h.pdf), annexe B, décembre 2023.
[^c49-krb]: Microsoft, [Resetting the krbtgt password](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/forest-recovery-guide/ad-forest-recovery-reset-the-krbtgt-password)

---
