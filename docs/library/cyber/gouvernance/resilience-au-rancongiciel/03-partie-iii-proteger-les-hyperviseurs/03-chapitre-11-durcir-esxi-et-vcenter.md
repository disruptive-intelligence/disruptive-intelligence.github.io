---
title: Chapitre 11 — Durcir ESXi et vCenter
source: Cyber/08 Gouvernance & résilience/Résilience/Résilience au rançongiciel.md
note: Résilience au rançongiciel
up:
- - Résilience au rançongiciel
  - ../index.md
- - Partie III — Protéger les hyperviseurs
  - index.md
---

Une fois les accès maîtrisés, quelques réglages rendent l'hôte beaucoup plus difficile à détourner. Ils sont livrés avec le produit, ne coûtent rien et restent rarement activés.

## 11.1 Refuser les programmes inconnus

Un rançongiciel pour ESXi est un exécutable que l'on dépose sur l'hôte. Le réglage **`execInstalledOnly`** interdit de lancer tout programme qui n'a pas été installé dans un paquet signé. Le programme de l'attaquant est bien copié, et refuse de démarrer.

L'attaquant connaît la parade : désactiver le réglage. Mandiant l'observe couramment avant un chiffrement.[^gtig11] On verrouille donc la configuration avec la puce de sécurité du serveur, le **TPM**, associée au démarrage sécurisé. Le réglage devient obligatoire à chaque démarrage. La procédure officielle suit cet ordre.[^exec]

```bash
# État actuel : le mode doit être TPM, et le démarrage sécurisé exigé
esxcli system settings encryption get

# Si le mode vaut NONE, activer le TPM dans le micrologiciel, puis :
esxcli system settings encryption set --mode=TPM

# Activer le réglage au démarrage, redémarrer l'hôte, vérifier
esxcli system settings kernel set -s execInstalledOnly -v TRUE

# Le rendre obligatoire
esxcli system settings encryption set --require-exec-installed-only=T
esxcli system settings encryption get
```


On sauvegarde ensuite la clé de récupération de la configuration, sans laquelle un remplacement de carte mère empêcherait l'hôte de démarrer. Ce détail a causé plus de sueurs froides que les attaquants.

## 11.2 Fermer l'accès direct

Le **mode de verrouillage** impose de passer par vCenter pour toute modification. En mode normal, la console physique de l'hôte reste utilisable par quelques comptes d'exception. En mode strict, elle est désactivée, et un hôte séparé de son vCenter ne se gère plus du tout. Le mode normal convient à la plupart des organisations. La documentation précise que la liste des exceptions est faite pour des comptes de service : y ajouter des administrateurs annule l'intérêt du mécanisme.[^lock]

L'accès **SSH** et l'interpréteur de commandes restent arrêtés, et configurés pour ne pas redémarrer avec l'hôte. On les ouvre pour une intervention, avec un délai d'expiration.

Sur ESXi 8 et suivants, une commande interdit en outre à un vCenter compromis de changer les mots de passe des hôtes, une étape que l'on retrouve dans presque tous les récits d'attaque :

```bash
esxcli system account set -i vpxuser -s false
```


## 11.3 Un état des lieux en une commande

Avant de corriger, on regarde. Ce script PowerCLI, en lecture seule, dresse l'état de tous les hôtes. Il utilise les objets documentés par l'éditeur. Il n'a pas été rejoué sur une plateforme réelle pour ce cours : on l'essaie d'abord sur un hôte de test.

```powershell
# Lecture seule. Prérequis : module VMware PowerCLI et compte en lecture.
Connect-VIServer -Server vcenter.exemple.lan

Get-VMHost | ForEach-Object {
    $hote = $_
    $vue  = $hote | Get-View
    $ssh  = Get-VMHostService -VMHost $hote | Where-Object Key -eq 'TSM-SSH'
    $ad   = Get-VMHostAuthentication -VMHost $hote
    [pscustomobject]@{
        Hote          = $hote.Name
        Version       = "$($hote.Version) build $($hote.Build)"
        Verrouillage  = $vue.Config.LockdownMode
        SSH_actif     = $ssh.Running
        SSH_demarrage = $ssh.Policy
        Domaine       = $ad.Domain
        Journaux_vers = (Get-AdvancedSetting -Entity $hote -Name 'Syslog.global.logHost').Value
        Echecs_max    = (Get-AdvancedSetting -Entity $hote -Name 'Security.AccountLockFailures').Value
    }
} | Sort-Object Hote | Export-Csv .\etat-hotes.csv -NoTypeInformation -Encoding utf8
```


Le tableau obtenu se lit en une minute. Une colonne « Domaine » remplie, un accès SSH actif, une colonne de journaux vide : chaque anomalie est une tâche.

## 11.4 Le reste de la liste

L'éditeur publie et tient à jour un guide complet de configuration, avec les valeurs recommandées et des scripts d'audit.[^vcf] On y trouve plusieurs centaines de contrôles, ce qui décourage. Dans l'ordre d'utilité face à un rançongiciel, voici ceux qui viennent après les précédents :

1. envoyer les journaux des hôtes et de la console vers un serveur extérieur à la grappe ;
2. filtrer les sorties réseau de vCenter, qui n'a presque aucune raison de parler à Internet ;
3. chiffrer les disques des machines virtuelles de confiance maximale, ce qui rend inexploitable un disque détaché ;
4. supprimer les machines virtuelles éteintes et oubliées, qui servent d'établi à l'attaquant ;
5. corriger, avec un délai fixé à l'avance pour les failles exploitées.

[^gtig11]: Google Threat Intelligence Group, [étude citée au chapitre 1](https://cloud.google.com/blog/topics/threat-intelligence/ransomware-ttps-shifting-threat-landscape).
[^exec]: Broadcom, [*Activate or Deactivate the execInstalledOnly Enforcement for a Secure ESX Configuration*](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/8-0/vsphere-security-8-0/securing-esxi-hosts/securing-the-esxi-configuration/managing-a-secure-esxi-configuration/enable-or-disable-the-execinstalledonly-enforcement-for-a-secure-esxi-configuration.html).
[^lock]: VMware, [*Lockdown Mode*](https://docs.vmware.com/en/VMware-vSphere/8.0/vsphere-security/GUID-88B24613-E8F9-40D2-B838-225F5FF480FF.html), documentation de vSphere 8.
[^vcf]: Broadcom, [*VCF Security and Compliance Guidelines*](https://github.com/vmware/vcf-security-and-compliance-guidelines).

---
