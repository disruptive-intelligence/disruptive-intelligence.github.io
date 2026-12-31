---
title: Chapitre 29 — Supervision, monitoring et automatisation
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Infrastructure IT.md
note: Infrastructure IT
up:
- - Infrastructure IT
  - ../index.md
- - Partie VII — Opérations, monitoring et cas de synthèse
  - index.md
---

**SNMP** (Simple Network Management Protocol — supervision des équipements réseau, switches, routeurs, firewalls) : SNMPv1 et v2c utilisent des community strings comme mots de passe, en clair sur le réseau — si elles n'ont pas été changées (« public », « private »), un attaquant peut lire toute la configuration ou la modifier. SNMPv3 ajoute l'authentification et le chiffrement.

**Syslog** (centralisation des logs) : port 514 (UDP, historique — non fiable, pas de chiffrement) → port 6514 (TCP + TLS, recommandé). Format : facility (origine : auth, kern, mail) + severity (emerg→debug) + timestamp + hostname + message. La centralisation des logs est critique : un attaquant root peut effacer les logs locaux, mais pas les logs déjà envoyés au serveur syslog distant.

Les **NMS** (Network Monitoring Systems) : Nagios (historique, stable), Zabbix (plus moderne, interface web), Prometheus + Grafana (métriques + dashboards, cloud-native, containers), PRTG (supervision réseau, interface simple). La collecte de logs pour le SIEM : les sources à connecter (firewall, proxy, AD, endpoints/EDR, applications, cloud, email gateway) — la qualité de la détection SOC dépend de la qualité de la collecte. Le cours SOC couvre l'analyse ; le cours Infra couvre l'infrastructure de collecte.

**Automatisation et IaC** : **Ansible** (configuration management — agentless, SSH, playbooks YAML ; l'outil idéal pour le hardening automatisé — appliquer les CIS Benchmarks sur 100 serveurs en un playbook ; risque : playbooks avec secrets → Ansible Vault, inventaire = cartographie complète). **Terraform** (provisioning cloud — déclaratif, cloud-agnostic ; risque : state files avec secrets → backend chiffré). **Git** pour le versioning de tout (playbooks, configurations, documentation). L'automatisation comme outil de sécurité : hardening automatisé, déploiement de baseline, compliance as code.

## Surveiller ce que vit l'utilisateur

Le tableau de bord de CargoPlex montre des processeurs, des mémoires et des disques. Tout est vert, et pourtant les caristes ne peuvent plus imprimer d'étiquettes. Aucune machine n'est en panne ; c'est un certificat qui vient d'expirer entre deux services. La supervision regardait les pièces, pas le travail.

On ajoute donc quelques essais qui reproduisent une vraie action : se connecter, créer une livraison fictive, imprimer une étiquette. Ils tournent toutes les quelques minutes. Quand l'un échoue, on sait que quelqu'un est gêné, même si toutes les machines paraissent en bonne santé. Les mesures techniques servent ensuite à comprendre pourquoi.

## Une alerte doit demander une action

Une équipe qui reçoit trois cents alertes par jour finit par n'en lire aucune. Pour chacune, demandez : que fait la personne qui la reçoit à trois heures du matin ? Si la réponse est « rien » ou « elle attend le lendemain », ce n'est pas une alerte, c'est une information à mettre dans un rapport.

Les meilleures alertes préviennent avant la panne. « Le disque sera plein dans quatre jours au rythme actuel » laisse le temps d'agir en journée. « Le disque est plein » réveille quelqu'un. Il en va de même pour un certificat qui expire dans trois semaines ou une sauvegarde qui a doublé de durée.

N'oubliez pas l'alerte sur le silence. Un serveur dont les journaux n'arrivent plus ne produit plus aucune alerte, ce qui ressemble à une situation parfaite. C'est peut-être une panne de collecte, peut-être quelqu'un qui l'a coupée. Dans les deux cas, on veut le savoir le jour même.

## L'outil d'automatisation peut tout casser aussi vite qu'il répare

Un playbook qui corrige cent serveurs en dix minutes peut aussi en arrêter cent en dix minutes. On l'exécute donc d'abord en mode vérification, puis sur une machine, puis sur une petite partie du parc, avec un arrêt automatique si trop d'erreurs apparaissent. En Ansible, deux lignes suffisent pour avancer par lots :

```yaml
- name: Appliquer le durcissement par lots
  hosts: serveurs_linux
  serial: "10%"
  max_fail_percentage: 0
  become: true
  roles:
    - durcissement
```


Le serveur qui lance ces commandes possède des droits sur tout le parc. Il appartient donc au même niveau de protection que les contrôleurs de domaine : accès par le bastion, double authentification, secrets chiffrés et journaux envoyés ailleurs. C'est un endroit où un attaquant aimerait beaucoup s'asseoir.

---
