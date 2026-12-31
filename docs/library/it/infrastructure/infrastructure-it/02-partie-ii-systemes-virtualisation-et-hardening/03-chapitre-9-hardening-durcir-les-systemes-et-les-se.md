---
title: 'Chapitre 9 — Hardening : durcir les systèmes et les services'
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Infrastructure IT.md
note: Infrastructure IT
up:
- - Infrastructure IT
  - ../index.md
- - Partie II — Systèmes, virtualisation et hardening
  - index.md
---

Le hardening est la réduction de la surface d'attaque par la configuration sécurisée. Principes : désactiver ce qui n'est pas nécessaire, changer les configurations par défaut, appliquer le moindre privilège, mettre à jour. Les benchmarks de référence : **CIS Benchmarks** (guides détaillés par système — Windows Server, Linux, Docker, Kubernetes, VMware, cloud — chaque recommandation avec justification et commande d'implémentation), **guides ANSSI** (recommandations de durcissement — Active Directory, Linux, Windows).

**Hardening Windows** : désactivation de SMBv1 (EternalBlue), désactivation de LLMNR et NBT-NS (résolution de noms broadcast → poisoning → capture de hashes NTLM), PowerShell Constrained Language Mode (limite les commandes PowerShell disponibles aux utilisateurs), AppLocker ou WDAC (contrôle d'exécution — seuls les exécutables autorisés peuvent s'exécuter), audit policy avancée (Event Logs détaillés), Sysmon déployé et configuré (cf. cours SOC), LAPS (Local Administrator Password Solution — mot de passe admin local unique et roté sur chaque poste, stocké dans l'AD), Credential Guard (isolation des credentials en mémoire — empêche Mimikatz).

**Hardening Linux** : SSH hardening (PasswordAuthentication no, PermitRootLogin no, port non standard, AllowUsers/AllowGroups), désactivation des services inutiles (systemctl disable), permissions des fichiers (chmod 600 sur les fichiers sensibles, pas de world-writable sauf /tmp), SELinux/AppArmor (contrôle d'accès obligatoire — MAC), auditd (monitoring des syscalls, fichiers, exécutables), fail2ban (blocage automatique après N tentatives échouées).

**Hardening des services** : serveurs web (headers de sécurité, version masquée, directory listing désactivé — cf. Ch.17), bases de données (authentification obligatoire, bind sur 127.0.0.1 sauf nécessité, audit activé — cf. Ch.12-13), DNS (zone transfers restreints, recursion limitée).

## Durcir sans casser

Appliquer d'un coup les trois cents réglages d'un guide est le meilleur moyen de tout arrêter, puis de tout annuler. L'équipe garde ensuite un mauvais souvenir du durcissement, et n'y touche plus pendant des années. Il vaut mieux avancer par petits groupes de réglages, en commençant là où l'effet est fort et le risque faible.

Pour chacun, la démarche est la même. On cherche qui utilise encore ce que l'on veut couper : les journaux de Windows savent indiquer, par exemple, quelles machines parlent encore SMBv1. On applique sur quelques serveurs choisis, on attend un cycle normal d'activité, puis on étend. On garde aussi la commande qui annule le réglage, écrite avant de commencer et non pendant la panne.

Chez CargoPlex, cette recherche révèle un vieux copieur qui dépose ses numérisations en SMBv1. Sans elle, le réglage aurait été annulé pour tout le monde dès la première plainte. Le copieur est mis à part, son remplacement est commandé, et le protocole disparaît du reste du parc.

## Garder l'état obtenu

Un serveur durci en mars ne l'est plus forcément en octobre. Une mise à jour réactive un service, un dépannage ouvre un droit, un prestataire installe un outil. Sans vérification régulière, on revient lentement au point de départ sans que personne ait pris cette décision.

Décrire la configuration dans un outil comme Ansible ou dans les stratégies de groupe change la situation. La description devient la référence, et l'écart se mesure. Une exécution en mode de vérification, qui ne modifie rien, donne chaque semaine la liste des différences. Certaines révèlent une erreur, d'autres un besoin légitime oublié dans la référence. Les deux méritent une réponse.

## Le score n'est pas l'objectif

Les outils d'audit donnent un pourcentage, et il est tentant de le faire monter. Mais tous les réglages ne se valent pas. Passer de 38 à 70 % en modifiant des bannières et des durées de verrouillage améliore le graphique sans gêner un attaquant. Corriger le mot de passe d'administrateur local identique partout fait peu bouger la note et change réellement la suite d'une intrusion. Reliez donc chaque réglage à ce qu'il empêche.

---
