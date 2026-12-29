---
title: Chapitre 11 — Du signal faible à l'incident confirmé
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - Partie III — Détection, qualification et triage
  - index.md
---

## 11.1 Sources de détection et leurs biais

Chaque source de détection a un périmètre de visibilité et des angles morts. L'**EDR/XDR** détecte les comportements suspects sur les endpoints (exécution de binaires, modifications système, connexions réseau des processus) mais ne voit pas le trafic réseau entre les machines ni les activités cloud. Le **SIEM** voit les logs qui y sont envoyés — ce qui signifie que tout ce qui n'est pas journalisé est invisible (si le PowerShell script block logging n'est pas activé, le SIEM ne verra jamais les commandes PowerShell de l'attaquant). Le **NDR** voit le trafic réseau en temps réel mais ne voit pas le contenu du trafic chiffré (et la plus grande partie du trafic C2 passe aujourd'hui en HTTPS). Les **alertes antivirus** sont souvent noyées dans le bruit des faux positifs et des détections de PUA (Potentially Unwanted Applications). Le **signalement utilisateur** est parfois le premier signal (« j'ai cliqué sur un lien bizarre ») mais il est souvent tardif (l'utilisateur n'ose pas signaler, ou ne se rend pas compte). La **notification externe** (CERT-FR, partenaire, threat intel feed, notification par l'attaquant via une note de rançon) indique que la compromission est déjà connue en dehors de l'organisation — et souvent que le temps de séjour est déjà long.

Il faut garder en tête un angle mort commun à presque toutes les organisations : les **équipements sans agent**. Pare-feu, passerelles VPN, hyperviseurs, baies de stockage et serveurs trop anciens n'ont pas d'EDR, et leurs journaux restent souvent sur l'appareil. C'est précisément pour cette raison que les attaquants s'y installent.

La conséquence pour l'investigateur est qu'aucune source seule ne donne la vision complète. La corrélation multi-sources (endpoint + réseau + AD + cloud) est la seule méthode fiable pour établir l'étendue réelle de la compromission.

| Source | Ce qu'elle voit | Ce qu'elle rate |
|---|---|---|
| **EDR** | Processus, fichiers et connexions des machines équipées | Équipements réseau, hyperviseurs, machines sans agent, cloud |
| **SIEM** | Ce qu'on lui envoie | Tout le reste |
| **Sonde réseau (NDR)** | Flux, volumes, rythmes | Contenu chiffré, flux internes non captés |
| **Antivirus** | Fichiers connus | Outils légitimes détournés |
| **Utilisateur** | L'étrange, parfois avant les outils | Il hésite à signaler |
| **Extérieur** (CERT-FR, partenaire, attaquant) | Ce qui est déjà sorti | L'alerte arrive tard |

## 11.2 Le temps de séjour (dwell time)

Le dwell time — la durée entre la compromission initiale et la détection — est la métrique qui détermine la profondeur de l'investigation. La médiane mondiale mesurée par Mandiant est de **14 jours** en 2025, en hausse par rapport aux 11 jours de l'année précédente[^c11-mt]. Mais cette médiane masque une distribution très dispersée : les ransomwares sont souvent détectés en quelques jours, parce que l'attaquant accélère pour chiffrer et finit par se montrer, tandis que l'espionnage atteint une médiane de **122 jours** et que certaines opérations durent des années.

Le dwell time détermine la fenêtre temporelle de l'investigation : si l'attaquant est dans le réseau depuis 5 semaines, il faut investiguer 5 semaines de logs, d'artefacts, et de flux réseau. Si les logs ne couvrent que 30 jours, les premières actions de l'attaquant sont perdues.

Une autre observation change la façon de lire les alertes mineures. L'accès initial est souvent obtenu par un acteur, puis cédé à un autre, et Mandiant mesure un passage de relais désormais quasi immédiat entre les deux. Une petite alerte ancienne, un infostealer nettoyé il y a trois semaines et vite oublié, peut donc être l'entrée d'un incident majeur. Fermer le ticket parce que « l'antivirus a supprimé le fichier » laisse entière la question des mots de passe partis avec lui.

> **Bonne pratique :** ne jamais limiter la recherche à la semaine de l'alerte. Remonter au moins à la dernière date où l'on est sûr que tout allait bien.

## 11.3 Les signaux faibles pré-incident

Avant l'alerte majeure qui déclenche l'IR, des signaux faibles ont souvent été générés — et ignorés ou sous-priorisés. Les connexions à des heures inhabituelles (un compte de service qui s'authentifie à 3h du matin un dimanche), les alertes Kerberos en masse (erreurs de pré-authentification répétées sur de nombreux comptes = possible password spraying ou Kerberoasting), les modifications de GPO non documentées, les exécutions de binaires depuis des répertoires temporaires, les requêtes DNS vers des domaines générés algorithmiquement (DGA), et les petits pics d'exfiltration (quelques Go par jour, en dessous du seuil d'alerte mais visibles en tendance).

On peut y ajouter quelques signaux très parlants, et faciles à surveiller : une exclusion antivirus ajoutée sans demande, un agent de sécurité qui cesse de communiquer, un outil d'accès distant installé hors du catalogue de l'entreprise, ou une exécution depuis `Temp`, `Downloads`, `ProgramData` ou `Users\Public`.

La difficulté est que ces signaux sont noyés dans le bruit de fonctionnement normal d'un SI de 12 000 utilisateurs. L'amélioration de la détection des signaux faibles passe par le tuning des règles de détection (réduction des faux positifs pour rendre les vrais positifs visibles), la détection comportementale (baseline de normalité par utilisateur et par machine, alertes sur les écarts), et la corrélation multi-sources (un signal faible sur l'endpoint + un signal faible sur le réseau + un signal faible sur l'AD = un signal fort).

À défaut d'outil sophistiqué, une règle de bon sens rend déjà service : un signal seul est du bruit, mais **deux signaux sur la même machine ou le même compte** méritent une enquête.

## 11.4 Fil rouge — BLACKTIDE : les signaux manqués

> **🔍 BLACKTIDE — Épisode 11**
>
> L'investigation post-incident révélera que 3 alertes avaient été générées et classées faux positifs ou basse priorité. À J-30 : alerte sur un script PowerShell encodé, remontée par le contrôle de sécurité du VPN d'Arvantis lors d'une connexion du poste du DRH de GestPaie. L'alerte a été classée « PUA — faux positif probable » par le SOC N1. En réalité, c'était l'infostealer Lumma, actif depuis cinq jours. À J-21 : pic anormal de requêtes Kerberos TGS (Event ID 4769) avec encryption type RC4 (0x17) sur DC01 — signature classique de Kerberoasting. L'alerte SIEM a été classée « activité suspecte — priorité basse » parce que le volume ne dépassait pas le seuil d'alerte automatique. À J-15 : seconde alerte antivirus, cette fois sur DC01, pour un script PowerShell obfusqué dans `C:\Windows\Temp\`. Classée faux positif parce que « les admins utilisent parfois PowerShell sur les DC ».
>
> Trois occasions manquées de détecter l'intrusion 2 à 4 semaines plus tôt — quand le confinement aurait été beaucoup plus simple.

[^c11-mt]: Mandiant, [M-Trends 2026](https://cloud.google.com/blog/topics/threat-intelligence/m-trends-2026), 23 mars 2026.

---
