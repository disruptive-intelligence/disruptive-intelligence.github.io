---
title: Chapitre 16 — Supply chain security
source: Cyber/05 Hardening/Applications/Sécurité applicative (AppSec).md
note: Sécurité applicative (AppSec)
up:
- - Sécurité applicative (AppSec)
  - ../index.md
- - Partie IV — Supply chain, IA et sécurité cloud-native
  - index.md
---

*Le code de l'application n'est qu'une fraction de ce qui s'exécute — le reste vient de dépendances tierces, de registres publics, et de pipelines de build.*

Les attaques : **dependency confusion** (un package malveillant avec le même nom qu'un package interne est publié sur le registre public → le package manager installe la version publique — cas Microsoft 2021), **typosquatting** (lodash vs l0dash, requests vs requsets — un caractère de différence, le package est malveillant), **compromission de maintainers** (un maintainer d'un package populaire est compromis — event-stream 2018 : un nouveau maintainer ajoute un vol de clés crypto ; ua-parser-js 2021 : crypto-miner injecté), **compromission du build/CI** (le pipeline est compromis pour injecter du code dans les artefacts — SolarWinds 2020 : le build server injecte une backdoor dans l'update Orion, Codecov 2021 : le bash uploader est compromis pour exfiltrer les variables CI), et **compromission de la source** (backdoor insérée directement dans le code source — XZ Utils 2024 : un contributeur malveillant ajoute une backdoor dans une librairie de compression utilisée par OpenSSH, après 2 ans de contributions légitimes pour gagner la confiance).

Les défenses : **lockfiles** (package-lock.json, uv.lock — figer les versions exactes et les empreintes), **pinning** (une version exacte rend l'installation prévisible, mais ne prouve pas qu'elle est sans faille), **registres privés** (Artifactory, Verdaccio — les noms internes doivent être réservés au registre interne ; consulter simplement ce registre « d'abord » ne suffit pas contre la dependency confusion), **SCA en continu** (Snyk, Dependabot, pip-audit — scan + alertes CVE), **SBOM** (Software Bill of Materials — inventaire complet — CycloneDX, SPDX), **signature et vérification** (Sigstore/cosign — vérifier l'intégrité et la provenance des artefacts), et **audit des maintainers critiques** (pour les dépendances critiques : qui maintient le package ? combien de contributeurs actifs ? quel historique de changements récents ?).

## Une signature valide ne dit pas que le code est bon

Imaginez un colis parfaitement fermé, envoyé par la bonne usine. Si quelqu'un a glissé un objet dangereux pendant la fabrication, l'étiquette reste authentique. Une signature logicielle montre l'origine et l'absence de changement après cette étape. Elle ne garantit pas que la fabrication était saine.

L'année 2026 l'a montré. Lors de la campagne Mini Shai-Hulud, des paquets malveillants ont été publiés avec des preuves d'origine valides, car les attaquants avaient abusé du processus de publication lui-même.[^npm26] Il faut donc protéger la personne qui publie, le programme qui construit, son cache et ses droits, en plus du paquet final.

## Garder un peu de temps entre publication et installation

Beaucoup de paquets piégés sont repérés rapidement. Attendre quelques jours avant une mise à jour ordinaire laisse le temps à d'autres de découvrir le problème. Une correction urgente suit une route séparée : lecture de l'annonce, essai, puis validation. Attendre automatiquement une semaine face à une faille déjà exploitée serait une mauvaise réponse.

Quand un paquet est compromis, le numéro de version seul ne suffit pas. Cherchez où il a été installé, y compris sur les ordinateurs des développeurs et dans les outils de construction. Un script lancé à l'installation peut voler une clé, même si l'application finale n'utilise jamais ce paquet. Les clés exposées à ce moment-là doivent être remplacées.

> **🎯 SecureHealth — supply chain :** une dépendance Python (parser XML) est compromise via un maintainer qui a cédé les droits. Le pipeline SCA (pip-audit) détecte la CVE 48h après publication. Le lockfile a empêché la mise à jour automatique. L'équipe remplace la dépendance. Cas complet au Ch.31.

[^npm26]: Unit 42, [The npm Threat Landscape](https://unit42.paloaltonetworks.com/monitoring-npm-supply-chain-attacks/), mise à jour du 15 juillet 2026.

---
