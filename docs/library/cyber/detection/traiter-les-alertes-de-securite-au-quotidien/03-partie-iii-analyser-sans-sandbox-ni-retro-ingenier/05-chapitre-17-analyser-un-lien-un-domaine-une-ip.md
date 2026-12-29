---
title: Chapitre 17 — Analyser un lien, un domaine, une IP
source: Cyber/06 Détection & réponse/Détection & SOC/Traiter les alertes de sécurité au quotidien.md
note: Traiter les alertes de sécurité au quotidien
up:
- - Traiter les alertes de sécurité au quotidien
  - ../index.md
- - Partie III — Analyser sans sandbox ni rétro-ingénierie
  - index.md
---

## Lire une adresse

```text
https://connexion.entreprise.example.verif-compte.example/login?u=…
        └────────── décor ─────────┘ └─ vrai domaine ───┘
```


Le **vrai domaine** est juste avant la première barre oblique : le nom et son extension. Tout ce qui le précède est au choix de l'attaquant.

| Piège | Exemple |
|---|---|
| Sous-domaine trompeur | `microsoft.com.verif[.]example` |
| Lettre voisine | `rnicrosoft` pour `microsoft` |
| Alphabet étranger | `xn--…` dans l'adresse réelle |
| Partie avant `@` | `https://banque.example@site[.]example` mène à `site` |
| Redirection légitime | Un moteur de recherche ou un outil d'e-mailing qui renvoie ailleurs |
| Hébergement connu | Formulaire en ligne, stockage cloud, constructeur de sites |

## Démasquer un lien réécrit

Les passerelles de messagerie réécrivent les liens. L'adresse d'origine est dans un paramètre encodé :

```powershell
[uri]::UnescapeDataString('https%3A%2F%2Fportail.example%2Fdoc%3Fid%3D12')
# https://portail.example/doc?id=12
```


## Enquêter sans visiter

| Question | Outil | Ce qu'on regarde |
|---|---|---|
| À quoi ressemble la page ? | urlscan.io, d'abord en **recherche** | Capture, redirections, domaine final |
| Est-elle connue ? | VirusTotal, URLhaus[^c17-urlhaus] | Verdicts, dates |
| Quel âge a le domaine ? | RDAP, par exemple ICANN Lookup[^c17-icann] | **Date de création** |
| Quels noms voisins ? | crt.sh[^c17-crtsh] | Certificats récents, sous-domaines |
| Vers quelle IP ? | `Resolve-DnsName` | Hébergeur, pays |
| Qui l'a visité ici ? | Proxy, DNS, EDR | **La question la plus importante** |

```powershell
Resolve-DnsName example.com
(Invoke-RestMethod https://rdap.org/domain/example.com).events | Select-Object eventAction, eventDate
```


La résolution DNS peut signaler l'enquête à un attaquant qui gère son propre serveur de noms. Pour une attaque ciblée, préférer les bases de résolution passive.

## Interpréter

| Constat | Poids |
|---|---|
| Domaine créé il y a **moins de 30 jours** | Fort |
| Page de connexion d'une marque sur un domaine sans rapport | Décisif |
| Plusieurs redirections, contrôle « êtes-vous humain ? » | Moyen à fort |
| Domaine ancien, site d'une petite entreprise, page dans un sous-dossier étrange | Site légitime **piraté** : bloquer l'URL plutôt que le domaine |
| IP d'un grand hébergeur ou d'un CDN | Neutre : ne pas bloquer l'IP |
| Page vide ou erreur 404 | **Neutre** : la page filtre peut-être les visiteurs |

[^c17-urlhaus]: abuse.ch, [URLhaus](https://urlhaus.abuse.ch/browse/)
[^c17-icann]: ICANN, [Registration data lookup tool](https://lookup.icann.org/en)
[^c17-crtsh]: Sectigo, [crt.sh](https://crt.sh/)
