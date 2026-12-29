---
title: Annexe D — Règles Sigma de référence
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - Annexes
  - index.md
---

*Six règles contrôlées avec `sigma check`, converties, puis essayées avec `sigma match` (sigma-cli 4.2) sur des événements fabriqués : elles trouvent les cas visés et ignorent les autres. Les essayer sur vos propres journaux avant toute mise en service.*

**Règle 1 — Téléchargement par certutil depuis Office** : voir la règle commentée au chapitre 7.

**Règle 2 — Kerberoasting, plus de 5 services en 5 minutes**

On procède en deux parties : une règle simple, qui repère chaque demande, puis une **corrélation**, qui compte ses résultats et ne se déclenche qu'au-delà du seuil.

```yaml
title: Demande de ticket de service en RC4
name: tgs_rc4
status: experimental
logsource:
    product: windows
    service: security
detection:
    selection:
        EventID: 4769
        TicketEncryptionType: '0x17'
    filtre_machines:
        ServiceName|endswith: '$'
    condition: selection and not filtre_machines
level: low
---
title: Kerberoasting probable, plus de 5 services demandés en 5 minutes
status: experimental
correlation:
    type: value_count
    rules:
        - tgs_rc4
    group-by:
        - IpAddress
    timespan: 5m
    condition:
        gt: 5
        field: ServiceName
level: high
tags:
    - attack.credential-access
    - attack.t1558.003
```


Résultat de la conversion pour Splunk :

```text
source="WinEventLog:Security" EventCode=4769 TicketEncryptionType="0x17" NOT ServiceName="*$"
| bin _time span=5m
| stats dc(ServiceName) as value_count by _time IpAddress
| search value_count > 5
```


Pour voir aussi les demandes en AES, retirer la ligne `TicketEncryptionType` et relever le seuil.

**Règle 3 — Pulvérisation de mots de passe**

Le principe est le même que pour la règle 2, appliqué cette fois aux échecs de connexion : une source unique, et au moins vingt comptes différents en dix minutes.

```yaml
title: Echec de connexion
name: echec_connexion
logsource:
    product: windows
    service: security
detection:
    selection:
        EventID: 4625
    condition: selection
---
title: Pulverisation de mots de passe, une source et beaucoup de comptes
status: experimental
correlation:
    type: value_count
    rules:
        - echec_connexion
    group-by:
        - IpAddress
    timespan: 10m
    condition:
        gte: 20
        field: TargetUserName
level: high
tags:
    - attack.credential-access
    - attack.t1110.003
```


**Règle 4 — Suppression des clichés instantanés**

Trois outils différents permettent d'effacer les clichés. La règle les couvre tous, parce qu'un attaquant qui trouve l'un bloqué essaiera simplement le suivant.

```yaml
title: Suppression des clichés instantanés
status: experimental
logsource:
    category: process_creation
    product: windows
detection:
    selection_vssadmin:
        Image|endswith: '\vssadmin.exe'
        CommandLine|contains|all:
            - 'delete'
            - 'shadows'
    selection_wmic:
        Image|endswith: '\wmic.exe'
        CommandLine|contains|all:
            - 'shadowcopy'
            - 'delete'
    selection_wbadmin:
        Image|endswith: '\wbadmin.exe'
        CommandLine|contains|all:
            - 'delete'
            - 'catalog'
    condition: 1 of selection_*
falsepositives:
    - Logiciel de sauvegarde, script d'administration
level: high
tags:
    - attack.impact
    - attack.t1490
```


**Règle 5 — Service PsExec installé**

Le niveau est « moyen », et non « élevé », car des administrateurs utilisent réellement PsExec. C'est la machine source et le compte qui diront s'il faut s'inquiéter.

```yaml
title: Service PsExec installé
status: experimental
logsource:
    product: windows
    service: system
detection:
    selection:
        Provider_Name: 'Service Control Manager'
        EventID: 7045
        ServiceName: 'PSEXESVC'
    condition: selection
falsepositives:
    - Administration légitime
level: medium
tags:
    - attack.lateral-movement
    - attack.t1021.002
```


**Règle 6 — Téléchargement par PowerShell**

```yaml
title: Téléchargement par PowerShell
status: experimental
logsource:
    category: process_creation
    product: windows
detection:
    selection_outil:
        Image|endswith:
            - '\powershell.exe'
            - '\pwsh.exe'
    selection_commande:
        CommandLine|contains:
            - 'Invoke-WebRequest'
            - 'iwr '
            - 'curl '
            - 'wget '
            - 'DownloadString'
            - 'DownloadFile'
            - 'Start-BitsTransfer'
    condition: all of selection_*
falsepositives:
    - Scripts d'installation et de déploiement
level: medium
tags:
    - attack.execution
    - attack.t1059.001
    - attack.command-and-control
    - attack.t1105
```


Cette dernière règle est **large** : elle sert à la chasse, pas à réveiller quelqu'un.

---
