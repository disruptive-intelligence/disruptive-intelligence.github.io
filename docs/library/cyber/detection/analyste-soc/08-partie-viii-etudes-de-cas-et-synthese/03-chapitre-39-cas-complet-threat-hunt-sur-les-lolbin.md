---
title: 'Chapitre 39 — Cas complet : threat hunt sur les LOLBins'
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - Partie VIII — Études de cas et synthèse
  - index.md
---

Trois mois après FALCONWATCH, le SOC de CyberShield mène une chasse chez Norexia. Personne n'a signalé quoi que ce soit ; c'est justement pour cela qu'on la fait.

**L'hypothèse** est écrite en premier : « si un attaquant est encore présent, ou si un nouveau a pénétré, il utilise probablement des outils légitimes de Windows pour rester discret ».

**Ce qui la confirmerait.** Un de ces outils lancé avec une adresse web, un chemin inhabituel ou un parent anormal, sur un poste qui n'est pas celui d'un administrateur. La seconde phrase est aussi importante que la première : elle fixe d'avance ce que l'on considérera comme une découverte, et évite de s'enthousiasmer pour n'importe quoi à la troisième heure.

La recherche applique ensuite le *stacking* du chapitre 31 aux usages de `certutil`, `mshta`, `bitsadmin`, `regsvr32` et `rundll32` sur les 30 derniers jours :

| Étape | Résultat |
|---|---|
| **Données** | Sysmon présent sur 96 % des postes, 30 jours disponibles |
| **Requête large** | 41 200 exécutions |
| **Après regroupement** | 63 lignes de commande distinctes |
| **Après retrait du connu** | 6 à examiner |
| **Verdicts** | 5 `certutil` d'un outil de certificats interne ; 1 `mshta` qui ouvre un script sur un partage |

De 41 200 lignes à 6, sans aucun outil particulier : simplement en regroupant les commandes identiques, puis en retirant celles que l'on sait expliquer. Les cinq `certutil` proviennent d'un outil interne de gestion des certificats. Reste le dernier.

**Le cas `mshta`.** Un poste d'ingénierie lance un fichier `.hta` depuis un partage. L'appel au service concerné révèle un script de maintenance ancien, légitime, mais **modifiable par tous**. N'importe qui pouvait y placer du code. Ce n'était pas une attaque, c'est un vrai positif bénin. Mais c'était une porte ouverte, que personne n'avait vue parce que personne ne l'avait cherchée.

**Conclusion écrite.** Pas de compromission trouvée sur 96 % du parc et 30 jours. Les 4 % sans Sysmon ne sont pas couverts.

La chasse n'a donc trouvé aucun attaquant. Elle a pourtant produit quatre résultats concrets :

- un script dangereux remplacé, un partage corrigé ;
- cinq exceptions étroites et datées ;
- une règle nouvelle sur `mshta` ;
- un ticket pour les postes sans Sysmon.

Voilà pourquoi une chasse « sans résultat » garde toute sa valeur, à condition d'avoir été menée avec méthode et écrite avec honnêteté.

---
