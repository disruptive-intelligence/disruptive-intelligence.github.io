---
title: Partie V — Chercher ailleurs que dans la mémoire
source: Cyber/07 Vulnérabilités & MCS/Connaître & prioriser/Recherche de vulnérabilités.md
note: Recherche de vulnérabilités
up:
- - Recherche de vulnérabilités
  - index.md
---

## Chapitre 14 — Les failles de logique

### 14.1 Le programme obéit

Un site de réservation calcule le prix dans le navigateur et le serveur l'accepte. Un bon de réduction s'applique deux fois si l'on clique vite. Un lien de réinitialisation fonctionne pour un autre compte. Rien ne plante. Le code est propre, et l'erreur est dans l'**idée**.

### 14.2 La méthode

On écrit d'abord les **règles** de l'application en phrases : « un client ne voit que ses factures », « une commande payée ne change plus de montant », « seul un responsable approuve un remboursement ». On essaie ensuite de violer chacune.

Quelques transformations suffisent à trouver beaucoup de choses :

- changer un **identifiant** dans la requête ;
- sauter une **étape**, ou la rejouer ;
- envoyer deux requêtes **en même temps** ;
- utiliser une valeur **négative**, nulle, énorme, absente ;
- appeler avec un compte ordinaire une fonction d'administrateur ;
- changer d'organisation, de langue, de version d'interface.

### 14.3 La matrice des droits

Pour les autorisations, un tableau vaut mieux que l'intuition. En lignes, les actions. En colonnes, les rôles, plus « non connecté » et « client d'une autre organisation ». On remplit ce qui **devrait** se passer, puis on teste chaque case automatiquement. La dernière colonne est celle que l'on oublie, et celle où l'on trouve.

---


## Chapitre 15 — Lire sans le code source

### 15.1 Comparer deux versions

Un éditeur publie un correctif sans explication. En comparant le programme avant et après, on voit quelle fonction a changé, et l'on comprend la faille. Cette comparaison de correctifs (*patch diffing*) sert aux défenseurs à évaluer l'urgence et à écrire une détection. Elle sert aussi aux attaquants, et elle est de plus en plus rapide. **Un correctif publié est une annonce.** Le délai de déploiement se compte à partir de ce jour-là.

### 15.2 Ouvrir un micrologiciel

Un équipement connecté contient souvent un petit Linux, des programmes anciens et des mots de passe d'usine. On extrait son contenu, on liste les composants et leurs versions, on cherche les services exposés et les secrets écrits en dur. Avant toute rétro-ingénierie fine, cette simple inspection donne beaucoup.

### 15.3 Décompiler

Des outils comme Ghidra reconstituent un code lisible à partir du programme compilé. Les noms ont disparu, et l'on progresse en renommant ce que l'on comprend, à partir des textes affichés et des fonctions connues. Les modèles d'IA aident à proposer des noms et à résumer une fonction. On vérifie ce qu'ils avancent : un nom plausible et faux égare pendant des heures.

---
