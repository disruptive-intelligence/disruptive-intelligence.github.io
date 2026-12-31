---
title: Chapitre 9 — Pourquoi l'hyperviseur
source: Cyber/08 Gouvernance & résilience/Résilience/Résilience au rançongiciel.md
note: Résilience au rançongiciel
up:
- - Résilience au rançongiciel
  - ../index.md
- - Partie III — Protéger les hyperviseurs
  - index.md
---

La virtualisation a rendu un immense service à l'informatique : trente serveurs dans une seule machine, déplacés d'un clic, copiés en une minute. Elle a aussi créé un endroit d'où l'on peut tout éteindre.

## 9.1 Trois objets à ne pas confondre

L'**hyperviseur**, ou hôte, est le logiciel installé sur le serveur physique. Il partage le processeur et la mémoire entre des machines virtuelles. ESXi chez VMware, Hyper-V chez Microsoft, KVM dans le monde Linux, AHV chez Nutanix.

La **console de gestion** pilote l'ensemble des hôtes : vCenter pour VMware, System Center ou le gestionnaire de cluster pour Hyper-V, Prism pour Nutanix, l'interface web pour Proxmox. Elle ordonne, les hôtes exécutent.

Le **stockage** contient les disques des machines virtuelles, qui sont de simples fichiers : `.vmdk` chez VMware, `.vhdx` chez Microsoft. Un serveur entier tient dans un ou deux fichiers. Les chiffrer revient à chiffrer le serveur, sans jamais y entrer.

## 9.2 Ce que l'antivirus ne voit pas

Les outils de détection vivent **dans** les machines virtuelles. L'agent installé sur un serveur Windows surveille ses processus et ses fichiers. Si l'attaquant éteint ce serveur depuis l'hyperviseur puis chiffre son disque, l'agent n'assiste à rien : il est éteint.

L'hôte lui-même n'accueille généralement pas d'agent de ce type. Il tourne avec un système réduit, que l'éditeur ne souhaite pas voir modifié, et ses journaux restent locaux, donc effaçables. On obtient ce paradoxe : la machine la plus puissante du parc est aussi la moins surveillée.

## 9.3 Le vol de l'annuaire par le dessous

Le chiffrement n'est pas le seul usage. Mandiant décrit une manœuvre devenue classique du groupe UNC3944, que la presse nomme Scattered Spider.[^unc] L'attaquant repère dans la console un contrôleur de domaine virtuel et l'éteint. Il détache son disque et le branche sur une vieille machine virtuelle oubliée. De là, il copie la base de l'annuaire, avec les empreintes de tous les mots de passe. Il remet tout en place et rallume. Quelques minutes d'interruption, et aucun outil de sécurité n'a rien enregistré à l'intérieur de Windows.

L'avis conjoint sur Akira rapporte la même technique.[^akira9] Une conséquence s'impose, et elle a mis du temps à être admise : **quiconque administre l'hyperviseur administre l'annuaire**. Si un contrôleur de domaine est virtuel, l'hyperviseur qui le porte appartient au niveau de confiance le plus élevé, celui que Microsoft et l'ANSSI appellent le *Tier 0*.

## 9.4 Une fréquence de correction inconfortable

Les consoles de virtualisation figurent parmi les logiciels les plus attaqués. Entre août et décembre 2026, le catalogue américain des vulnérabilités exploitées a reçu quatre failles de vCenter et une d'ESX, dont une associée à des rançongiciels.[^kev]

| Faille | Produit | Ajout au catalogue | Usage par des rançongiciels |
|---|---|---|---|
| CVE-2026-59310 | vCenter, traversée de chemin | 18 août 2026 | Connu |
| CVE-2026-41709 | ESX, journalisation insuffisante | 28 octobre 2026 | Inconnu |
| CVE-2026-123890 | vCenter, contournement de l'authentification | 20 novembre 2026 | Inconnu |
| CVE-2026-123903 | vCenter, authentification défaillante | 15 décembre 2026 | Inconnu |
| CVE-2026-149566 | vCenter, injection de commande | 30 décembre 2026 | Inconnu |

La deuxième mérite un mot, car sa note de gravité est très basse. Elle permet d'exécuter des commandes sans laisser de trace dans les journaux. Prise isolément, elle ne donne aucun accès. Entre les mains de quelqu'un qui est déjà entré, elle supprime le seul témoin.

Beaucoup d'équipes repoussent les mises à jour des hyperviseurs par crainte de l'interruption. Or c'est justement l'un des bénéfices de la virtualisation : on déplace les machines, on met à jour l'hôte vide, on les ramène. Si l'on ne sait pas vider un hôte en pleine journée, le problème est une réserve de capacité insuffisante, et il se traitera mal le jour d'une panne.

[^unc]: Google Threat Intelligence Group, [*From Help Desk to Hypervisor: Defending Your VMware vSphere Estate from UNC3944*](https://cloud.google.com/blog/topics/threat-intelligence/defending-vsphere-from-unc3944/), juillet 2025.
[^akira9]: CISA et partenaires, [avis AA24-109A](https://www.cisa.gov/news-events/cybersecurity-advisories/aa24-109a).
[^kev]: CISA, [*Known Exploited Vulnerabilities Catalog*](https://www.cisa.gov/known-exploited-vulnerabilities-catalog), version du 30 décembre 2026.

---
