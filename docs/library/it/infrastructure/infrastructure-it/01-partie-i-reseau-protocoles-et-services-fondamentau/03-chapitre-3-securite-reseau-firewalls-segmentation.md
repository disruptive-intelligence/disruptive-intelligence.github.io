---
title: 'Chapitre 3 — Sécurité réseau : firewalls, segmentation et détection'
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Infrastructure IT.md
note: Infrastructure IT
up:
- - Infrastructure IT
  - ../index.md
- - Partie I — Réseau, protocoles et services fondamentaux
  - index.md
---

Les **firewalls** en profondeur : le firewall **stateless** filtre chaque paquet indépendamment (ACL basique sur IP/port — rapide mais limité), le firewall **stateful** suit les connexions (autorise les réponses aux requêtes initiées de l'intérieur), et le **NGFW** (Next-Generation Firewall) ajoute l'inspection applicative (filtrage URL, IPS intégré, inspection TLS, sandboxing — Palo Alto, Fortinet, Check Point). Politique de filtrage : **deny by default** — tout ce qui n'est pas explicitement autorisé est bloqué. Les règles de firewall (ordre — les règles sont évaluées séquentiellement, la première qui match s'applique ; logging — chaque règle de deny doit logger ; revue périodique — les règles obsolètes s'accumulent et créent des trous).

La **segmentation réseau** est le contrôle de sécurité le plus fondamental contre le mouvement latéral. VLANs (séparation logique au niveau 2 — utilisateurs, serveurs, admin, OT, guest, chaque VLAN dans son sous-réseau), sous-réseaux (séparation au niveau 3 avec filtrage inter-sous-réseaux par le firewall), et micro-segmentation (filtrage au niveau de chaque workload — NSG en cloud, Network Policies en Kubernetes). Pourquoi le flat network est un cadeau pour l'attaquant : sans segmentation, un ransomware ou un attaquant qui compromet un poste utilisateur peut atteindre directement le DC, le vCenter, les sauvegardes, et l'OT — tout le blast radius est maximal.

Les **IDS/IPS** (Intrusion Detection/Prevention System) : network-based (Snort, Suricata — analyse du trafic réseau) et host-based (OSSEC, Wazuh — analyse des logs et de l'intégrité). Détection par signatures (patterns connus — rapide mais aveugle aux attaques nouvelles) vs par anomalies (baseline comportementale — détecte l'inconnu mais génère des faux positifs). Le **NDR** (Network Detection and Response) analyse le trafic réseau de manière comportementale — détection de beaconing C2, mouvement latéral, exfiltration. Le **802.1X** (NAC — Network Access Control) authentifie les postes avant de leur accorder l'accès réseau — un poste non connu est placé dans un VLAN de quarantaine.

## Segmenter un réseau qui fonctionne déjà

Dans les livres, on dessine les zones puis on branche les machines. Dans la vraie vie, tout est déjà branché et l'entrepôt expédie des colis jour et nuit. La question n'est donc pas « quelle est la bonne segmentation ? » mais « comment y arriver sans arrêter le travail ? ».

Lucas commence par observer. Pendant quelques semaines, il enregistre les échanges entre machines sans rien bloquer. Il isole ensuite ce qui apporte le plus pour le moins de risque : l'administration des serveurs et des équipements. Peu de personnes l'utilisent, les flux sont faciles à décrire, et c'est la zone qui intéresse le plus un attaquant. Viennent après les sauvegardes, puis les automates, puis les serveurs. Les postes de travail sont traités en dernier, avec une règle simple : un poste n'a presque jamais besoin de parler directement à un autre poste.

À chaque étape, une règle temporaire laisse passer les flux inconnus mais les signale. Quand elle ne signale plus rien d'utile pendant un cycle complet d'activité, clôture mensuelle comprise, on la remplace par un blocage. Couper trop tôt fait découvrir, un soir d'inventaire, un échange que personne n'avait vu.

## Des VLAN ne font pas une segmentation

Séparer les machines en VLAN range le réseau. Cela ne protège rien si le routeur central laisse ensuite passer tout ce qui va d'un VLAN à l'autre. C'est exactement la situation de CargoPlex : le schéma montre six couleurs, et un poste de l'accueil joint quand même le contrôleur de domaine. La protection vient du filtrage entre les VLAN, pas de leur existence.

La vérification est simple et devrait être faite après chaque changement. Depuis un poste ordinaire, on essaie d'atteindre l'interface d'administration d'un serveur, le système de sauvegarde et un automate. Les trois essais doivent échouer, et apparaître dans les journaux. Un schéma décrit une intention ; ce test décrit la réalité.

## L'inspection TLS, un choix à peser

Puisque presque tout le trafic est chiffré, certains pare-feu proposent de le déchiffrer pour l'examiner. Ils y gagnent en visibilité, mais l'équipement voit alors passer des mots de passe, des données de santé ou des échanges bancaires. Il devient une cible de premier ordre, et son certificat interne permettrait de se faire passer pour n'importe quel site auprès des postes de l'entreprise.

Le déchiffrement concerne aussi la vie privée des salariés, ce qui demande une information claire et l'exclusion de catégories entières, comme la banque et la santé. Beaucoup d'organisations obtiennent l'essentiel autrement : la surveillance du poste lui-même, là où le contenu est lisible, et l'analyse des noms de domaine et des volumes, qui restent visibles sans rien déchiffrer.

---
