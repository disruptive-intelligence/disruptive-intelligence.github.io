---
title: Chapitre 4 — Les notions indispensables
source: Cyber/06 Détection & réponse/Détection & SOC/Traiter les alertes de sécurité au quotidien.md
note: Traiter les alertes de sécurité au quotidien
up:
- - Traiter les alertes de sécurité au quotidien
  - ../index.md
- - Partie I — Comprendre l'alerte
  - index.md
---

Neuf notions reviennent dans toutes les procédures.

## Processus parent, processus enfant

Chaque programme est lancé par un autre. La **relation** entre les deux en dit plus que le programme lui-même.

![Arbre de processus annoté : outlook.exe lance winword.exe, qui lance cmd.exe, puis powershell.exe qui contacte Internet et crée une tâche planifiée](../../../../assets/traiter-les-alertes-de-securite-au-quotidien-arbre-processus.webp)

*Un arbre de processus se lit de haut en bas : la rupture est à l'endroit où un document lance une console. Figure : Disruptive Intelligence.*

| Relation | Lecture |
|---|---|
| `explorer.exe` → `chrome.exe` | Normal : l'utilisateur a double-cliqué |
| `services.exe` → `svchost.exe` | Normal : un service démarre |
| `outlook.exe` → `winword.exe` | Normal : une pièce jointe est ouverte |
| `winword.exe` → `cmd.exe` ou `powershell.exe` | **Anormal** : un document n'a pas à lancer une console |
| `explorer.exe` → `powershell.exe` avec une longue commande | Suspect : commande collée dans la fenêtre Exécuter (chapitre 26) |
| `w3wp.exe` → `cmd.exe` | **Grave** : un serveur web lance une console |
| `wmiprvse.exe`, `services.exe` → `cmd.exe` | Exécution à distance possible (chapitre 41) |

La fiche [Repérer une relation parent-enfant anormale](../../../../../cheatsheets/windows/reperer-une-attaque/reperer-une-relation-parent-enfant-anormale.md) détaille la recherche dans les journaux.

## Le hash

Empreinte unique d'un fichier. Un seul octet change, le hash change entièrement.

- **Utile pour** : chercher le même fichier sur tout le parc, interroger une base de réputation sans envoyer le fichier.
- **Limite** : l'attaquant modifie son fichier à chaque envoi. Un hash **inconnu** ne veut pas dire sain, seulement « jamais vu ».

## La marque du web (MotW)

Windows ajoute aux fichiers venus d'Internet une étiquette cachée, `Zone.Identifier`. Elle contient souvent l'adresse d'origine.

```powershell
Get-Content .\facture.zip -Stream Zone.Identifier
```


```text
[ZoneTransfer]
ZoneId=3
ReferrerUrl=https://portail.example/
HostUrl=https://cdn.example/facture.zip
```


`ZoneId=3` signifie Internet. C'est la réponse à « d'où vient ce fichier ? » en une commande.

- La marque n'existe que sur un volume **NTFS** : une clé USB en FAT32 ou exFAT la perd.
- Un fichier arrivé par le client de synchronisation OneDrive ne la porte pas.[^c4-motw]
- C'est elle qui déclenche l'avertissement SmartScreen et le blocage des macros Office venues d'Internet.

## Le LOLBin

*Living off the Land Binary* : un programme légitime de Windows, signé par Microsoft, détourné par l'attaquant. L'antivirus le connaît et le laisse passer : seule la **ligne de commande** trahit l'abus.

| Outil | Usage normal | Usage suspect |
|---|---|---|
| `powershell.exe` | Administration | `-enc`, `-w hidden`, téléchargement |
| `mshta.exe` | Vieilles applications HTA | Une adresse web en argument |
| `rundll32.exe` | Charger une DLL système | Une DLL dans `Temp` ou `Public` |
| `regsvr32.exe` | Enregistrer un composant | `/i:` suivi d'une adresse web |
| `certutil.exe` | Certificats | `-urlcache`, `-decode` |
| `bitsadmin.exe`, `curl.exe` | Transferts | Écriture d'un exécutable dans un dossier utilisateur |
| `wmic.exe`, `schtasks.exe` | Administration | Lancés par Office ou un navigateur |

Le site LOLBAS recense ces détournements, outil par outil.[^c4-lolbas]

## La persistance

Ce qui permet à un programme de revenir après un redémarrage : clé `Run`, tâche planifiée, service, dossier Démarrage, abonnement WMI. Un malware supprimé **avec** sa persistance encore en place reviendra. Inversement, une clé `Run` qui pointe vers un fichier déjà supprimé explique une alerte qui revient chaque matin.

## Le C2

*Command and Control* : le serveur depuis lequel l'attaquant pilote la machine. Un signe classique est le **battement** : une connexion à intervalle régulier, vers la même destination, même la nuit.

## L'infostealer

Malware qui prend tout en quelques secondes puis s'efface : mots de passe du navigateur, **cookies de session**, portefeuilles, fichiers. Le poste peut sembler sain une minute plus tard. Le vrai dégât est ailleurs : dans les comptes.

## Le jeton et le cookie de session

Preuve qu'une connexion a déjà été validée, MFA comprise. Celui qui la vole entre **sans mot de passe et sans MFA**. Changer le mot de passe ne suffit donc pas : il faut aussi **révoquer les sessions**.

## IOC et comportement

- **IOC** : une trace précise (hash, IP, domaine). Facile à chercher, vite périmée.
- **Comportement** (TTP) : une façon de faire (Word lance PowerShell). Plus durable.

Voir la fiche [IOC, IOA, TTP](../../../notions/ioc-ioa-ttp.md).

[^c4-motw]: Microsoft, [Macros from the internet are blocked by default in Office](https://learn.microsoft.com/en-us/microsoft-365-apps/security/internet-macros-blocked)
[^c4-lolbas]: [Projet LOLBAS](https://lolbas-project.github.io/)
