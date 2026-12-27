---
title: Chapitre 16 — macOS forensics
source: Cyber/04 Forensic/Investigation numérique (forensic).md
note: Investigation numérique (forensic)
up:
- - Investigation numérique (forensic)
  - ../index.md
- - Partie IV — Analyse forensic avancée
  - index.md
---

## 16.1 Artefacts spécifiques macOS

macOS possède des artefacts forensic riches et spécifiques qui n'existent pas sur Windows ni Linux.

Le **Unified Logging** (introduit en macOS 10.12)[^macos-logs] est le système de journalisation le plus riche des OS modernes — il capture en continu un très grand nombre d'événements (processus, réseau, système, applications). L'outil `log show` permet d'interroger les logs avec des filtres : `log show --predicate 'processImagePath contains "ssh"' --start "2026-03-05 08:00:00" --end "2026-03-06 20:00:00"`. L'outil `log collect` exporte les logs pour analyse offline.

> **Ce journal est très court, et il raccourcit.** Sa taille est fixe, environ 500 Mo, alors que macOS écrit de plus en plus. Sur les Mac d'un même auteur, il couvrait 40 jours en 2017, environ 3 jours en mars 2026 et **moins de 20 heures en décembre 2026**.[^fo-maclog] Sur un Mac, `log collect` est donc la première commande, le jour même. Beaucoup de valeurs y sont masquées (`<private>`).

![Quatre barres décroissantes : 40 jours en 2017, 8 en 2019, 3 en mars 2026, 19 heures en décembre 2026](../../../../assets/investigation-numerique-forensic-journal-macos.webp)

*Mesures faites sur les machines d’un seul auteur : l’ordre de grandeur compte plus que la valeur. Graphique du cours, d’après The Eclectic Light Company.*

Les **FSEvents** (File System Events, stockés dans `.fseventsd/` à la racine de chaque volume) enregistrent toutes les modifications du système de fichiers avec un identifiant d'événement séquentiel. Ils persistent même après suppression des fichiers — c'est l'équivalent fonctionnel du $UsnJrnl de Windows.

**KnowledgeC.db** (`~/Library/Application Support/Knowledge/KnowledgeC.db`) est une base SQLite qui enregistre l'activité utilisateur : applications ouvertes avec durée d'utilisation, activité réseau, période d'éveil de la machine, et interactions utilisateur. Depuis macOS 13, une grande partie de ces données est passée dans **Biome** (`~/Library/Biome/streams/`), au format SEGB. Un outil qui ne lit que KnowledgeC conclut à tort que l'utilisateur n'a rien fait. Dans macOS 26, le flux `App.MenuItem` enregistre même le texte des **menus choisis** : « Compresser », « Vider la corbeille ».[^fo-biome]

Les **Spotlight metadata** (index `.Spotlight-V100/`) contiennent les métadonnées de tous les fichiers indexés par Spotlight — même si les fichiers sont supprimés, les métadonnées peuvent persister dans l'index.

**TCC.db** (`~/Library/Application Support/com.apple.TCC/TCC.db`) enregistre les permissions d'accès aux ressources sensibles (caméra, microphone, fichiers, accessibilité). Un malware qui a obtenu l'accès à l'accessibilité ou au Full Disk Access sera visible dans TCC.db. Il existe une base par utilisateur et une base système (`/Library/Application Support/com.apple.TCC/TCC.db`), où figure l'accès complet au disque.

**LaunchAgents / LaunchDaemons** (`~/Library/LaunchAgents/`, `/Library/LaunchAgents/`, `/Library/LaunchDaemons/`) sont les mécanismes de persistance macOS — des fichiers plist qui définissent des programmes à exécuter automatiquement. Depuis macOS 13, `sfltool dumpbtm` liste tous les éléments d'ouverture connus du système, y compris ceux qu'une application a enregistrés sans fichier plist visible.

**Quarantaine et Gatekeeper** : `~/Library/Preferences/com.apple.LaunchServices.QuarantineEventsV2` (base SQLite) garde la date, l'application et souvent l'adresse d'origine des fichiers téléchargés. Un fichier récupéré avec `curl` dans un terminal n'y figure pas, ce que les voleurs d'informations exploitent.

Outils macOS forensics : **mac_apt** (macOS Artifact Parsing Tool — open source, parse les artefacts spécifiques macOS), **APOLLO** (Apple Pattern of Life Lazy Output — parse KnowledgeC.db et d'autres bases de données d'activité), et **Unified Log Parser**.

**Acquérir un Mac récent.** Sur Apple Silicon et T2, le stockage est soudé et chiffré par la puce : pas d'image physique exploitable, pas de dump mémoire par les outils courants. On travaille **allumé et déverrouillé**, avec le mot de passe, par une collecte logique (UAC, outil commercial, ou copie d'un instantané APFS). Prévoir d'accorder l'accès complet au disque à l'outil, et noter que ce geste modifie TCC.db.

[^macos-logs]: Mandiant, [les journaux unifiés de macOS](https://cloud.google.com/blog/topics/threat-intelligence/reviewing-macos-unified-logs).
[^fo-maclog]: The Eclectic Light Company, [How long does the log keep entries?](https://eclecticlight.co/2026/03/12/how-long-does-the-log-keep-entries/) (mars 2026) et [The active log is getting briefer](https://eclecticlight.co/2026/12/11/the-active-log-is-getting-briefer/) (décembre 2026).
[^fo-biome]: Unit 42, [New macOS artifact discovered](https://unit42.paloaltonetworks.com/new-macos-artifact-discovered/), 2026.

---
