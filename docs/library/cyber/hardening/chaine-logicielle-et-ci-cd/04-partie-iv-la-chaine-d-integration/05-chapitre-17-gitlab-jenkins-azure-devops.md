---
title: Chapitre 17 — GitLab, Jenkins, Azure DevOps
source: Cyber/05 Hardening/Applications/Chaîne logicielle et CI-CD.md
note: Chaîne logicielle et CI-CD
up:
- - Chaîne logicielle et CI-CD
  - ../index.md
- - Partie IV — La chaîne d'intégration
  - index.md
---

Les mêmes questions se posent partout. Les réglages changent de nom.

| Question | GitLab CI | Jenkins | Azure DevOps |
|---|---|---|---|
| Un inconnu peut-il déclencher ? | Pipelines des copies externes, à approuver | Extension de construction des propositions | Validation des propositions externes |
| Les secrets sont-ils exposés ? | Variables **protégées** et masquées | Identifiants par dossier | Groupes de variables, coffre |
| Peut-on fédérer l'identité ? | `id_tokens` | Extension OIDC | Connexion de service fédérée |
| Les modules sont-ils figés ? | `include` avec empreinte | Bibliothèques partagées avec version | Modèles d'un dépôt figé |
| Qui approuve la production ? | Environnements protégés | Étape `input` avec droits | Approbations et contrôles |

Chez **GitLab**, une variable non « protégée » est lisible depuis n'importe quelle branche, donc par toute personne autorisée à en créer une. C'est le réglage à vérifier en premier.

**Jenkins** demande une vigilance particulière. Il est ancien, extensible, souvent installé une fois et oublié. Son contrôleur détient tous les secrets, et des failles graves de ce serveur ont été exploitées massivement. On n'exécute aucune tâche sur le contrôleur, on le place derrière un réseau d'administration, on réduit le nombre d'extensions, on le met à jour chaque mois. Une installation Jenkins accessible depuis Internet est une urgence, quel que soit le jour.

Quel que soit l'outil, on vérifie les trois mêmes propriétés : le code inconnu n'approche pas les secrets ; ce qui publie n'installe rien ; chaque droit a une durée.

---
