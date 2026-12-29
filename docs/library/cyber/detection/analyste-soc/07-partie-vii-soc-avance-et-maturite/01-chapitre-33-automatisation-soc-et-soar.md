---
title: Chapitre 33 — Automatisation SOC et SOAR
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - Partie VII — SOC avancé et maturité
  - index.md
---

Ce qui doit être automatisé : l'enrichissement des alertes (hash → VirusTotal, IP → réputation/géo, domaine → Whois/PDNS, user → CMDB/criticité — ces actions sont répétitives, à faible valeur analytique, et réalisées des dizaines de fois par shift), la création de tickets (chaque alerte génère automatiquement un ticket avec les informations de contexte), la notification (les parties prenantes sont alertées automatiquement selon la sévérité), et les actions de confinement à faible risque (blocage d'IoC confirmé au proxy, quarantaine de fichier malveillant).

Ce qui ne doit PAS être automatisé : les décisions de confinement à fort impact (isolation réseau d'un segment de production, blocage du compte d'un dirigeant — un humain décide), les conclusions d'investigation (vrai positif, bénin ou faux positif — un humain évalue), et l'escalade (un humain décide quand et comment escalader).

La frontière passe donc entre la **recherche** et le **jugement**. La machine rassemble en quelques secondes ce qu'un analyste mettrait dix minutes à trouver ; la personne décide de ce que cela signifie.

| À automatiser | À laisser à une personne |
|---|---|
| Enrichir : réputation, propriétaire, criticité, âge du domaine, DNS passif | Donner le verdict |
| Ouvrir le ticket, regrouper les alertes liées | Isoler un serveur, couper un segment |
| Prévenir les bonnes personnes | Bloquer le compte d'un dirigeant |
| Mettre en quarantaine un fichier **déjà connu** | Décider d'escalader |
| Demander à l'utilisateur « est-ce vous ? » | Interpréter une réponse étrange |

Le piège de la sur-automatisation : automatiser sans comprendre crée des incidents (un playbook qui isole automatiquement tout endpoint avec un score de risque > 80 peut isoler la moitié du parc parce qu'un scan de vulnérabilités légitime a fait monter tous les scores).

L'automatisation accélère tout, y compris les erreurs. Quelques garde-fous sont donc à poser **avant** la première action automatique :

- liste de machines et de comptes **jamais** traités automatiquement ;
- limite : pas plus de cinq isolements en dix minutes sans accord ;
- chaque action automatique est tracée et **réversible** ;
- les clés du SOAR ouvrent beaucoup de portes : les protéger comme celles d'un administrateur.

Le mieux est de commencer par un seul scénario, fréquent et ennuyeux. Le signalement d'hameçonnage est le candidat idéal : il arrive tous les jours, il demande toujours les mêmes recherches, et une erreur y coûte peu.

```mermaid
flowchart TB
    A[Signalement reçu] --> B[Extraire expéditeur,<br/>liens, empreintes]
    B --> C[Réputation, âge du domaine]
    B --> D[Autres destinataires,<br/>clics]
    C --> E{Déjà connu<br/>malveillant ?}
    D --> E
    E -->|oui, et aucun clic| F[Quarantaine,<br/>réponse automatique]
    E -->|non, ou clic| G[Ticket prérempli<br/>pour l'analyste]
```


La machine traite seule le cas simple : un message déjà connu comme malveillant, sur lequel personne n'a cliqué. Tout le reste arrive à l'analyste **avec le travail de recherche déjà fait**. On mesure le temps gagné pendant quelques semaines, et l'on n'ajoute un autre scénario qu'ensuite.

---
