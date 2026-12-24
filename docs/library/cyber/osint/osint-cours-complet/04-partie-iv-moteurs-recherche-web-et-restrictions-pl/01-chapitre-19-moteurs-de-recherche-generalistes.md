---
title: Chapitre 19 — Moteurs de recherche généralistes
source: Cyber/02 OSINT/Méthode & enquête/OSINT — cours complet.md
note: OSINT — cours complet
up:
- - OSINT — cours complet
  - ../index.md
- - PARTIE IV — Moteurs, recherche web et restrictions plateformes
  - index.md
---

## 19.1 Pourquoi Google ne suffit pas

Google reste le premier réflexe, mais il rend de moins en moins de choses. Ce qui a changé, avec ses effets sur votre méthode :

- **`cache:` n'existe plus** (retiré en 2024) : passez par la Wayback Machine.
- **`+` n'existe plus** : mettez le mot exact entre guillemets.
- **`&num=100` est ignoré** depuis septembre 2025 : dix résultats par page, donc paginez.[^num100]
- **JavaScript obligatoire** depuis janvier 2025 : les vieux scripts qui lisaient la page brute ne marchent plus.
- **Les résumés générés par IA** occupent le haut de page et peuvent se tromper de personne : descendez toujours jusqu'aux liens. Le filtre « Web » (`&udm=14` dans l'adresse) les masque.

Les opérateurs `site:`, `intitle:`, `inurl:`, `filetype:`, `before:` et `after:` fonctionnent toujours, mais Google n'en garantit pas l'exhaustivité.

La règle 2026 : **multi-moteurs systématique**. Toute recherche significative doit être conduite sur au moins 2-3 moteurs complémentaires.

## 19.2 Google : usage raisonné

Malgré sa dégradation, Google reste utile pour :

- Recherches en anglais et langues majeures.
- Indexation rapide de contenus récents.
- Recherche de fichiers (`filetype:`).
- Recherche site-spécifique (`site:`).
- Image search (Google Lens reste compétitif).

**Recommandations.**

- Naviguer **déconnecté** d'un compte Google personnel (profil dédié ou navigation privée).
- Comparer les résultats depuis deux profils : le lieu, la langue et l'historique récent influencent le classement, même déconnecté.
- Utiliser Google avec VPN pour éviter biais géographique.
- Paginer jusqu'au bout et relancer la recherche avec les résultats omis.

## 19.3 Bing : alternative crédible

**Bing** (Microsoft) a un index distinct de Google, ce qui est son principal intérêt. Il partage la plupart des opérateurs (`site:`, `filetype:`, `intitle:`) et en propose quelques-uns en propre, comme `contains:` (pages qui contiennent un lien vers un type de fichier) et `ip:`.

**Avantages OSINT.**

- Indexation parfois différente de Google (sites manqués par Google peuvent apparaître).
- Image search compétitif (Bing Visual Search).
- Reverse image search dédié.
- Plus d'API : Microsoft a retiré les API de recherche Bing le 11 août 2025.[^bingapi] Les outils qui en dépendaient ont perdu ce moteur ou sont passés à Brave.

## 19.4 Yandex : irremplaçable

**Yandex** (russe) est l'un des outils les plus précieux de l'OSINT contemporain, **pour deux raisons** distinctes :

**Reverse image search supérieur.** Yandex Images reste très fort sur les visages et les scènes, quand Google Lens reconnaît mieux les objets, les textes et les lieux touristiques. Il indexe différemment et identifie des sources que Google et TinEye manquent.

**Contenus russophones et CEI.** Pour toute investigation touchant la Russie, l'Ukraine, la Biélorussie, l'Asie centrale, Yandex est incontournable.

**Précaution.** Yandex est un service russe : l'image et la requête partent sur des serveurs soumis au droit russe. Un VPN cache votre adresse, **pas** le contenu de la recherche. N'y envoyez jamais le visage d'une source, d'une victime ou d'une cible sensible.

## 19.5 Baidu : la Chine

**Baidu** est le moteur dominant en Chine. Indispensable pour :

- Recherches sur le web chinois (sites .cn, blogs domestiques).
- Recherche d'entités chinoises (sociétés, personnes, événements).
- Comprendre la version « domestique » d'un sujet international.

**Précautions.**

- Censure massive sur sujets politiques sensibles.
- Vos requêtes peuvent être loguées par les autorités chinoises.
- Interface en mandarin (utiliser DeepL ou Google Translate).
- Préférer accès via VPN japonais/coréen pour cohérence linguistique.

## 19.6 DuckDuckGo, Brave Search, Mojeek, Marginalia

Moteurs alternatifs orientés privacy ou indexation indépendante.

**DuckDuckGo.** Pas de profilage, résultats issus surtout de Bing. Il ne compte donc pas comme un troisième moteur indépendant : si Bing n'a rien, DuckDuckGo n'aura rien non plus.

**Brave Search.** Index indépendant (depuis 2023), avec une API devenue payante à l'usage en février 2026.

**Mojeek.** Index totalement indépendant (UK). Petit mais authentique — pas une syndication. Utile pour découvrir des sites non bien indexés par les majors.

**Marginalia.** Moteur expérimental pour le « web non-commercial » (blogs, wikis, sites personnels). Excellent pour échapper au SEO industriel.

## 19.7 Recherche multilingue

Toute investigation internationale doit considérer les langues locales.

**Stratégies.**

- Traduire les requêtes dans la langue de la juridiction (DeepL, Google Translate).
- Utiliser le moteur local (Yandex pour russe, Baidu pour chinois, Naver pour coréen, Yahoo Japan pour japonais).
- Indexation par caractères natifs (penser à utiliser cyrillique, arabe, japonais en script natif quand pertinent).
- Translittération inversée pour noms propres (un même nom russe peut s'écrire de plusieurs manières en latin).

**Outils.**

- **Google Translate** : large couverture, qualité moyenne.
- **DeepL** : qualité supérieure pour langues européennes.
- **OpenAI/Claude/Gemini** : pour traductions contextuelles.
- **ChatGPT/Claude pour translittération** : noms russes, chinois, arabes.

## 19.8 Synthèse — choisir son moteur

| Contexte | Moteur(s) recommandé(s) |
|---|---|
| Recherche générale anglais/français | Google + Bing + Brave ou Mojeek (index distincts) |
| Reverse image search | Google Lens + Yandex (hors sujets sensibles) + TinEye |
| Contenu russe / CEI | Yandex + recherche cyrillique |
| Contenu chinois | Baidu + traduction |
| Échapper au SEO commercial | Marginalia + Mojeek |
| Privacy-friendly | DuckDuckGo + Brave Search |
| Académique | Google Scholar + Semantic Scholar + Connected Papers |
| Documents PDF | Google `filetype:pdf` + Bing `filetype:pdf` |

[^num100]: Search Engine Land, [Google num=100 impact data](https://searchengineland.com/google-num100-impact-data-462231), 2025.
[^bingapi]: Microsoft, [Bing Search API retirement](https://learn.microsoft.com/en-us/lifecycle/announcements/bing-search-api-retirement).

-----
