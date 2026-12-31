---
title: Chapitre 10 — Couper le lien entre l'annuaire et les hôtes
source: Cyber/08 Gouvernance & résilience/Résilience/Résilience au rançongiciel.md
note: Résilience au rançongiciel
up:
- - Résilience au rançongiciel
  - ../index.md
- - Partie III — Protéger les hyperviseurs
  - index.md
---

La plupart des attaques contre la virtualisation ne commencent pas par une faille. Elles commencent par un compte du domaine qui avait le droit d'être là.

## 10.1 Le confort et son prix

Rattacher les hyperviseurs à l'annuaire de l'entreprise semble une bonne pratique : un seul compte par administrateur, des départs traités automatiquement, des groupes clairs. La contrepartie apparaît lorsque l'annuaire tombe. L'attaquant devenu administrateur du domaine s'ajoute au groupe qui convient et se connecte à la console, par la porte, avec un mot de passe valide.

Le cas d'ESXi a été plus loin encore. Un hôte rattaché au domaine accordait les pleins pouvoirs à tout membre d'un groupe nommé **« ESX Admins »**, sans vérifier que ce groupe avait été prévu. Il suffisait à l'attaquant de le créer. Microsoft a observé plusieurs groupes de rançonneurs utiliser cette astuce avant de déployer Akira et Black Basta. La faille porte le numéro CVE-2024-37085.[^esxadm]

## 10.2 Ce qu'il faut faire

**Ne pas rattacher les hôtes au domaine.** Un hôte ESXi ne sait pas exiger un second facteur, quelle que soit la configuration. On passe donc par vCenter, qui centralise les droits, et on interdit l'accès direct.[^vsad]

**Protéger vCenter par une authentification résistante à l'hameçonnage.** Cela suppose de fédérer la console avec un fournisseur d'identité moderne et des clés physiques. L'authentification Windows intégrée, elle, est en fin de vie : Broadcom a annoncé son retrait.

**Conserver un compte local de secours**, avec un mot de passe long, rangé sous enveloppe dans un coffre. Le jour où l'annuaire et le fournisseur d'identité sont à terre, c'est lui qui ouvrira la console. Chaque utilisation déclenche une alerte.

**Réserver le rôle d'administrateur complet** à ce compte et à deux ou trois personnes. Les autres reçoivent des rôles taillés pour leur travail. On surveille en particulier un droit d'apparence anodine : prendre un instantané d'une machine virtuelle. Sur un contrôleur de domaine, il équivaut à copier l'annuaire.

## 10.3 Un réseau pour administrer

Les interfaces de gestion, celles des hôtes, de la console, du stockage et des cartes de contrôle matérielles, n'ont rien à faire sur le réseau des utilisateurs. On les regroupe dans une zone fermée, accessible depuis quelques postes d'administration dédiés, et d'eux seulement.

Les **cartes de contrôle** demandent une attention spéciale. iDRAC, iLO, CIMC et leurs équivalents permettent d'allumer, d'éteindre et de réinstaller un serveur à distance. L'attaque de la grappe de sauvegarde racontée au chapitre 3 est passée par là. Elles conservent souvent leur mot de passe d'usine et ne figurent dans aucun inventaire.

## 10.4 La règle des deux grappes

Lorsque la taille le permet, on héberge les machines de confiance maximale sur des hyperviseurs **séparés** : contrôleurs de domaine, autorité de certification, coffre de mots de passe, console de sécurité. Deux serveurs suffisent souvent. Un incident sur la grande grappe ne les emporte pas, et le nombre de personnes ayant accès à ces deux hôtes tient sur les doigts d'une main.

À défaut, un seul contrôleur de domaine physique, installé sur un petit serveur ordinaire, apporte déjà beaucoup. Il survit au chiffrement des hyperviseurs et permet de casser la boucle décrite au chapitre 6.

> **Fil rouge, épisode 5**
>
> Quatorze hôtes, tous rattachés au domaine. Le groupe « ESX Admins » existe depuis 2016 et compte onze membres, dont deux comptes de service et un prestataire parti. Soline ajoute un compte de test au groupe un mardi à 14 heures, puis se connecte à un hôte en administrateur. Elle remplit une fiche d'incident contre elle-même et attend. Aucune alerte ne se déclenche.
>
> Le détachement des hôtes prend trois semaines. Le plus long n'est pas technique. Il faut retrouver qui se servait encore de ces accès, et pourquoi.

[^esxadm]: Microsoft Threat Intelligence, [*Ransomware operators exploit ESXi hypervisor vulnerability for mass encryption*](https://www.microsoft.com/en-us/security/blog/2024/07/29/ransomware-operators-exploit-esxi-hypervisor-vulnerability-for-mass-encryption/), 29 juillet 2024.
[^vsad]: Google Threat Intelligence Group, [*vSphere and Active Directory integration risks*](https://cloud.google.com/blog/topics/threat-intelligence/vsphere-active-directory-integration-risks), 2025.

---
