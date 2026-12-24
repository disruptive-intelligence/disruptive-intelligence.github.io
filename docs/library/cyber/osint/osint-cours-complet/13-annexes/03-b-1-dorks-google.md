---
title: B.1 — Dorks Google
source: Cyber/02 OSINT/Méthode & enquête/OSINT — cours complet.md
note: OSINT — cours complet
up:
- - OSINT — cours complet
  - ../index.md
- - Annexes
  - index.md
---

**Opérateurs principaux.**

- `"phrase exacte"` — recherche littérale.
- `-mot` — exclusion.
- `site:domaine.com` — restriction à un domaine.
- `inurl:mot` — mot dans URL.
- `intitle:mot` — mot dans titre.
- `intext:mot` — mot dans corps.
- `filetype:pdf` — type de fichier.
- `before:2024-12-31` / `after:2020-01-01` — date.
- `OR` ou `|` — alternative.
- `AND` — implicite entre deux mots, donc inutile.
- `*` — wildcard.
- `mot1 AROUND(5) mot2` — les deux mots à cinq mots d'écart au plus. Non documenté, irrégulier.
- `&udm=14` à la fin de l'adresse — résultats web seuls, sans réponse de l'IA.

**Opérateurs dépréciés ou instables 2026.** `cache:` (retiré en 2024), `link:`, `info:` et `+` ne fonctionnent plus : pour imposer un mot, mettez-le entre guillemets. Le paramètre `num=100` a disparu en septembre 2025.

**Documents internes accidentellement exposés.**

```
site:technovert.fr filetype:pdf "confidential"
site:technovert.fr filetype:doc OR filetype:docx
site:technovert.fr filetype:xlsx
site:technovert.fr inurl:internal
"technovert" filetype:pdf "internal use only"
```


**Identités d'employés.**

```
site:linkedin.com/in/ "technovert"
"@technovert.fr" -site:technovert.fr
"works at technovert" site:facebook.com
"employé technovert" OR "salarié technovert"
```


**Credentials et fuites (à utiliser avec EXTRÊME prudence).**

```
"technovert" "password" filetype:txt
"@technovert.fr" "password"
inurl:wp-config.php "technovert"
"technovert" intext:"DB_PASSWORD"
"technovert" filetype:env
```


**Sous-domaines.**

```
site:*.technovert.fr -site:www.technovert.fr
```


**Erreurs révélatrices d'infrastructure.**

```
"technovert" intext:"Apache 2.4" inurl:phpinfo.php
"Index of /" "technovert"
intitle:"index of" "technovert" private
"technovert" intitle:"sql syntax error"
```


**Documents techniques.**

```
"technovert" filetype:log
"technovert" filetype:sql
"technovert" filetype:bak
"technovert" filetype:conf OR filetype:cfg
```



## B.2 — Dorks DuckDuckGo

DuckDuckGo accepte la plupart des opérateurs Google avec quelques spécificités :

- `!bang` redirige vers autres moteurs : `!g technovert` → Google, `!yt` → YouTube, `!w` → Wikipedia, `!gh` → GitHub.
- Plus respectueux privacy.
- Résultats issus surtout de Bing.
- `!g`, `!yt` : une fois redirigé, vous êtes chez Google, sans protection.

**Utile pour OSINT.** DuckDuckGo n'a pas la personnalisation Google. Résultats plus uniformes, sans bulle de filtre. Utile pour comparaison.


## B.3 — Dorks Bing

Opérateurs proches de Google avec spécificités :

- `contains:type` — pages contenant fichiers de ce type (`contains:pdf`).
- `feed:` — flux RSS.
- `hasfeed:` — pages avec flux RSS.
- `language:fr` — langue.
- `loc:FR` — localisation.
- `ip:203.0.113.10` — pages servies par cette IP (utile OSINT infrastructure).
- `linkfromdomain:` — abandonné, ne renvoie plus rien de fiable.

**Bing est souvent meilleur pour :** indexation profonde sites US, contenu Microsoft, archives OneDrive / SharePoint.


## B.4 — Dorks Yandex

Yandex utilise des opérateurs proches mais avec syntaxe propre :

- `mime:pdf` au lieu de `filetype:pdf`.
- `lang:fr` (codes ISO).
- `site:technovert.fr` (site et sous-domaines), `host:` (cet hôte seul), `domain:fr` (extension).
- `url:"path"` — recherche dans URL.
- `date:20251001`, `date:202510*`, `date:>20251001` — date de publication.
- `!mot` — forme exacte du mot ; `"phrase"` — expression exacte.
- `mot1 | mot2` — l'un ou l'autre ; `-mot` — exclusion. Les opérateurs de proximité ne sont plus pris en charge.

