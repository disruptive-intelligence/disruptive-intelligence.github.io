---
title: Chapitre 10 — Les noms trompeurs
source: Cyber/05 Hardening/Applications/Chaîne logicielle et CI-CD.md
note: Chaîne logicielle et CI-CD
up:
- - Chaîne logicielle et CI-CD
  - ../index.md
- - Partie III — Les dépendances
  - index.md
---

## 10.1 La faute de frappe

Un attaquant publie `reqeusts` et attend que quelqu'un se trompe. Cette technique, le *typosquattage*, est la plus ancienne et la moins efficace. Les registres la combattent assez bien. Elle réapparaît sous des formes plus fines : un nom avec ou sans tiret, un nom plausible pour une extension d'un outil connu, un domaine presque identique. Le programme inséré dans Trivy envoyait ses données vers un domaine où deux lettres du nom de l'éditeur étaient inversées.

## 10.2 La confusion de dépendances

En 2021, le chercheur Alex Birsan a montré qu'il pouvait entrer chez des dizaines de grandes entreprises sans rien forcer. Elles utilisaient des paquets **internes**, rangés dans un registre privé, dont les noms apparaissaient dans des fichiers publics. Il a publié des paquets du même nom sur le registre public, avec un numéro de version plus élevé. Les outils, interrogeant les deux registres, ont pris le plus récent : le sien.

Trois mesures ferment cette porte :

- **réserver son espace de noms** : tous les paquets internes portent un préfixe, comme `@cadence/`, que l'on possède aussi sur le registre public ;
- **lier un préfixe à un registre** : ce qui commence par `@cadence/` ne se cherche que dans le registre interne ;
- **n'interroger qu'un seul registre**, un miroir interne qui applique ses propres règles.

```ini
# .npmrc du projet : l'espace @cadence ne vient que du registre interne,
# et tout le reste passe par le miroir
registry=https://paquets.cadence.example/npm-public/
@cadence:registry=https://paquets.cadence.example/npm-interne/
```


Avec Python, l'option `--extra-index-url` de pip recrée exactement la situation dangereuse, puisqu'elle ajoute un registre au lieu de le remplacer. On lui préfère `--index-url`, pointée sur un miroir unique, ou les index explicites d'uv.

## 10.3 Le nom abandonné

Un compte supprimé, un domaine expiré ou un espace de stockage effacé peut être réenregistré par un autre. Les liens qui y menaient continuent de fonctionner, vers un nouveau propriétaire. On cherche régulièrement, dans ses fichiers de construction, les adresses externes directes, et l'on héberge soi-même ce qui est essentiel.

---
