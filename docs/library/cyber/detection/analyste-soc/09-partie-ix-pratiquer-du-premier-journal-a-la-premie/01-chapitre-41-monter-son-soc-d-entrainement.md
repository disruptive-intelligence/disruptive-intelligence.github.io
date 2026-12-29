---
title: Chapitre 41 — Monter son SOC d'entraînement
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - 'Partie IX — Pratiquer : du premier journal à la première règle'
  - index.md
---

*Un bon laboratoire tient sur un seul ordinateur. Son objectif est modeste : produire une action que l'on connaît, puis la retrouver dans les journaux. C'est ce va-et-vient, répété des dizaines de fois, qui apprend le métier.*

Personne n'apprend à lire des traces en ne regardant que des attaques. Il faut d'abord savoir à quoi ressemble une journée normale : une ouverture de session, une mise à jour, un script d'installation. Le laboratoire sert autant à cela qu'à reproduire des techniques offensives.

## 41.1 Le schéma

Deux machines virtuelles suffisent. La première est un Windows que l'on observe, la seconde un Linux qui reçoit ses journaux et permet de les interroger :

```mermaid
flowchart LR
    subgraph PC["Votre ordinateur"]
        A["VM Windows 11<br/>Sysmon + agent"] -->|journaux| B["VM Linux<br/>Wazuh ou Elastic"]
    end
    C["Navigateur"] --> B
```


La mémoire est la contrainte principale, parce que les deux machines tournent en même temps :

| Élément | Minimum confortable |
|---|---|
| Mémoire | 16 Go, 32 Go pour être à l'aise |
| Disque libre | 150 Go |
| VM Windows 11 | 2 processeurs, 4 Go, 64 Go |
| VM Linux du SIEM | 4 processeurs, 8 Go, 120 Go |

Avec 8 Go seulement, on peut commencer par le chapitre 43, qui ne demande aucune machine virtuelle, et revenir ici plus tard.

Deux règles sont à respecter dès le premier jour. Les machines virtuelles se trouvent sur un réseau **privé**, jamais relié à celui du travail : un test mal compris n'a aucune raison d'atterrir sur un vrai serveur. Et l'on prend un **instantané** avant chaque essai, pour y revenir ensuite. Cela évite de passer sa soirée à réparer une machine, et surtout de confondre les traces d'aujourd'hui avec celles de la semaine dernière.

## 41.2 Quel SIEM choisir ?

Il n'existe pas de meilleur choix dans l'absolu. Tout dépend de ce que l'on veut apprendre, et du SIEM que l'on rencontrera au travail :

| Choix | Pour qui | Limite |
|---|---|---|
| **Wazuh** | Débuter vite : agent, règles et tableaux prêts | Langage de recherche simple |
| **Elastic** | Apprendre EQL et ES\|QL | Un peu plus de réglages |
| **Splunk Free** | Apprendre SPL | 500 Mo par jour, ni alertes ni comptes |
| **Security Onion** | Tout-en-un, avec le réseau | Demande une grosse machine |
| **Aucun** | Commencer aujourd'hui | Voir le chapitre 43 |

Pour quelqu'un qui débute sans contrainte particulière, **Wazuh** est le plus gratifiant : on voit apparaître de vraies alertes dès la première heure. Celui qui sait déjà qu'il travaillera sur Splunk ou Elastic a en revanche intérêt à prendre directement l'outil concerné, quitte à peiner un peu plus au début.

Splunk Free n'a **pas d'authentification**[^s41-spl] : il ne faut jamais l'exposer sur un réseau partagé. C'est la contrepartie de la gratuité, et elle surprend ceux qui le laissent ouvert sur un réseau domestique ou d'école.

## 41.3 Installer Wazuh

L'installation se fait sur une VM Ubuntu Server récente, avec l'assistant fourni par l'éditeur. Voici la commande de la documentation officielle pour la version 5.0[^s41-waz] :

```bash
curl -sO https://packages.wazuh.com/production/5.x/installation-assistant/wazuh-install-5.0.0.sh
sudo bash ./wazuh-install-5.0.0.sh -a -id
```


L'option `-a` installe tout sur la même machine : le gestionnaire, qui reçoit les journaux et applique les règles ; le moteur de recherche, qui les conserve ; et le tableau de bord. L'opération dure quelques minutes. Le mot de passe du tableau de bord s'affiche **à la fin**, une seule fois, et il faut le noter à ce moment-là.

On ouvre ensuite `https://<adresse de la VM>` dans le navigateur. Il affiche un avertissement de certificat, ce qui est normal dans un laboratoire : le certificat a été créé par la machine elle-même, aucune autorité ne le garantit. Cette commande change à chaque version ; il faut donc vérifier celle du site officiel avant de la lancer.

L'agent Windows se déploie depuis le tableau de bord, qui prépare la commande avec le jeton d'inscription. On la copie dans la VM Windows, puis on contrôle :

```powershell
Get-Service WazuhSvc
```


