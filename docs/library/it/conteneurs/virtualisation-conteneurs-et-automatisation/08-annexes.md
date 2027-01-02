---
title: Annexes
source: IT/08 Conteneurs & automatisation/Virtualisation/Virtualisation, conteneurs et automatisation.md
note: Virtualisation, conteneurs et automatisation
up:
- - Virtualisation, conteneurs et automatisation
  - index.md
---

## Annexe A — Laboratoire : construire une petite plateforme

Ce laboratoire se réalise à la maison, sur un ordinateur récent avec 32 Go de mémoire, ou 16 Go en réduisant les tailles. Rien n'y est exposé à Internet. Les étapes suivent la documentation officielle des outils ; elles n'ont pas été rejouées ici sur votre matériel, et de petits écarts de version sont possibles. Suivez-les dans l'ordre et notez ce que vous observez.

### A.1 Vérifier que l'ordinateur le permet

Sous Windows, ouvrez le Gestionnaire des tâches, onglet Performance, puis Processeur. La ligne *Virtualisation* doit indiquer *Activé*. Sinon, activez VT-x ou AMD-V dans l'UEFI. Sous Linux, cette commande affiche un nombre supérieur à zéro :

```bash
grep -cE 'vmx|svm' /proc/cpuinfo
```


### A.2 Installer Proxmox VE

Un vieux PC dédié est l'idéal. À défaut, installez Proxmox *dans* une VM, avec la virtualisation imbriquée activée ; ce sera lent, mais suffisant pour apprendre.

1. Téléchargez l'image officielle et *vérifiez son empreinte* avec celle publiée sur le site.
2. Créez une clé USB d'installation, ou attachez l'image à votre VM.
3. Installez en choisissant une adresse fixe. Attention : le disque choisi est entièrement effacé.
4. Ouvrez l'interface web à l'adresse affichée, sur le port 8006.
5. Acceptez l'avertissement de certificat, en comprenant pourquoi il apparaît : le certificat est signé par la machine elle-même.

**À observer.** L'interface montre à gauche le centre de données, les hôtes et les stockages. Repérez où l'on voit la mémoire libre.

### A.3 Créer une première VM

1. Envoyez une image d'installation Debian dans le stockage local.
2. Créez une VM avec 2 vCPU, 2 Go de mémoire, 20 Go de disque et une carte réseau VirtIO.
3. Installez le système, puis l'agent :

```bash
sudo apt update && sudo apt install -y qemu-guest-agent
sudo systemctl enable --now qemu-guest-agent
```


4. Dans Proxmox, activez l'option *QEMU Guest Agent*, puis arrêtez et relancez la VM.

**À observer.** L'adresse de la VM apparaît désormais dans l'interface : l'agent dialogue avec l'hôte.

### A.4 Comprendre l'instantané par l'erreur

1. Prenez un instantané nommé `avant`.
2. Dans la VM, créez un fichier, puis supprimez volontairement un dossier de test.
3. Revenez à l'instantané `avant`.
4. Constatez que le dossier est revenu et que votre fichier a disparu.
5. Supprimez l'instantané.

**À retenir.** Le retour en arrière efface *tout* ce qui s'est passé depuis, y compris ce que l'on voulait garder.

### A.5 Fabriquer un modèle

1. Clonez votre VM.
2. Dans le clone, effacez ce qui doit rester unique, puis éteignez :

```bash
sudo rm -f /etc/ssh/ssh_host_*
sudo truncate -s 0 /etc/machine-id
sudo apt clean
sudo poweroff
```


3. Transformez ce clone en modèle, puis créez deux machines à partir de lui.
4. Ouvrez la *console* de chacune depuis Proxmox, puisque SSH ne répond pas encore, et régénérez les clés avec `sudo dpkg-reconfigure openssh-server`.

**À vérifier.** Comparez `/etc/machine-id` sur les deux machines : les valeurs doivent être différentes.

### A.6 Configurer les deux machines avec Ansible

Depuis une troisième machine Linux, installez Ansible et créez un inventaire avec les noms de vos deux machines. Puis lancez le playbook du [chapitre 22](05-partie-v-ecrire-l-infrastructure/03-chapitre-22-configurer-les-systemes-avec-ansible.md), d'abord à blanc :

