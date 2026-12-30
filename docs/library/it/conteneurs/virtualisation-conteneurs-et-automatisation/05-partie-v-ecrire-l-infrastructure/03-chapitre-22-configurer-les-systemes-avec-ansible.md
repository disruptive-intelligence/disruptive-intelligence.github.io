---
title: Chapitre 22 — Configurer les systèmes avec Ansible
source: IT/08 Conteneurs & automatisation/Virtualisation/Virtualisation, conteneurs et automatisation.md
note: Virtualisation, conteneurs et automatisation
up:
- - Virtualisation, conteneurs et automatisation
  - ../index.md
- - Partie V — Écrire l'infrastructure
  - index.md
---

## 22.1 La place d'Ansible

Les machines existent, mais elles sont vides. Il faut installer des paquets, déposer des fichiers, créer des comptes et démarrer des services, de la même manière sur cinquante serveurs. C'est le domaine d'**Ansible**.

Son succès tient à sa simplicité. Il n'installe *aucun agent* sur les machines : il s'y connecte en SSH, ou en WinRM pour Windows, exécute ses tâches et repart. Ses fichiers, en YAML, se lisent presque comme du français.

## 22.2 Lire un playbook

```yaml
- name: Configurer les serveurs web
  hosts: web
  become: true
  tasks:
    - name: Installer nginx
      ansible.builtin.package:
        name: nginx
        state: present

    - name: Déposer la configuration
      ansible.builtin.template:
        src: nginx.conf.j2
        dest: /etc/nginx/nginx.conf
        mode: "0644"
      notify: Recharger nginx

    - name: Démarrer nginx, maintenant et à chaque démarrage
      ansible.builtin.service:
        name: nginx
        state: started
        enabled: true

  handlers:
    - name: Recharger nginx
      ansible.builtin.service:
        name: nginx
        state: reloaded
```


On y retrouve l'approche déclarative. La tâche ne dit pas « installe nginx », elle dit « nginx doit être *présent* ». S'il l'est déjà, rien ne se passe. Le rechargement, lui, n'a lieu que si le fichier de configuration a changé.

La liste des machines se trouve dans un **inventaire**, qui peut être un simple fichier ou être produit automatiquement par l'hyperviseur. Quand les playbooks se multiplient, on les découpe en **rôles** réutilisables.

## 22.3 Vérifier avant d'appliquer

L'option `--check` fait un essai à blanc : Ansible annonce ce qu'il modifierait, sans rien modifier. Associée à `--diff`, elle montre le contenu exact des fichiers changés. Lancée régulièrement, elle devient un outil de contrôle : si elle annonce des changements sur un serveur que personne n'a touché, c'est que quelqu'un l'a touché.

On limite aussi l'ampleur d'une erreur. L'option `--limit` restreint l'exécution à quelques machines, et `serial` procède par petits groupes. Une faute de frappe sur deux serveurs est un incident. Sur deux cents, c'est une crise.

## 22.4 Et Windows ?

Ansible gère aussi Windows, en s'y connectant par WinRM ou par SSH, avec des modules dédiés. Il installe des fonctionnalités, règle le registre, crée des comptes et pilote les services.

Il ne remplace pas les stratégies de groupe. Celles-ci s'appliquent en continu à tous les postes d'un domaine, sans connexion depuis l'extérieur. Ansible convient mieux aux serveurs, aux enchaînements d'actions et aux machines hors domaine. Microsoft propose également **DSC**, qui décrit l'état souhaité d'un système dans le même esprit déclaratif. Le plus important est de décider *qui gère quoi* : deux outils qui règlent le même paramètre se corrigent mutuellement sans fin.

## 22.5 Le serveur qui commande tout

La machine qui exécute Ansible possède des clés d'accès à *toutes* les autres, avec des droits d'administrateur. Elle est donc aussi sensible qu'un contrôleur de domaine. Elle se trouve dans la zone d'administration, ses accès sont comptés et ses journaux exportés.

Les secrets employés par les playbooks sont chiffrés avec **Ansible Vault** ou lus dans un coffre externe. Un mot de passe en clair dans un dépôt Git y reste pour toujours, même effacé ensuite, puisque Git conserve l'historique. Le seul remède est alors de *changer* le mot de passe.

Le cours [Ansible](../../ansible/index.md) vous mène de la première commande jusqu'aux rôles et aux tests.

## 22.6 Qui fait quoi

La limite entre OpenTofu et Ansible soulève toujours la question. Une règle simple fonctionne bien : OpenTofu s'occupe de ce qui existe *autour* du système, comme la machine, le disque ou le réseau ; Ansible s'occupe de ce qui se passe *à l'intérieur*. Et si l'on remplace les machines au lieu de les modifier, la part d'Ansible se réduit au profit de Packer.