Le service doit être en cours d'exécution, et la machine doit apparaître comme active dans le tableau de bord.

![Tableau de bord Wazuh : total des alertes, échecs d'authentification, tactiques ATT&CK et liste des alertes](../../../../assets/analyste-soc-wazuh-tableau-de-bord.webp)

*Un tableau de bord Wazuh : volumes en haut, tactiques ATT&CK à droite, alertes en bas. L'aspect change selon la version. Capture : Wazuh, Inc., [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Wazuh_XDR_screenshot.webp), GPLv2.*

## 41.4 Activer Sysmon

Sans Sysmon, Windows raconte peu de choses. Avec lui, chaque programme lancé, chaque connexion et chaque fichier déposé peuvent laisser une ligne. Sur un **Windows 11 récent**, c'est une fonctionnalité facultative, que l'on active dans un PowerShell administrateur :

```powershell
Enable-WindowsOptionalFeature -Online -FeatureName Sysmon
sysmon -i C:\Sysmon\sysmonconfig.xml
Get-Service sysmon*
```


Le fichier `sysmonconfig.xml` décide de ce qui sera enregistré. On ne l'écrit pas soi-même au début : on part d'un projet connu, comme SwiftOnSecurity ou sysmon-modular. Mais il faut **le lire** avant de l'appliquer, au moins en diagonale. C'est l'occasion de comprendre ce qui sera exclu, et donc ce que l'on ne verra pas. Si une version téléchargée séparément est déjà installée, on la désinstalle d'abord, car les deux ne cohabitent pas.

Reste à dire à l'agent Wazuh de lire ce journal, car il ne le fait pas de lui-même. On ajoute ce bloc dans son fichier `ossec.conf`, puis on redémarre le service :

```xml
<localfile>
  <location>Microsoft-Windows-Sysmon/Operational</location>
  <log_format>eventchannel</log_format>
</localfile>
```


## 41.5 Activer les journaux Windows utiles

Windows sait enregistrer beaucoup de choses utiles, mais il ne le fait pas par défaut. Trois réglages changent complètement ce que l'on pourra voir :

```powershell
auditpol /set /subcategory:"{0CCE922B-69AE-11D9-BED3-505054503030}" /success:enable
reg add "HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System\Audit" /v ProcessCreationIncludeCmdLine_Enabled /t REG_DWORD /d 1 /f
reg add "HKLM\SOFTWARE\Policies\Microsoft\Windows\PowerShell\ScriptBlockLogging" /v EnableScriptBlockLogging /t REG_DWORD /d 1 /f
```


Chaque ligne active une source différente :

| Ligne | Effet |
|---|---|
| 1 | Audit des processus créés (4688). L'identifiant marche dans toutes les langues de Windows |
| 2 | Ajoute la ligne de commande à 4688 |
| 3 | Enregistre le contenu des scripts PowerShell (4104) |

La deuxième est la plus importante des trois. Elle fait la différence entre « `powershell.exe` a été lancé » et « `powershell.exe` a été lancé avec cette commande », c'est-à-dire entre un constat et une preuve.

Ces commandes **modifient** la machine : à réserver à la VM. En entreprise, ce sont des stratégies de groupe.

## 41.6 Le premier test

Tout est installé, il faut maintenant vérifier que la chaîne fonctionne d'un bout à l'autre. Dans la VM Windows, on lance une commande sans danger, mais facile à reconnaître :

```powershell
powershell.exe -EncodedCommand VwByAGkAdABlAC0ASABvAHMAdAAgACcAYgBvAG4AagBvAHUAcgAgAGwAZQAgAFMATwBDACcA
```


Elle affiche simplement « bonjour le SOC ». Le texte est encodé en base64, exactement comme le font de nombreux attaquants pour rendre leurs commandes illisibles ; seul le contenu est inoffensif. On cherche ensuite la trace, d'abord au plus près, puis au plus loin :

1. sur la VM : Observateur d'événements, journal Sysmon, événement 1 ;
2. dans le SIEM : `EncodedCommand`.

Si l'événement est sur la VM mais pas dans le SIEM, on remonte la chaîne maillon par maillon. L'événement existe-t-il sur la machine ? L'agent tourne-t-il ? Le journal est-il déclaré ? L'heure des deux VM est-elle la même ? Cette dernière question paraît anodine, et elle explique pourtant un bon nombre de recherches vides : l'événement est arrivé, mais une heure plus tôt ou plus tard que la période affichée.

Ce dépannage n'est pas une perte de temps. C'est exactement celui que l'on fait dans un vrai SOC, avec dix mille machines au lieu d'une.

[^s41-spl]: Splunk, [About Splunk Free](https://help.splunk.com/en/splunk-enterprise/administer/admin-manual/10.0/configure-splunk-licenses/about-splunk-free).
[^s41-waz]: Wazuh, [Quickstart](https://documentation.wazuh.com/current/quickstart.html).

---
