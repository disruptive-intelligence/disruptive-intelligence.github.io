---
title: 'Chapitre 13 — Autopsie : six minutes en mai'
source: Cyber/05 Hardening/Applications/Chaîne logicielle et CI-CD.md
note: Chaîne logicielle et CI-CD
up:
- - Chaîne logicielle et CI-CD
  - ../index.md
- - Partie IV — La chaîne d'intégration
  - index.md
---

L'attaque de TanStack a été racontée par ses victimes avec une précision rare.[^ts13] On la suit pas à pas, parce que chaque étape correspond à une idée fausse très répandue.

## 13.1 La veille

Le 10 mai, l'attaquant crée une copie du dépôt et lui donne un nom sans rapport, pour ne pas apparaître dans les recherches. Il y dépose un programme de trente mille lignes, dans une modification signée du faux nom d'un assistant d'IA.

Le 11 mai à 10 h 49, il ouvre une proposition de modification, une *pull request*, au titre banal. Les contrôles habituels attendent l'approbation d'un humain, puisque l'auteur est nouveau. Mais deux workflows se lancent immédiatement.

## 13.2 Premier maillon : le déclencheur

GitHub propose deux déclencheurs aux noms presque identiques.

| | `pull_request` | `pull_request_target` |
|---|---|---|
| Contexte d'exécution | La copie de l'auteur | **Le dépôt d'origine** |
| Secrets accessibles | Non, pour une copie externe | Oui |
| Approbation pour un nouveau venu | Demandée | Contournée |
| Usage prévu | Construire, tester | Étiqueter, commenter |

Le second a été conçu pour des tâches qui ne touchent pas au code proposé. Le workflow de TanStack mesurait la taille du résultat. Pour cela, il récupérait le code de l'inconnu et **l'exécutait**, dans le contexte de confiance.

Les auteurs avaient vu le danger. Ils avaient séparé le travail en deux et limité les permissions à la lecture. Cette précaution était juste, et insuffisante.

## 13.3 Deuxième maillon : le cache

Pour gagner du temps, la chaîne conserve les paquets téléchargés dans un **cache**, partagé entre les exécutions. L'écriture dans ce cache n'utilisait pas les permissions du workflow. « Lecture seule » ne l'empêchait donc pas.

Le programme de l'attaquant a calculé la clé que le workflow de publication chercherait plus tard, et rangé sous cette clé un cache piégé de 1,1 Go. Puis il a remis sa proposition dans un état vide et l'a fermée. À 11 h 31, il ne restait rien à voir.

## 13.4 Troisième maillon : le jeton

À 19 h 15, un mainteneur accepte une modification légitime, sans rapport. La publication démarre, restaure le cache piégé et exécute le programme qu'il contient.

Ce workflow n'avait aucun mot de passe. Il possédait la **permission de demander** une identité temporaire, pour publier. Le programme a lu la mémoire du processus qui pilote la machine, en a extrait cette identité, et s'est adressé directement au registre. L'étape officielle de publication n'a même pas eu lieu : les tests avaient échoué.

```mermaid
sequenceDiagram
    participant A as Attaquant
    participant P as Workflow de mesure
    participant K as Cache partagé
    participant R as Workflow de publication
    participant N as Registre npm
    A->>P: Proposition de modification
    P->>P: Exécute le code inconnu
    P->>K: Enregistre un cache piégé
    A->>A: Efface ses traces, attend
    Note over K,R: Huit heures plus tard, une fusion légitime
    K->>R: Restaure le cache piégé
    R->>R: Le programme lit l'identité en mémoire
    R->>N: Publie 84 versions, provenance valide
```


## 13.5 Ce que l'attestation prouvait

Les paquets portaient une provenance signée. Elle disait vrai : ils sortaient bien du workflow officiel, du dépôt officiel, sur la branche principale. Une provenance établit **où** un artefact a été fabriqué. Elle n'établit pas que la fabrique était saine.

L'équipe l'a écrit sans détour : l'attestation, le cadre SLSA, l'identité temporaire et le second facteur ont tous fonctionné comme prévu, sans empêcher l'attaque. La faille se trouvait dans la forme du workflow.[^tsh]

## 13.6 Ce qui a été changé

Chez TanStack : suppression des caches dans les chaînes concernées, suppression de `pull_request_target`, tous les modules externes figés sur une empreinte, second facteur sans SMS.

Chez GitHub aussi, et cela concerne tout le monde. Les workflows lancés par un déclencheur peu fiable n'ont désormais plus qu'un accès **en lecture** au cache de la branche par défaut.[^cache] Depuis le 2 décembre 2026, `pull_request_target` est **bloqué par défaut** dans les dépôts publics concernés, sauf si une politique l'autorise explicitement.[^prt] Les dépôts privés et internes ne sont pas visés par ce blocage : c'est à chacun d'y poser la règle.

[^ts13]: TanStack, [*Postmortem: TanStack npm supply-chain compromise*](https://tanstack.com/blog/npm-supply-chain-compromise-postmortem), 11 mai 2026. Heures en temps universel.
[^tsh]: TanStack, [*Hardening TanStack After the npm Compromise*](https://tanstack.com/blog/incident-followup), mai 2026.
[^cache]: GitHub, [*Dependency caching reference*](https://docs.github.com/en/actions/reference/workflows-and-actions/dependency-caching), section *Cache access for low-trust workflow triggers*.
[^prt]: GitHub, [*pull_request_target enforcement begins December 2*](https://github.blog/changelog/2026-12-02-github-actions-will-block-pull-request-target-by-default-in-affected-public-repo), 2 décembre 2026.

---
