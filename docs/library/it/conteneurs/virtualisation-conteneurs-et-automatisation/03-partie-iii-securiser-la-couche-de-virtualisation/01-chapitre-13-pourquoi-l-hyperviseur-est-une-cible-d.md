---
title: Chapitre 13 — Pourquoi l'hyperviseur est une cible de choix
source: IT/08 Conteneurs & automatisation/Virtualisation/Virtualisation, conteneurs et automatisation.md
note: Virtualisation, conteneurs et automatisation
up:
- - Virtualisation, conteneurs et automatisation
  - ../index.md
- - Partie III — Sécuriser la couche de virtualisation
  - index.md
---

## 13.1 Un seul coup pour tout prendre

Mettez-vous à la place d'un groupe de rançongiciel. Il a pénétré dans une entreprise de six cents personnes. Il peut chiffrer cent vingt serveurs un par un, en affrontant l'antivirus de chacun. Il peut aussi se connecter à trois hyperviseurs, éteindre toutes les machines et chiffrer leurs disques en une seule commande.

Le calcul est vite fait, et les chiffres le montrent. La société Huntress a vu la part de ses dossiers où le chiffrement passait par l'hyperviseur bondir d'environ 3 % au premier semestre 2025 à 25 % au second[^c13-huntress]. Il s'agit des clients d'un seul fournisseur, et non d'une statistique mondiale, mais la tendance est nette. Le groupe Akira y tient une grande place.

Trois raisons rendent cette cible si commode. L'hyperviseur *concentre* tout. Il *échappe* à la surveillance, car on n'y installe généralement pas l'outil de détection qui protège les serveurs Windows et Linux. Et il est *négligé* : beaucoup d'équipes repoussent ses mises à jour, par crainte d'interrompre la production.

## 13.2 Les chemins d'attaque réels

L'imagination se porte vers l'évasion spectaculaire, où un programme s'échappe de sa VM. Elle existe, mais elle est rare. Dans la plupart des cas, l'attaquant entre par la porte, avec une clé.

**Les identifiants.** Le groupe UNC3944, aussi appelé Scattered Spider, téléphone au support informatique en se faisant passer pour un employé et obtient la réinitialisation d'un mot de passe. Il recommence avec un compte d'administrateur, atteint le serveur de gestion vSphere, puis les hôtes. D'après Google, l'ensemble peut tenir en quelques heures[^c13-unc3944]. Aucune faille n'est nécessaire.

**L'interface exposée.** Un serveur de gestion ou un hôte directement accessible depuis Internet reste, année après année, une découverte banale. Une faille publiée le mardi est exploitée le jeudi.

**Le matériel de gestion.** La carte d'administration à distance d'un serveur permet de monter un disque, de redémarrer et de prendre la console. Avec son mot de passe d'usine, elle vaut un accès physique.

**L'évasion.** En mars 2025, Broadcom a corrigé trois failles déjà exploitées qui, combinées, permettaient à un administrateur d'une VM de prendre le contrôle de l'hôte[^c13-escape]. L'une d'elles a ensuite servi dans des attaques par rançongiciel. Le cas est rare, mais il interdit de considérer la cloison comme infranchissable.

```mermaid
flowchart TB
  A["Appel au support<br/>ou hameçonnage"] --> B["Compte d'administrateur<br/>de l'annuaire"]
  B --> C["Serveur de gestion<br/>de la virtualisation"]
  E["Faille sur une interface exposée"] --> C
  C --> D["Hôtes"]
  F["Évasion depuis une VM<br/>rare"] --> D
  C --> G["Copie du disque<br/>d'un contrôleur de domaine"]
  D --> H["Arrêt et chiffrement<br/>de toutes les VM"]
  C --> I["Suppression<br/>des sauvegardes"]
```


## 13.3 Le vol silencieux

Le chiffrement fait du bruit. L'espionnage, non. Puisqu'une machine est un fichier, un attaquant peut *cloner* un contrôleur de domaine, emporter la copie et en extraire tranquillement tous les mots de passe chiffrés de l'entreprise. Le contrôleur d'origine n'a rien vu : il n'a pas été touché.

Ce scénario n'est pas théorique. Un rapport publié en décembre 2025 par la CISA, la NSA et le centre canadien pour la cybersécurité décrit une porte dérobée, BRICKSTORM, installée sur des serveurs vCenter. Les intrus volaient des instantanés clonés pour en extraire des identifiants, et créaient des VM cachées. Dans un cas, ils sont restés présents d'avril 2024 à septembre 2025[^c13-brickstorm].

Il en découle une règle de classement. *La plateforme de virtualisation est aussi sensible que la machine la plus sensible qu'elle héberge.* Si elle porte vos contrôleurs de domaine, son administrateur est de fait un administrateur du domaine, et elle appartient au même niveau de protection.

> **À retenir.** L'attaquant n'a pas besoin de sortir d'une VM. Il lui suffit d'obtenir le compte de celui qui les administre toutes.

[^c13-huntress]: Huntress, *Hardening the Hypervisor: Practical Defenses Against Ransomware Targeting ESXi*, décembre 2025. https://www.huntress.com/blog/hypervisor-defenses-against-ransomware-targeting-esxi
[^c13-unc3944]: Google Threat Intelligence, *Defending vSphere from UNC3944*, juillet 2025. https://cloud.google.com/blog/topics/threat-intelligence/defending-vsphere-from-unc3944/
[^c13-escape]: The Register, *VMware splats guest-to-hypervisor escape bugs already exploited in wild*, mars 2025. https://www.theregister.com/2025/03/04/vmware_plugs_three_hypervisorhijack_holes/
[^c13-brickstorm]: CISA, NSA et Centre canadien pour la cybersécurité, *BRICKSTORM Backdoor*, décembre 2025. https://media.defense.gov/2025/Dec/04/2003834878/-1/-1/0/malware-analysis-report-brickstorm-backdoor.PDF
