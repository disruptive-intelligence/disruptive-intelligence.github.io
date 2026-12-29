---
title: 'Chapitre 52 — Procédure : serveur web compromis'
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - 'Partie IX — Passer à l''action : procédures et manipulations'
  - index.md
---

## 52.1 Reconnaître un webshell

Un **webshell** est une page déposée sur le site, qui exécute les commandes de l'attaquant.

- fichier récent dans un dossier d'images ou de téléversement ;
- page appelée par une seule adresse, surtout en `POST` ;
- processus du serveur web qui lance un interpréteur de commandes ;
- fichier avec une date différente de ses voisins.

## 52.2 Collecter

```bash
# Linux : fichiers modifiés depuis 30 jours dans le site
sudo find /var/www -type f -mtime -30 -printf '%TY-%Tm-%Td %TH:%TM  %u  %s  %p\n' | sort
# Processus lancés par le compte du serveur web
ps -o user,pid,ppid,lstart,cmd -u www-data
# Copie du site et des journaux
sudo tar -czpf /mnt/usb/site.tgz /var/www
sudo tar -czpf /mnt/usb/journaux.tgz /var/log/nginx /var/log/apache2 2>/dev/null
```


```powershell
# Windows : pages récentes dans IIS
Get-ChildItem C:\inetpub\wwwroot -Recurse -File -Include *.aspx,*.ashx,*.asmx,*.asp,*.php |
  Where-Object LastWriteTime -gt (Get-Date).AddDays(-30) |
  Sort-Object LastWriteTime | Select-Object LastWriteTime, Length, FullName

# Processus enfants du serveur web
$w = (Get-Process w3wp -ErrorAction SilentlyContinue).Id
Get-CimInstance Win32_Process | Where-Object { $_.ParentProcessId -in $w } |
  Select-Object ProcessId, ParentProcessId, Name, CommandLine
```


La date d'un fichier se falsifie. Comparer aussi le site à la **version de référence** : dépôt de code, archive de livraison.

## 52.3 Remonter à l'entrée

1. Prendre le nom du fichier suspect.
2. Chercher dans les journaux du serveur sa **première** requête.
3. Noter l'adresse source, puis lister **tout** ce que cette adresse a demandé avant.
4. La requête qui précède le dépôt désigne la faille : téléversement, module, administration.
5. Chercher ce que le compte du serveur web pouvait lire : base de données, fichiers de configuration, secrets.

## 52.4 Remettre en service

- page d'attente servie depuis un autre hébergement ;
- serveur **réinstallé**, code redéployé depuis la référence ;
- faille corrigée avant la réouverture ;
- mots de passe de la base, clés et sessions renouvelés ;
- exécution interdite dans les dossiers de téléversement ;
- surveillance renforcée : la même adresse IP change, le même **comportement** revient.

---
