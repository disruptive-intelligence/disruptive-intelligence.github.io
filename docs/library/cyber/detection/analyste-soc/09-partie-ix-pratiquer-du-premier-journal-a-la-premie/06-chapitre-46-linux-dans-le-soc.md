---
title: Chapitre 46 — Linux dans le SOC
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - 'Partie IX — Pratiquer : du premier journal à la première règle'
  - index.md
---

*Beaucoup de serveurs web, de conteneurs et d'équipements tournent sous Linux. Les journaux y sont plus simples à lire que sous Windows, du texte, une ligne par événement, mais souvent moins complets. Un SOC qui ne connaît que Windows laisse de côté une grande partie de ce qui est exposé à Internet.*

## 46.1 Où regarder

La première difficulté est que l'emplacement des journaux dépend de la famille de distribution :

| Question | Debian, Ubuntu | Red Hat, Rocky |
|---|---|---|
| Connexions SSH, `sudo` | `/var/log/auth.log` | `/var/log/secure` |
| Système | `/var/log/syslog` | `/var/log/messages` |
| Journal central | `journalctl` | `journalctl` |
| Actions fines | `/var/log/audit/audit.log` | `/var/log/audit/audit.log` |
| Serveur web | `/var/log/apache2`, `/var/log/nginx` | `/var/log/httpd`, `/var/log/nginx` |

Les distributions récentes n'installent pas toujours les fichiers texte : dans ce cas, tout est dans `journalctl`. Le programme `auditd` est souvent à installer. Sans lui, on ne saura pas quelle commande a été exécutée après une connexion, ce qui est pourtant la première question que l'on se pose. C'est l'équivalent de l'absence de ligne de commande sous Windows.

## 46.2 Les commandes de lecture

Quelques commandes donnent en deux minutes une bonne image de ce qui s'est passé sur une machine. Aucune ne modifie quoi que ce soit :

```bash
last -F | head                      # sessions récentes
sudo lastb | head                   # échecs récents
journalctl -u ssh --since "24 hours ago"
journalctl _COMM=sudo --since today
ps auxf                             # arbre des processus
ss -tupn                            # connexions et programmes
```


`last` montre les connexions réussies, `lastb` les échecs. `ps auxf` affiche les processus sous forme d'arbre, et l'on y cherche la même chose que sous Windows : un parent et un enfant qui n'ont rien à faire ensemble. `ss -tupn` relie chaque connexion ouverte au programme qui la tient.

Le service s'appelle `ssh` sur Debian et Ubuntu, `sshd` sur Red Hat.

## 46.3 Exercice : une connexion SSH

L'exercice se fait sur n'importe quel terminal Linux, y compris WSL sous Windows. On copie ces lignes dans un fichier `auth.log` :

```text
2026-11-18T02:11:03+01:00 srv-web sshd[4021]: Failed password for invalid user admin from 203.0.113.9 port 51022 ssh2
2026-11-18T02:11:05+01:00 srv-web sshd[4023]: Failed password for invalid user test from 203.0.113.9 port 51030 ssh2
2026-11-18T02:11:08+01:00 srv-web sshd[4025]: Failed password for root from 203.0.113.9 port 51044 ssh2
2026-11-18T02:11:12+01:00 srv-web sshd[4027]: Failed password for deploy from 203.0.113.9 port 51052 ssh2
2026-11-18T02:11:15+01:00 srv-web sshd[4029]: Accepted password for deploy from 203.0.113.9 port 51060 ssh2
2026-11-18T02:12:40+01:00 srv-web sudo:   deploy : TTY=pts/0 ; PWD=/home/deploy ; USER=root ; COMMAND=/usr/bin/id
2026-11-18T07:30:22+01:00 srv-web sshd[4410]: Accepted publickey for c.dupuis from 198.51.100.10 port 40112 ssh2: ED25519 SHA256:EXEMPLE
```


Avant de lancer la moindre commande, lisez-les une fois en entier. Que s'est-il passé ? Puis vérifiez avec deux recherches : la première compte les échecs par adresse, la seconde liste les réussites.

```bash
grep 'Failed password' auth.log | grep -oE 'from [0-9.]+' | sort | uniq -c | sort -rn
grep 'Accepted' auth.log | awk '{print $1, $4, $5, $7, $9}'
```


```text
      4 from 203.0.113.9
2026-11-18T02:11:15+01:00 Accepted password deploy 203.0.113.9
2026-11-18T07:30:22+01:00 Accepted publickey c.dupuis 198.51.100.10
```


Quatre échecs, puis une **réussite** de la même adresse trois secondes plus tard : le compte `deploy` est compromis. Quatre-vingt-cinq secondes après, `sudo` lui donne les droits `root`, et l'attaquant contrôle la machine. La connexion de 07 h 30, elle, utilise une clé et vient d'une adresse connue ; rien à signaler, c'est quelqu'un qui commence sa journée.

La leçon porte sur la détection. Quatre essais ont suffi. Une règle fixée à 50 échecs, réglage très courant pour éviter le bruit, n'aurait rien vu. La bonne question n'est pas « combien d'échecs ? », mais « y a-t-il eu une réussite **par mot de passe** depuis une adresse jamais vue ? ».

## 46.4 La persistance, à vérifier en cinq commandes

Une fois `root`, l'attaquant cherche à pouvoir revenir. Linux lui offre moins d'endroits que Windows, et cinq commandes couvrent les plus courants :

```bash
sudo find /home /root -name authorized_keys -exec ls -l {} \;
sudo crontab -l ; ls -l /etc/cron.*
systemctl list-timers --all
systemctl list-unit-files --state=enabled
awk -F: '$3==0' /etc/passwd
```


| Ligne | Cherche |
|---|---|
| 1 | Clé SSH ajoutée |
| 2 | Tâche planifiée (répéter par utilisateur avec `crontab -u`) |
| 3 | Minuterie systemd |
| 4 | Service lancé au démarrage |
| 5 | Compte avec les droits `root` : il ne doit y en avoir **qu'un** |

La première ligne est la plus rentable. Une clé ajoutée dans `authorized_keys` permet de revenir à tout moment, sans mot de passe, et survit à tous les changements de mot de passe que l'on fera ensuite. On compare chaque clé avec celles que l'équipe reconnaît ; une clé sans propriétaire est une porte dérobée.

---