```bash
ansible-playbook -i inventaire.ini web.yml --check --diff
ansible-playbook -i inventaire.ini web.yml
ansible-playbook -i inventaire.ini web.yml
```


**À observer.** La première exécution réelle affiche des changements. La seconde doit annoncer `changed=0`. Vous venez de voir l'idempotence.

Modifiez ensuite à la main la configuration de nginx sur l'une des machines et relancez avec `--check --diff`. Ansible vous montre la dérive.

### A.7 Sauvegarder, détruire, restaurer

1. Lancez une sauvegarde complète d'une machine.
2. Supprimez la machine. Réellement.
3. Restaurez-la et chronométrez.
4. Vérifiez que le service répond.

C'est l'exercice le plus court et le plus utile de tout le laboratoire.

### A.8 Pour aller plus loin

- Ajoutez un second hôte et essayez une migration à chaud.
- Coupez le réseau entre les deux et observez le quorum.
- Décrivez une VM avec OpenTofu et lisez attentivement le plan.
- Installez un petit serveur Git et faites vérifier votre playbook à chaque envoi.


## Annexe B — Check-list d'une plateforme de virtualisation

Cette liste sert à un premier état des lieux. Une réponse « je ne sais pas » compte comme un non.

**Architecture**

- Le cluster compte au moins trois votants.
- La perte d'un hôte est supportable avec la mémoire disponible.
- Les machines jumelles ne peuvent pas se retrouver sur le même hôte.
- Les réseaux d'administration, de stockage, de migration et de production sont séparés.
- Les machines les plus sensibles sont regroupées à part.

**Accès**

- L'interface d'administration est inaccessible depuis les postes ordinaires et depuis Internet.
- Les comptes sont nominatifs, avec une authentification multifacteur.
- Les comptes de la plateforme ne dépendent pas de l'annuaire de production.
- Les accès des prestataires ont une date de fin.
- Le compte de secours est sous enveloppe, et son usage déclenche une alerte.
- SSH est désactivé sur les hôtes en dehors des interventions.

**Exploitation**

- Les hôtes ont reçu leurs correctifs depuis moins de trente jours, et plus vite pour une faille exploitée.
- Le firmware et les cartes de gestion à distance sont suivis.
- Aucun instantané n'a plus de trois jours.
- Chaque VM a un propriétaire et une date de révision.
- L'espace libre déclenche une alerte à 80 %.
- Les journaux sont envoyés hors de la plateforme.

**Sauvegarde**

- La sauvegarde est hors du domaine, avec ses propres comptes.
- Une copie est immuable et une autre hors site.
- La configuration de la plateforme est sauvegardée.
- Une restauration complète a été chronométrée depuis moins d'un an.
- Les mots de passe nécessaires à la reprise existent hors du système.


## Annexe C — Check-list de l'automatisation

- Tout le code d'infrastructure se trouve dans Git, sans secret.
- La branche principale est protégée, et chaque changement est relu.
- Le fichier d'état est distant, chiffré, verrouillé et sauvegardé.
- Le plan est lu avant chaque application, surtout les destructions.
- Une vérification nocturne signale la dérive.
- Les pipelines ont des droits minimaux et des identités temporaires.
- Le code non relu n'a jamais accès aux secrets.
- Les composants externes sont figés par leur empreinte.
- Les images sont reconstruites au moins chaque mois.
- Les artefacts sont fabriqués une fois, signés, puis vérifiés au déploiement.
- Le serveur Ansible est protégé comme une machine d'administration.
- Une procédure écrite décrit comment travailler si le pipeline est en panne.


## Annexe D — Fiches réflexes

### D.1 Le stockage de la plateforme est presque plein

1. Arrêter les sauvegardes et créations en cours.
2. Chercher les instantanés oubliés et les fichiers orphelins.
3. Libérer de la place avec ce qui est *sûrement* inutile, comme d'anciennes images d'installation.
4. Agrandir le stockage ou déplacer une VM vers un autre.
5. Supprimer les instantanés un par un, car la fusion a elle-même besoin de place.
6. Après l'incident, avancer le seuil d'alerte.

