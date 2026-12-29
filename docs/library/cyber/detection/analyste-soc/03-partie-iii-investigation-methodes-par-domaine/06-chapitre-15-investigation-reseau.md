---
title: Chapitre 15 — Investigation réseau
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - 'Partie III — Investigation : méthodes par domaine'
  - index.md
---

Les journaux réseau complètent l'enquête sur le poste et sur l'identité. Ils voient ce que la machine a envoyé, même quand elle ne s'en souvient plus.

**Analyse du beaconing C2 :** les logs proxy montrent les connexions HTTPS vers `185.xx.xx.xx` avec un rythme régulier (intervalle de 45 secondes ± 3 secondes). Le user-agent est `Mozilla/5.0 (Windows NT 10.0; Win64; x64) NorexiaUpdate/1.0` — un nom de navigateur fabriqué, qui imite un vrai mais porte un suffixe que personne d'autre n'emploie. Chercher ce texte dans tout le parc est un excellent pivot.

Pour confirmer un battement, on regarde quatre mesures ensemble :

| Mesure | Ici | Lecture |
|---|---|---|
| Intervalle moyen | 45 s | Trop court et constant pour un humain |
| Variation | ± 3 s, soit 7 % | Faible : machine |
| Nombre | Des milliers | Continu, nuit comprise |
| Volume par échange | Petit et stable | Attente d'ordres |

Des logiciels légitimes battent aussi : mise à jour, messagerie, supervision, EDR. **La régularité désigne un automate, pas un attaquant.** Ce qui tranche : le programme, le domaine, son âge, le nombre de postes concernés.

La figure suivante compare les deux rythmes. À gauche comme à droite, il y a du trafic ; mais l'humain lit, réfléchit, s'arrête, alors que la machine ne s'arrête jamais :

![Deux frises : connexions régulières d'un malware et connexions groupées d'une navigation humaine](../../../../assets/analyste-soc-battement-ou-humain.webp)

*Le battement du fil rouge, comparé à une navigation. Figure du cours, données simulées.*

**Recherche d'exfiltration.** On additionne les octets **envoyés** par destination :

```text
index=proxy src_host="WKS-IT-045" earliest=-72h
| stats sum(bytes_out) as octets by dest
| eval Go=round(octets/1024/1024/1024,2)
| sort - Go
| head 20
```


Résultat : dimanche, le poste WKS-IT-045, celui d'un administrateur, a lancé `rclone.exe`, qui a envoyé 12 Go vers un espace de stockage S3 externe. Le SRUM (*System Resource Usage Monitor*), le compteur d'usage réseau de Windows, confirme sur le poste que ce programme a transmis 12,3 Go en 4 heures. Deux sources indépendantes disent la même chose, l'une sur le réseau, l'autre sur la machine : la conclusion est solide.

**Reconstruction de la chronologie réseau.** En croisant pare-feu, proxy et DNS, on reconstitue les communications de l'attaquant heure par heure. La première résolution de `update-norexia[.]xyz` par le parc remonte à samedi 08 h 12 UTC, au moment du phishing, soit 47 h 30 avant l'alerte de lundi. C'est l'une des découvertes les plus importantes de l'enquête : l'attaquant n'est pas là depuis dix minutes, il est là depuis deux jours.

Quelques réflexes évitent les erreurs les plus courantes :

- l'adresse source au pare-feu peut être celle du **proxy** : croiser avec ses journaux ;
- vérifier le **bail DHCP** à l'heure exacte ;
- regarder les octets **envoyés**, pas seulement le total ;
- chercher la **première** apparition de la destination, pas la dernière.

**Lire une capture réseau.** Quand le pare-feu ou le NDR fournit un fichier `.pcap`, on l'ouvre dans **Wireshark**, sur une machine isolée si le contenu est suspect. Une capture contient vite des centaines de milliers de paquets, et la lire ligne par ligne n'a aucun sens. On part du général pour aller au particulier :

1. **Statistiques → Hiérarchie des protocoles** : de quoi est fait le trafic ?
2. **Statistiques → Conversations**, triées par volume : qui parle le plus, à qui ?
3. Appliquer un filtre, puis **clic droit → Suivre le flux**.

![Fenêtre de Wireshark : liste des paquets, détail d'un paquet et contenu en hexadécimal](../../../../assets/analyste-soc-wireshark.webp)

*Wireshark : en haut les paquets, au milieu le détail, en bas le contenu brut. Capture : VulcanSphere, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Wireshark_3.6_screenshot.png), GPL.*

Quelques filtres suffisent pour la plupart des enquêtes :

| Filtre Wireshark | Montre |
|---|---|
| `ip.addr == 203.0.113.50` | Tout ce qui touche cette adresse |
| `dns.flags.response == 0` | Les domaines demandés |
| `dns.qry.name contains "norexia"` | Un domaine précis |
| `http.request` | Les requêtes web en clair |
| `tls.handshake.extensions_server_name` | Le nom du site, même en HTTPS |
| `tcp.flags.syn == 1 && tcp.flags.ack == 0` | Les tentatives de connexion : utile contre un balayage |
| `smb2` | Les échanges de fichiers Windows |

En HTTPS, le contenu reste illisible, et beaucoup de débutants en concluent qu'il n'y a rien à voir. C'est une erreur : le **nom du site**, l'heure, la durée et le volume suffisent souvent à comprendre ce qui s'est passé.

**Lire les métadonnées.** Conserver toutes les captures coûterait trop cher. Un capteur **Zeek** écrit à la place un journal par protocole, beaucoup plus léger, que l'on peut garder des mois :

| Journal | Contenu |
|---|---|
| `conn.log` | Toutes les connexions : durée, volume dans chaque sens |
| `dns.log` | Questions et réponses |
| `ssl.log` | Nom du site, version, empreinte |
| `http.log` | Requêtes en clair |
| `files.log` | Fichiers vus, avec leur empreinte |

Le champ `uid` est commun à ces journaux : il relie une connexion à son site et à ses fichiers.

---
