---
title: Chapitre 11 — Choisir le bon moment pour mettre à jour
source: Cyber/05 Hardening/Applications/Chaîne logicielle et CI-CD.md
note: Chaîne logicielle et CI-CD
up:
- - Chaîne logicielle et CI-CD
  - ../index.md
- - Partie III — Les dépendances
  - index.md
---

## 11.1 Un dilemme réel

Mettre à jour trop vite expose aux paquets piégés. Mettre à jour trop lentement expose aux failles connues. Les deux risques existent, et une politique unique gère mal l'un ou l'autre.

La plupart des paquets malveillants sont repérés en quelques heures. Ceux de TanStack l'ont été en une vingtaine de minutes, et retirés du registre en moins de cinq heures. Attendre **quelques jours** avant d'adopter une version ordinaire élimine donc l'essentiel de ce risque, pour un coût très faible.

## 11.2 Deux voies

| Situation | Délai | Contrôle |
|---|---|---|
| Mise à jour ordinaire | Trois à sept jours après publication | Tests automatiques, relecture légère, par lots |
| Correction d'une faille exploitée | Aucun | Relecture humaine du contenu, puis déploiement rapide |
| Nouvelle dépendance | Le temps d'une évaluation | Questions du chapitre 8 |
| Changement de responsable ou de mode de publication | Suspendre | Comprendre avant d'accepter |

La deuxième ligne est importante. Un délai imposé sans exception retiendrait un correctif urgent pendant une semaine. On prévoit donc le contournement, et l'on en garde trace.

La quatrième exploite un signal peu connu. Un paquet publié jusque-là par une chaîne automatique, avec attestation, et qui paraît soudain sans elle a changé de mode de publication. C'était le cas des versions piégées d'Axios, dont la publication ne portait plus le lien habituel avec la chaîne du projet. Le réglage `trustPolicy: no-downgrade` de pnpm bloque cette situation.

## 11.3 Un miroir à soi

Le meilleur endroit pour appliquer ces règles est un **registre interne** qui sert d'intermédiaire. Tous les postes et toutes les chaînes ne parlent qu'à lui. Il conserve une copie de chaque paquet déjà utilisé, applique un délai d'âge, bloque les paquets signalés et garde un journal : qui a installé quoi, et quand.

Ce journal répond à la question qui a coûté quatre heures à Nour. Il survit aussi à la disparition d'un paquet. Artifactory, Nexus et d'autres produits remplissent ce rôle, et les plateformes commencent à l'offrir : GitHub propose, en préversion publique, un pare-feu de paquets qui filtre npm et, depuis décembre 2026, PyPI, selon l'âge, les alertes et la perte d'attestation.[^pare-feu]

> **Fil rouge, épisode 3**
>
> Nour installe un miroir interne et bloque tout accès direct aux registres depuis la chaîne. Le premier jour, onze projets échouent. Neuf utilisaient un second registre déclaré « provisoirement » en 2022. Un autre télécharge à chaque construction un exécutable depuis la page personnelle d'un universitaire hongrois. Le dernier, personne ne sait ce qu'il fait. On l'éteint. Personne n'appelle.

[^pare-feu]: GitHub, [*Package firewall now supports Python packages*](https://github.blog/changelog/2026-12-14-package-firewall-now-supports-pypi-packages/), 14 décembre 2026.

---
