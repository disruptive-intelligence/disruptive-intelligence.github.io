---
title: Chapitre 24 — Un endroit propre pour reconstruire
source: Cyber/08 Gouvernance & résilience/Résilience/Résilience au rançongiciel.md
note: Résilience au rançongiciel
up:
- - Résilience au rançongiciel
  - ../index.md
- - Partie VI — L'endroit et la méthode
  - index.md
---

On ne reconstruit pas une maison dans la maison qui brûle. Pourtant, faute d'y avoir pensé, beaucoup d'équipes restaurent leurs serveurs sur le réseau où l'attaquant se trouve peut-être encore. Elles recommencent deux fois.

## 24.1 Trois zones

L'environnement de reprise, que les éditeurs appellent *clean room* ou *isolated recovery environment*, est un petit système d'information indépendant : son réseau, son annuaire, ses postes, ses hyperviseurs. Rien n'y est partagé avec la production, ni compte, ni outil, ni liaison permanente.

Google en décrit une organisation en trois temps, facile à retenir.[^ire] Les copies arrivent dans une zone d'entrée, à sens unique. Les machines restaurées démarrent dans une zone **jaune**, où elles ne se voient pas entre elles et où l'on n'accède que par la console. Une fois vérifiées, elles passent dans la zone **verte**, qui deviendra le nouveau système de production.

```mermaid
flowchart LR
    S["Sauvegardes<br/>hors d'atteinte"] -->|"sens unique"| E["Entrée<br/>empreintes, analyse"]
    E --> J["Zone jaune<br/>machines isolées<br/>entre elles"]
    J -->|"contrôle réussi"| V["Zone verte<br/>futur système<br/>de production"]
    J -->|"doute"| X["Reconstruire<br/>depuis zéro"]
    X --> V
    A["Postes neufs<br/>comptes neufs"] --> J & V
```


## 24.2 Avec quel matériel ?

La question est très concrète, et elle bloque plus de reprises que la technique. Les serveurs d'origine sont peut-être retenus comme preuves par les enquêteurs ou par l'assureur. Le délai de livraison d'un serveur se compte en semaines. La British Library l'a vécu : les données existaient, pas les machines.

Plusieurs réponses se combinent. On conserve les **anciens serveurs** lors d'un renouvellement, au lieu de les vendre : ils ne sont pas rapides, mais ils sont là. On signe avec un fournisseur un **contrat de prêt** assorti d'un délai. On prépare un **compte chez un hébergeur**, distinct de celui de production, où le palier vital peut démarrer. On identifie un **voisin**, filiale ou confrère, qui prêterait une baie et une salle.

Pour une première journée, on oublie facilement l'humble : une dizaine d'ordinateurs portables neufs, des clés USB, un commutateur, une connexion mobile, une imprimante. L'ANSSI inclut le matériel, les licences et l'accès Internet de secours dans sa liste de préparation.[^prep24]

## 24.3 Construire en juin ou en décembre

Un environnement de reprise permanent coûte cher. Un environnement **décrit** coûte peu : un schéma, une liste de matériel, des modèles de configuration, des images prêtes, et une répétition par an pour vérifier que l'ensemble se monte en une journée. C'est le bon choix pour la plupart des organisations de taille moyenne.

Dans tous les cas, on ne l'administre qu'avec des postes neufs. La tentation d'y brancher son ordinateur habituel, « juste pour copier un script », a ruiné plus d'une reconstruction.

[^ire]: Google Threat Intelligence Group, [*Isolated recovery environments: a critical layer in modern cyber resilience*](https://cloud.google.com/blog/topics/threat-intelligence/isolated-recovery-environments-modern-cyber-resilience/), 2025.
[^prep24]: ANSSI, [*Se préparer à la remédiation*](https://messervices.cyber.gouv.fr/documents-guides/preparation_remediation_fr-web.pdf), parties VI et IX.

---
