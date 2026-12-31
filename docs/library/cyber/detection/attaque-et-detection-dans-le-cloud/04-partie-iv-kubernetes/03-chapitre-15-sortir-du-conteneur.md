---
title: Chapitre 15 — Sortir du conteneur
source: Cyber/06 Détection & réponse/Détection & SOC/Attaque et détection dans le cloud.md
note: Attaque et détection dans le cloud
up:
- - Attaque et détection dans le cloud
  - ../index.md
- - Partie IV — Kubernetes
  - index.md
---

## 15.1 La porte laissée ouverte

Les évasions spectaculaires, fondées sur une faille du noyau, existent et restent rares. La plupart du temps, le conteneur a simplement été lancé avec des droits qui rendent l'évasion inutile.

| Réglage | Conséquence |
|---|---|
| `privileged: true` | Accès aux périphériques de l'hôte : plus de cloison |
| Volume `hostPath` sur `/` ou un dossier sensible | Lecture et écriture sur le disque du nœud |
| `hostPID`, `hostNetwork`, `hostIPC` | Vue sur les processus ou le réseau du nœud |
| Interface du moteur de conteneurs montée dans le pod | Création de conteneurs privilégiés |
| Capacité `SYS_ADMIN` | Presque équivalent à privilégié |
| Exécution en administrateur | Aggrave toutes les autres |

Un nœud pris donne accès à tous les pods qu'il héberge, avec leurs jetons et leurs secrets, puis au rôle cloud du nœud.

## 15.2 Interdire à l'entrée

Kubernetes intègre des profils de sécurité, les *Pod Security Standards*. Le profil *baseline* bloque les réglages les plus dangereux. Le profil *restricted* impose en plus l'exécution sans droits d'administrateur et un filtre d'appels système. On les active par une simple étiquette sur l'espace de noms.

```yaml
apiVersion: v1
kind: Namespace
metadata:
  name: reservation
  labels:
    pod-security.kubernetes.io/enforce: baseline
    pod-security.kubernetes.io/warn: restricted
    pod-security.kubernetes.io/audit: restricted
```


On commence par *baseline* bloquant et *restricted* en avertissement. Les avertissements montrent ce qui casserait.

Quelques composants d'infrastructure, réseau, stockage ou surveillance, ont besoin de droits élevés. On les isole dans un espace de noms réservé, idéalement sur des nœuds qui n'hébergent aucune application exposée. L'attaque d'UNC4899 est passée d'un pod ordinaire à un pod d'infrastructure privilégié.

---
