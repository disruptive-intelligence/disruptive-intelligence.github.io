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

Un site web est exposé par définition, et il est souvent géré à part : un prestataire l'a installé, une autre équipe l'héberge, et personne ne lit ses journaux. L'incident se découvre alors de l'extérieur, par un client, un moteur de recherche ou un hébergeur qui se plaint.

## 52.1 Reconnaître un webshell

Une page modifiée se voit. Ce que l'on ne voit pas, c'est ce qui permet d'y revenir.

Un **webshell** est une page déposée sur le site, qui exécute les commandes de l'attaquant.

Plusieurs indices le trahissent :

- fichier récent dans un dossier d'images ou de téléversement ;
- page appelée par une seule adresse, surtout en `POST` ;
- processus du serveur web qui lance un interpréteur de commandes ;
- fichier avec une date différente de ses voisins.

Le troisième est le plus solide. Un serveur web répond à des requêtes ; il n'a normalement aucune raison de lancer `cmd.exe`, `powershell` ou `sh`.

## 52.2 Collecter

Avant de toucher au site, on conserve son état et ses journaux. Sur un serveur Linux :

```bash
# Linux : fichiers modifiés depuis 30 jours dans le site
sudo find /var/www -type f -mtime -30 -printf '%TY-%Tm-%Td %TH:%TM  %u  %s  %p\n' | sort
# Processus lancés par le compte du serveur web
ps -o user,pid,ppid,lstart,cmd -u www-data
# Copie du site et des journaux
sudo tar -czpf /mnt/usb/site.tgz /var/www
sudo tar -czpf /mnt/usb/journaux.tgz /var/log/nginx /var/log/apache2 2>/dev/null
```


Sur un serveur Windows avec IIS :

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

Supprimer le webshell et remettre la page d'accueil prend dix minutes, et ne règle rien : la faille est toujours là, et des robots la retrouveront dans la journée. Il faut remonter jusqu'au dépôt du fichier, en suivant le fil à l'envers :

1. Prendre le nom du fichier suspect.
2. Chercher dans les journaux du serveur sa **première** requête.
3. Noter l'adresse source, puis lister **tout** ce que cette adresse a demandé avant.
4. La requête qui précède le dépôt désigne la faille : téléversement, module, administration.
5. Chercher ce que le compte du serveur web pouvait lire : base de données, fichiers de configuration, secrets.

La troisième étape raconte souvent toute l'attaque. On y voit l'adresse tester des dizaines de chemins, trouver un formulaire, s'y reprendre à trois fois, puis appeler pour la première fois le fichier qu'elle vient de déposer.

L'étape 5 mesure la gravité réelle. Si le compte du serveur web pouvait lire la base des clients, l'incident n'est plus une page défigurée, c'est une possible violation de données personnelles.

## 52.4 Remettre en service

On ne nettoie pas un serveur web compromis, on le remplace. Il est impossible d'être certain d'avoir trouvé tous les fichiers déposés, et un seul oubli suffit.

- page d'attente servie depuis un autre hébergement ;
- serveur **réinstallé**, code redéployé depuis la référence ;
- faille corrigée avant la réouverture ;
- mots de passe de la base, clés et sessions renouvelés ;
- exécution interdite dans les dossiers de téléversement ;
- surveillance renforcée : la même adresse IP change, le même **comportement** revient.

---
