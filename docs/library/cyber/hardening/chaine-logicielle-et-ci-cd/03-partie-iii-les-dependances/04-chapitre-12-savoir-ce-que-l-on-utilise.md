---
title: Chapitre 12 — Savoir ce que l'on utilise
source: Cyber/05 Hardening/Applications/Chaîne logicielle et CI-CD.md
note: Chaîne logicielle et CI-CD
up:
- - Chaîne logicielle et CI-CD
  - ../index.md
- - Partie III — Les dépendances
  - index.md
---

## 12.1 L'inventaire

Le **SBOM** est la liste des composants d'un logiciel. Son format, ses usages et son compagnon VEX sont expliqués dans [Vulnerability management & intelligence](../../../vulnerabilites/vulnerability-management-intelligence/index.md). On retient ici ce qui compte pour une chaîne.

Il se produit **pendant la construction**, à partir de ce qui a réellement été assemblé. Un inventaire tiré du seul fichier de déclaration oublie les bibliothèques copiées à la main, les composants du système dans l'image et les binaires téléchargés.

Il se range avec l'artefact, sous la même empreinte, et l'ensemble s'interroge. Une collection de fichiers que personne ne sait fouiller ne sert à rien. La question à poser à son installation est toujours la même : « Quels produits, dans quelles versions, déployés où, contiennent tel paquet entre telle et telle version ? » On chronomètre la réponse.

## 12.2 Ce qu'il ne dit pas

L'inventaire énumère des composants. Il ne dit rien sur les outils de construction, qui n'apparaissent pas dans le résultat : le compilateur, les modules d'automatisation, le scanner. SolarWinds, Codecov et Trivy se trouvaient dans cette zone aveugle. On tient donc une **seconde liste**, celle de tout ce qui s'exécute dans la chaîne, avec les droits dont chaque outil dispose.

## 12.3 Supprimer

La dépendance la plus sûre est celle que l'on n'a plus. Une fois par trimestre, un outil d'analyse signale les bibliothèques déclarées et jamais utilisées. On les retire. On remplace par trois lignes de code les paquets qui n'en contiennent que cinq. Pour les images de conteneurs, on part d'une base minimale : moins de composants, moins de failles, moins de mises à jour, et aucun interpréteur de commandes offert à l'intrus.

---