**Très utile pour.** Requêtes en russe / CEI, recherches d'images, indexation différente.


## B.5 — Dorks Shodan

Spécifique à infrastructure exposée.

**Opérateurs.**

- `port:22` — port spécifique.
- `country:FR` — pays.
- `city:Paris`.
- `org:"TechnoVert"` — organisation.
- `hostname:technovert.fr` — hostname.
- `ssl.cert.subject.cn:technovert` — CN du certificat.
- `ssl.cert.issuer.cn:"Let's Encrypt"` — émetteur.
- `product:Apache` — produit.
- `version:"2.4"` — version.
- `os:Linux` — OS.
- `before:2024-01-01`, `after:2023-01-01` — date.
- `tag:vpn` / `tag:webcam` / `tag:ics` — tags Shodan (offres payantes supérieures).
- `has_screenshot:true` — captures disponibles.
- `vuln:CVE-2021-44228` — vulnérabilité supposée d'après la version (offre payante). Déduction, pas test : beaucoup de faux positifs.

**Exemples.**

```
hostname:technovert.fr port:443
org:"TechnoVert" country:FR
ssl.cert.subject.cn:technovert
"webcam" country:FR
port:3389 has_screenshot:true   # RDP exposés (très sensible)
product:"Apache" version:"2.2"  # versions obsolètes
"Apache/2.4.49" "X-Powered-By"  # vulnérables CVE-2021-41773
vuln:CVE-2021-44228             # Log4Shell exposés
```


**Filtrez toujours sur votre périmètre.** Sans `org:` ou `hostname:`, ces requêtes listent les machines d'inconnus. Regarder est permis, s'y connecter ne l'est pas.


## B.6 — Dorks Censys

L'ancienne interface *Search* a fermé en septembre 2026. La plateforme actuelle utilise le langage **CenQL**, et l'offre gratuite donne 100 crédits par mois.

```
host.services.cert.parsed.subject.common_name: "technovert.fr"
host.services.software.product: "nginx"
host.services.port: 443
host.location.country_code: "FR"
host.autonomous_system.name: "OVH"
host.dns.names: "technovert.fr"
cert.names: "technovert.fr"
```


Censys propose **Censys Platform** (web et API) et **Censys ASM** (continu).


## B.7 — Dorks GitHub

Recherche de code et de secrets.

**Opérateurs.**

- `user:username` — utilisateur.
- `org:org-name` — organisation.
- `repo:user/repo` — dépôt spécifique.
- `path:.env` — nom de fichier ou chemin (remplace `filename:`).
- `path:*.py` — extension (remplace `extension:`).
- `language:python`.
- `path:src/` — chemin.
- `symbol:connect` — nom de fonction ou de classe.
- `/expression/` — expression régulière.
- `created:>2024-01-01` — créé après (recherche de **dépôts**, pas de code).
- `pushed:>2024-01-01` — pushed après.
- `stars:>100` — étoiles.

**Dorks pour secrets exposés (déontologie attentive).**

```
"technovert" "password"
"@technovert.fr" path:*.env
path:.env "technovert"
"DB_PASSWORD" "technovert"
"api_key" "technovert"
"AWS_SECRET_ACCESS_KEY" "technovert"
path:credentials "technovert"
"BEGIN RSA PRIVATE KEY" "technovert"
```


**Détection d'employés.**

```
"@technovert.fr" path:*.py
author-email:prenom.nom@technovert.fr   # onglet Commits
```



## B.8 — Dorks Telegram (via Telegago, Lyzem)

Telegram cherche dans tous les canaux publics depuis 2025, avec un nombre de recherches limité sans abonnement. Des index externes complètent, chacun partiel.

**Telegago**, moteur fondé sur Google Programmable Search (service annoncé fermé au 1er janvier 2027).

- Recherche par mots-clés simples.
- Couverture très partielle : seulement ce que Google a indexé.
- À remplacer par `site:t.me "mot"` dans Google.

**Telemetrio, TGStat, TelegramDB.**

- Recherche de canaux, historique d'abonnés, citations entre canaux.
- Filtres par langue et par pays.
- TGStat et ses équivalents russes voient vos recherches.