### D.2 Le cluster a perdu le quorum

1. Ne forcer aucune VM à démarrer.
2. Vérifier le réseau entre les hôtes, puis leur alimentation.
3. Rétablir la communication : le cluster se reforme souvent seul.
4. Si un hôte est perdu pour de bon, s'assurer qu'il est *éteint* avant toute action.
5. Ne modifier le nombre de votes qu'en suivant la documentation de l'éditeur.

### D.3 Une VM ne démarre plus

1. Lire le message exact dans le journal de la tâche.
2. Vérifier l'espace libre, puis la mémoire de l'hôte.
3. Chercher un disque introuvable ou un verrou laissé par une sauvegarde.
4. Vérifier si une image d'installation supprimée est encore attachée.
5. Ouvrir la console pour savoir si la panne vient du système invité.
6. Restaurer sous *un autre nom*, sans écraser l'original.

### D.4 On soupçonne une compromission de la plateforme

1. Couper l'accès au réseau d'administration, sans éteindre les hôtes.
2. Isoler le système de sauvegarde.
3. Désactiver les comptes suspects et fermer leurs sessions.
4. Copier les journaux vers un support extérieur.
5. Prévenir le responsable de la sécurité et ouvrir une chronologie.
6. Suivre la procédure du cours [Réponse à incident](../../../cyber/detection/reponse-a-incident/index.md).

### D.5 Un secret a été envoyé dans Git

1. Le considérer comme compromis, même si le dépôt est privé.
2. Le *révoquer* et en créer un nouveau.
3. Chercher dans les journaux s'il a été utilisé.
4. Nettoyer l'historique ensuite, en sachant que cela ne suffit jamais.
5. Installer une analyse automatique avant l'envoi.

### D.6 Un déploiement a cassé la production

1. Revenir à la version précédente avant de chercher la cause.
2. Vérifier si la base de données a été modifiée.
3. Suspendre les déploiements automatiques.
4. Comparer les deux versions, qui ne devraient différer que de peu.
5. Ajouter un test qui aurait détecté le problème.


## Annexe E — Exercices

### E.1 Le serveur trop généreux

Une VM de base de données possède 24 vCPU sur un hôte de 32 cœurs, partagé avec vingt autres machines. Elle est lente, alors que son processeur n'est utilisé qu'à 15 %. Que vérifiez-vous, et que proposez-vous ?

**Corrigé.** Un usage de 15 % avec une lenteur ressentie évoque une *attente*. On mesure le temps d'attente du processeur et la latence du stockage. Si la première est élevée, on réduit la VM à 6 ou 8 vCPU et l'on compare. Si c'est la seconde, on cherche un instantané oublié ou un voisin bruyant.

### E.2 Deux hôtes suffisent-ils ?

Une petite entreprise veut deux hôtes identiques « pour la haute disponibilité ». Quelles questions posez-vous ?

**Corrigé.** On demande d'abord où se trouve le troisième votant. Puis si un seul hôte peut porter toutes les machines, donc si chacun reste à moins de la moitié de sa mémoire. Ensuite, où sont les disques : partagés ou répliqués, et avec quelle perte acceptable. Enfin, où est la sauvegarde, car deux hôtes dans la même pièce partagent le même incendie.

### E.3 VM ou conteneur ?

Choisissez pour chacun : un progiciel de paie sous Windows ; une interface web livrée deux fois par semaine ; un outil qui exécute des scripts envoyés par des clients ; une base PostgreSQL de production gérée par une seule personne.

**Corrigé.** La paie reste sur une VM, avec le support de l'éditeur. L'interface web convient aux conteneurs. Les scripts des clients demandent une frontière forte, donc une microVM ou une VM jetable. La base va sur une VM ou un service géré : la mettre en conteneur est possible, mais ajoute des difficultés à une personne seule.

### E.4 Lire un plan

Un `tofu plan` annonce : 2 à ajouter, 1 à modifier, 1 à détruire. La ressource détruite est le disque de données d'un serveur, parce qu'on a changé son nom. Que faites-vous ?

