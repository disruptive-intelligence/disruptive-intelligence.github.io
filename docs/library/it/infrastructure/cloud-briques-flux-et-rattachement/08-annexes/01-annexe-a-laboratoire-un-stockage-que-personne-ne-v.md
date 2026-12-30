---
title: 'Annexe A — Laboratoire : un stockage que personne ne voit d''Internet'
source: IT/06 Infrastructure & architecture/Cloud/Cloud — briques, flux et rattachement.md
note: Cloud — briques, flux et rattachement
up:
- - Cloud — briques, flux et rattachement
  - ../index.md
- - Annexes
  - index.md
---

## A.1 Ce que vous allez observer

Ce laboratoire construit, dans Azure, un réseau, un stockage fermé à Internet et un point d'accès privé. Il fait apparaître trois idées du cours : le plan de contrôle, les deux réponses du DNS et le journal d'audit.

Les commandes suivent la documentation de Microsoft[^ca-pe]. Elles n'ont pas été rejouées pour ce cours : si un message diffère, fiez-vous à la documentation. Il vous faut un abonnement personnel ou d'essai, jamais celui de votre employeur. Le coût attendu est de quelques centimes si vous supprimez tout à la fin, car un point d'accès privé est facturé à l'heure.

## A.2 Avant de commencer

1. Dans le portail, ouvrez la gestion des coûts et créez une alerte de budget de 5 euros.
2. Protégez le compte par un second facteur.
3. Ouvrez *Cloud Shell* en mode Bash, depuis le portail. Il n'y a rien à installer sur votre poste.

## A.3 Le réseau et le stockage

```bash
az group create --name rg-labo --location francecentral

az network vnet create --resource-group rg-labo --name vnet-labo \
  --address-prefixes 10.50.0.0/16 \
  --subnet-name snet-prive --subnet-prefixes 10.50.1.0/24

NOM=labo$RANDOM$RANDOM
az storage account create --resource-group rg-labo --name $NOM \
  --sku Standard_LRS --https-only true --min-tls-version TLS1_2 \
  --allow-blob-public-access false --public-network-access Disabled
```


Le nom du stockage doit être unique au monde, d'où les nombres tirés au hasard. Notez-le avec `echo $NOM`.

Vous venez de créer trois ressources sans voir de serveur, de câble ni de disque. Chaque commande était un appel au plan de contrôle.

## A.4 Le point d'accès privé

```bash
ID=$(az storage account show --resource-group rg-labo --name $NOM --query id --output tsv)

az network private-endpoint create --resource-group rg-labo --name pe-stockage \
  --vnet-name vnet-labo --subnet snet-prive \
  --private-connection-resource-id $ID --group-id blob \
  --connection-name cx-stockage

ZONE=privatelink.blob.core.windows.net
az network private-dns zone create --resource-group rg-labo --name $ZONE
az network private-dns link vnet create --resource-group rg-labo --zone-name $ZONE \
  --name lien-labo --virtual-network vnet-labo --registration-enabled false
az network private-endpoint dns-zone-group create --resource-group rg-labo \
  --endpoint-name pe-stockage --name groupe-dns \
  --private-dns-zone $ZONE --zone-name blob
```


## A.5 Les deux réponses

Regardez d'abord ce que répond le DNS *privé* :

```bash
az network private-dns record-set a list --resource-group rg-labo --zone-name $ZONE \
  --query "[].{nom:name, adresse:aRecords[0].ipv4Address}" --output table
```


L'adresse appartient à votre sous-réseau. Demandez ensuite le même nom depuis Internet, avec PowerShell sur votre poste, en remplaçant `NOM` :

```powershell
Resolve-DnsName NOM.blob.core.windows.net
```


La réponse contient un détour par `privatelink`, puis une adresse publique. Le même nom conduit donc à deux endroits. Depuis Internet, la connexion serait refusée, puisque l'accès public est désactivé. Vous venez de reproduire la situation du [chapitre 27](../04-partie-iv-rattacher-le-cloud-a-l-existant/04-chapitre-27-la-resolution-de-noms-reine-des-pannes.md).

## A.6 Le journal

```bash
az monitor activity-log list --resource-group rg-labo --offset 2h \
  --query "[].{heure:eventTimestamp, action:operationName.localizedValue, qui:caller, etat:status.value}" \
  --output table
```


Chaque création apparaît, avec votre identité et l'heure. Cherchez l'action qui a désactivé l'accès public. Demandez-vous ensuite ce qu'un intrus aurait laissé comme lignes. Le journal peut arriver avec quelques minutes de retard.

## A.7 Tout supprimer

```bash
az group delete --name rg-labo --yes --no-wait
```


Vérifiez dans le portail, dix minutes plus tard, que le groupe a disparu. Cette commande détruit tout sans autre question, une leçon à elle seule : le *droit* de l'exécuter en production mérite réflexion.

[^ca-pe]: Microsoft, *Create a private endpoint using Azure CLI*. https://learn.microsoft.com/en-us/azure/private-link/create-private-endpoint-cli