**Recherches typiques.**

- Nom de cible + secteur.
- Domaines suspects.
- Marque de l'organisation associée à « logs » ou « access », pour une veille défensive.
- Vente de données.


## B.9 — Dorks LinkedIn

LinkedIn restreint fortement. Quelques techniques :

**Recherche externe via Google.**

```
site:linkedin.com/in/ "technovert"
site:linkedin.com/in/ "ingénieur" "technovert"
site:linkedin.com/in/ inurl:"marc-delaunay"
site:linkedin.com/company "technovert"
```


**Filtres internes (Sales Navigator ou compte invest).**

- Industrie.
- Localisation.
- Ancienneté (« years of experience »).
- Postes actuels et passés.
- Écoles fréquentées.
- Compétences.
- Boolean : `("DAF" OR "CFO") AND "technovert" AND "Paris"`.

**Pour identifier transfuges.** Recherche par « previously at Technovert » via Sales Navigator.


## B.10 — Dorks Twitter / X

**X search avancée.** x.com/search-advanced, sur ordinateur et connecté.

**Opérateurs.**

- `from:username`.
- `to:username`.
- `since:2024-01-01`.
- `until:2024-12-31`.
- `near:"Paris" within:10km` (souvent désactivé).
- `lang:fr`.
- `filter:images`, `filter:videos`, `filter:links`.
- `min_retweets:50`, `min_replies:10`.
- `min_faves:100` (et non `min_likes`).
- `-filter:replies` — exclure réponses.
- `url:technovert` — messages contenant un lien vers ce domaine.
- `quoted_tweet_id:` et `conversation_id:` — citations d'un message, fil entier.

**Exemples.**

```
from:mdelaunay76 since:2024-01-01
"technovert" filter:images since:2025-09-01
"@mdelaunay76" -from:mdelaunay76   # mentions de
"technovert" lang:fr min_retweets:10
```



## B.11 — Dorks Wayback Machine

**Recherches Wayback.**

- `web.archive.org/web/*/technovert.fr` — toutes les versions.
- `web.archive.org/web/2020*/technovert.fr` — versions 2020.
- `archive.org/wayback/available?url=technovert.fr&timestamp=20200101` — API.
- `web.archive.org/web/*/technovert.fr/*` — toutes les adresses connues du site.

**Astuce.** Wayback indexe parfois des pages depuis longtemps supprimées de l'original. Mais plusieurs centaines de médias bloquent désormais ses robots : l'absence d'archive ne prouve pas l'absence de page.


## B.12 — Dorks WHOIS / DomainTools

Via DomainTools (payant) :

- Recherche WHOIS historique par email.
- Recherche par nom du registrant (données antérieures à 2018).
- Recherche par adresse postale.
- Recherche par téléphone.
- Reverse IP, reverse NS.

**Outils gratuits.**

- ViewDNS.info : reverse IP, reverse WHOIS basique.
- crt.sh : Certificate Transparency (couvre indirectement).


## B.13 — Dorks moteurs académiques

**Google Scholar.**

- `author:"X. Smith"` — auteur.
- `intitle:"climate"` — dans titre.
- `source:"Nature"` — journal source.
- Années : filtre latéral, ou `&as_ylo=2024&as_yhi=2026` dans l'adresse.

**Semantic Scholar.** Recherche par auteur, sujet, citations.

**Accès libre légal.** Unpaywall, CORE, HAL et arXiv donnent souvent le texte. Sci-Hub contrefait des articles et est bloqué en France par décision de justice.


## B.14 — Discipline d'usage

**Bonne pratique.**

- Variations multiples sur même requête.
- Comparer résultats entre moteurs.
- Documenter les dorks ayant produit résultats utiles dans le journal d'enquête.
- Captures Hunchly systématiques.

**Limites éthiques et légales.**

- Dorks de recherche de credentials = à limiter à son propre périmètre. Utiliser un secret trouvé est un délit, le conserver peut l'être.
- Une page indexée par erreur n'est pas forcément libre : si vous **comprenez** qu'elle devait être protégée, y rester est un maintien frauduleux (affaire Bluetouff).
- Respect CGU des moteurs (généralement larges pour recherche).

**Ressources.**

- **GHDB** (Google Hacking Database, exploit-db.com) : catalogue communautaire.
- **OSINT Combine Cheat Sheets** : références par sujet.
- **Awesome OSINT** (GitHub) : compilation.

-----
