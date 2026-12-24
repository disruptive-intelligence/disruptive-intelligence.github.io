---
title: Ch.11 — Politique d’usage IA et gouvernance
source: Cyber/09 IA & sécurité/IA et sécurité.md
note: IA et sécurité
up:
- - IA et sécurité
  - ../index.md
- - Partie III — Sécuriser le déploiement
  - index.md
---

## 11.1 La politique d’usage IA

La politique d’usage IA est le document fondateur de la gouvernance IA de l’entreprise. Elle n’est pas un document isolé — elle s’intègre dans la PSSI existante comme une extension couvrant les risques spécifiques de l’IA.

Contenu minimal :

- **Périmètre** : IA internes, services externes, agents, assistants de code, shadow AI.
- **Données** : ce qui peut aller vers un modèle cloud, un modèle interne, ou aucun modèle.
- **Interdictions explicites** : pas de données de santé dans un service sans contrat ni hébergement conformes ; pas d’identifiants dans un prompt ; pas de code généré exécuté sans revue.
- **Agents** : qui peut en créer, quels outils leur brancher, quelles actions exigent une validation. Un agent personnel relié à la messagerie est un nouvel accès au SI.
- **Responsabilités** : qui valide un cas d’usage, qui répond de la sécurité, de la conformité, du suivi.
- **Validation** : passage obligatoire par une gate avant déploiement (ch. 14).
- **Signalement** : où déclarer une erreur ou une fuite, sans crainte de sanction pour un signalement rapide.
- **Sanctions** : alignées sur le règlement intérieur.

La politique doit être pragmatique, pas prohibitive. Une politique qui interdit tout pousse au shadow AI. Une politique qui autorise sous conditions, avec des alternatives internes, est respectée.

## 11.2 La gouvernance IA

La gouvernance IA définit qui décide et qui répond :

- **Comité IA ou sponsor** : valide les cas d’usage, arbitre les budgets, assume le risque résiduel.
- **RSSI** : évalue les risques, fixe les exigences, valide les architectures, pilote le suivi. C’est le rôle de Karim.
- **DPO** : conformité RGPD, AIPD, droits des personnes.
- **Ingénieur ou architecte IA** : conçoit, déploie et met en œuvre les contrôles techniques.
- **Métier** : définit le besoin, valide la pertinence, assume l’usage.
- **Utilisateurs** : respectent la politique et signalent les anomalies.

L’articulation avec la gouvernance SI existante est essentielle : le comité IA peut être un sous-comité du comité de sécurité existant, les revues de risques IA s’intègrent dans le processus de gestion des risques SSI, les incidents IA sont traités dans le processus de gestion des incidents existant.

**Un inventaire vivant** soutient cette gouvernance : systèmes d’IA, modèles et versions, agents, outils branchés, identités utilisées, propriétaire et date de revue. Un agent sans propriétaire est arrêté. La norme **ISO/IEC 42001** fournit un cadre de management certifiable pour l’IA ; elle complète ISO 27001 sans la remplacer.

## 11.3 KPI de gouvernance IA

Les indicateurs de pilotage incluent le nombre de cas d’usage IA déployés (vs demandés vs refusés), le taux de shadow AI résiduel, le nombre d’incidents IA (par type et par gravité), les coûts IA (par cas d’usage et au global), la satisfaction utilisateurs, la conformité (nombre d’AIPD réalisées vs requises, nombre de non-conformités identifiées), la couverture de monitoring (pourcentage de systèmes IA avec un monitoring actif), la part d’agents avec un propriétaire désigné, et le temps nécessaire pour couper un agent, mesuré en exercice.

-----
