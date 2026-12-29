---
title: 'Chapitre 23 — Ransomware : détection pré-déploiement et réponse'
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - 'Partie IV — Use cases : scénarios de menace'
  - index.md
---

Le ransomware est la dernière étape d'une chaîne d'attaque — les précurseurs sont détectables si le SOC sait quoi chercher. Les **précurseurs** (détectables heures à jours avant le chiffrement) : reconnaissance interne (balayage du réseau avec Advanced IP Scanner, exploration de l'annuaire avec BloodHound, AdFind, `nltest` ou `net group "Domain Admins" /domain`), mouvement latéral (PsExec, RDP, SMB — voir Ch.20), désactivation des défenses (arrêt de l'antivirus via PowerShell ou GPO, modification des GPO de sécurité, suppression des shadow copies — `vssadmin delete shadows /all` est un signal critique, presque toujours annonciateur d'un chiffrement), et le regroupement des données (copie vers une machine relais avant l'envoi à l'extérieur, en vue d'une double extorsion).

## 23.1 Les signes avant le chiffrement

Ces précurseurs se suivent dans un ordre assez stable, et la réaction attendue se durcit à mesure que l'on avance :

| Phase | Signes | Réaction |
|---|---|---|
| **Exploration** | Advanced IP Scanner, AdFind, BloodHound, `nltest`, `net group` | Qui, depuis où ? |
| **Mouvement** | PsExec, RDP, SMB entre postes | Isoler la source |
| **Sabotage** | Antivirus arrêté, exclusions ajoutées, pilote vulnérable chargé | **Alerte immédiate** |
| **Vol** | `rclone`, grosses archives, envoi massif | Couper la destination |
| **Dernière étape** | `vssadmin delete shadows`, `wbadmin delete catalog`, sauvegardes effacées, stratégie de groupe nouvelle | **Couper tout de suite** |

La phase de sabotage est la plus parlante. Arrêter un antivirus, lui ajouter des exclusions ou charger un pilote connu pour ses failles afin de le tuer : aucune de ces actions n'a sa place un jour ordinaire. Elle se situe aussi **avant** les dégâts, ce qui en fait le meilleur moment pour agir.

Un serveur de virtualisation sans EDR est une cible fréquente. Surveiller les connexions SSH et les arrêts de machines virtuelles. Les groupes l'ont compris depuis longtemps : chiffrer un seul hyperviseur revient à chiffrer d'un coup toutes les machines qu'il héberge.

## 23.2 La fenêtre d'action

On appelle parfois ***golden hour*** l'intervalle entre le mouvement latéral confirmé et le déploiement du ransomware. C'est la fenêtre de détection critique. Si le SOC détecte et confine pendant cette fenêtre, le ransomware est évité. Si la fenêtre est ratée, le chiffrement commence et les options se réduisent. Sa durée varie beaucoup, de quelques heures à plusieurs semaines, et personne ne peut la connaître d'avance.

Un autre délai, lui, s'est effondré. Beaucoup de groupes achètent leur accès à quelqu'un d'autre, spécialisé dans l'intrusion initiale. Le passage de main d'un groupe à l'autre demandait plus de 8 heures en médiane en 2022 ; il est tombé à **22 secondes** en 2025[^s23-mt]. Une alerte « mineure » sur un malware d'accès initial n'est donc plus mineure du tout : elle se traite **dans l'heure**, pas demain matin.

## 23.3 Les premiers gestes

Quand les signes sont là, l'ordre des gestes compte autant que leur rapidité :

1. **Isoler** les machines qui montrent les signes, par l'EDR.
2. **Appeler** : astreinte, responsable de la réponse, équipe système.
3. **Mettre les sauvegardes hors d'atteinte.**
4. **Mesurer l'étendue** : même commande, même destination, même compte ailleurs ?
5. **Bloquer** les comptes utilisés et la destination.
6. **Garder les preuves** : ne pas nettoyer, ne pas redémarrer sans réfléchir.

Isoler une seule machine donne l'illusion d'avoir agi. Si dix autres sont touchées, l'attaquant est prévenu et peut accélérer : chercher l'étendue **en même temps**.

Le troisième geste est celui qui change le plus l'issue. Une organisation dont les sauvegardes survivent perd quelques jours ; une organisation dont elles sont chiffrées négocie avec des criminels. Quant au dernier, il va contre un réflexe très naturel : redémarrer une machine qui se comporte mal efface la mémoire, où se trouve parfois la clé de chiffrement ou le programme de l'attaquant.

La suite appartient à la réponse à incident : voir la procédure rançongiciel de [Réponse à incident](../../reponse-a-incident/index.md).

## 23.4 Une recherche qui réunit les signes

Aucun des signes décrits plus haut n'est certain à lui seul. Un administrateur supprime parfois un cliché, un script d'installation ajoute parfois une exclusion. En revanche, **deux signes différents sur la même machine en 24 heures** justifient d'appeler l'astreinte. C'est ce que cherche cette requête, sur le principe de la corrélation vu au § 5.1 :

```text
index=sysmon EventCode=1 earliest=-24h
| eval signe=case(
    match(CommandLine,"(?i)vssadmin.*delete.*shadows|shadowcopy.*delete|wbadmin.*delete"), "sauvegardes locales effacées",
    match(CommandLine,"(?i)bcdedit.*recoveryenabled.*no"), "réparation de Windows coupée",
    match(CommandLine,"(?i)Set-MpPreference.*Disable|Add-MpPreference.*Exclusion"), "antivirus affaibli",
    match(CommandLine,"(?i)rclone.*(copy|sync)"), "copie vers l'extérieur",
    match(CommandLine,"(?i)nltest.*(dclist|domain_trusts)|net1?.* group .*domain admins"), "exploration du domaine",
    match(CommandLine,"(?i)wevtutil.* cl "), "journaux effacés")
| where isnotnull(signe)
| stats dc(signe) as nombre values(signe) as signes min(_time) as debut by host
| where nombre >= 2
| convert ctime(debut)
| sort - nombre
```


Chaque ligne du `case` nomme un signe en français, ce qui rend le résultat lisible par quelqu'un qui ne connaît pas la commande. Deux points sont à adapter :

- La commande s'appelle `net group "Domain Admins"` en anglais, `"Admins du domaine"` sur un domaine français : ajouter la forme utilisée chez vous.
- Les pilotes vulnérables utilisés pour tuer les EDR sont recensés sur [LOLDrivers](https://www.loldrivers.io/).

[^s23-mt]: Google Mandiant, [M-Trends 2026](https://cloud.google.com/blog/topics/threat-intelligence/m-trends-2026).

---