**Corrigé.** On n'applique pas. Un simple changement de nom ne justifie pas une destruction. On corrige le code pour indiquer que la ressource a été *renommée*, puis on relance le plan, jusqu'à ne plus voir de destruction. On ajoute ensuite une protection qui interdit de supprimer ce disque.

### E.5 Le pipeline curieux

Un audit révèle qu'un pipeline public s'exécute à chaque proposition de modification, avec un jeton permanent d'administration. Classez les actions à mener.

**Corrigé.** On révoque le jeton et l'on examine son usage passé. On sépare ensuite les vérifications ordinaires, sans secret, du déploiement, réservé au code relu. On remplace le jeton par une identité temporaire aux droits réduits. Enfin, on cherche le même défaut dans les autres dépôts, car il est rarement unique.


## Annexe F — Glossaire

| Terme | Définition courte |
|---|---|
| **Anti-affinité** | Règle qui interdit de placer deux VM sur le même hôte |
| **Artefact** | Résultat fabriqué par un pipeline : paquet, image, archive |
| **CI/CD** | Vérification et livraison automatiques des changements |
| **cloud-init** | Programme qui personnalise une machine à son premier démarrage |
| **Cluster** | Groupe de machines gérées comme un ensemble |
| **Conteneur** | Processus isolé qui partage le noyau de son hôte |
| **CPU Ready** | Temps passé par une VM à attendre un processeur |
| **Dérive** | Écart entre la description et la réalité |
| **Fencing** | Mise à l'écart certaine d'un hôte défaillant |
| **GitOps** | Exploitation pilotée par un dépôt Git que lit un agent |
| **Hyperconvergence** | Calcul et stockage réunis dans les mêmes serveurs |
| **Hyperviseur** | Logiciel qui crée et exécute des machines virtuelles |
| **IaC** | Infrastructure décrite dans des fichiers |
| **Idempotence** | Propriété d'une opération que l'on peut répéter sans effet nouveau |
| **Image** | Modèle figé d'un conteneur ou d'une machine |
| **Instantané** | État figé d'une VM, dépendant de son disque |
| **KVM** | Fonction du noyau Linux qui en fait un hyperviseur |
| **Migration à chaud** | Déplacement d'une VM en marche |
| **MicroVM** | Machine virtuelle réduite au minimum, démarrée très vite |
| **Orchestrateur** | Outil qui place et surveille des conteneurs |
| **Pipeline** | Suite d'étapes automatiques, de la modification à la livraison |
| **Provisionnement fin** | Espace attribué au fur et à mesure des besoins |
| **Quorum** | Majorité nécessaire pour qu'un cluster agisse |
| **Registre** | Entrepôt d'images de conteneurs |
| **Runner** | Machine qui exécute les étapes d'un pipeline |
| **SBOM** | Liste des composants d'un logiciel |
| **SDN** | Réseau défini par logiciel |
| **State** | Registre où un outil d'IaC suit ses ressources |
| **vCPU** | Processeur attribué à une machine virtuelle |
| **VDI** | Bureaux d'utilisateurs exécutés sur des serveurs |
| **VirtIO** | Périphériques virtuels performants pour KVM |


## Annexe G — Pour aller plus loin

Pour manipuler, commencez par deux initiations courtes : [Docker](../docker/index.md) (lancer et observer un conteneur) et [Kubernetes](../kubernetes/index.md) (comprendre l'idée et monter un cluster local). Continuez avec [Conteneurs — Docker & Kubernetes](../conteneurs-docker-kubernetes/index.md), le cours complet : images, Compose, déploiement, diagnostic et sécurité. [Ansible](../ansible/index.md) couvre l'automatisation des serveurs. Pour la conception d'ensemble, revenez à [Architecture des systèmes d'information](../../infrastructure/architecture-des-systemes-d-information/index.md).

Parmi les documents officiels, les plus utiles sont les guides de l'ANSSI sur la virtualisation et sur VMware, cités au [chapitre 14](03-partie-iii-securiser-la-couche-de-virtualisation/02-chapitre-14-proteger-la-plateforme.md), la documentation de Proxmox VE, celle de Kubernetes et les guides de sécurité de GitHub ou de GitLab. Ils sont tenus à jour, contrairement à la plupart des articles.
