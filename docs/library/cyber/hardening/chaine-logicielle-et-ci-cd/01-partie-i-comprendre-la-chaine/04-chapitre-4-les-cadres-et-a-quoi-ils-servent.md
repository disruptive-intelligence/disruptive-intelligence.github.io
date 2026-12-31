---
title: Chapitre 4 — Les cadres, et à quoi ils servent
source: Cyber/05 Hardening/Applications/Chaîne logicielle et CI-CD.md
note: Chaîne logicielle et CI-CD
up:
- - Chaîne logicielle et CI-CD
  - ../index.md
- - Partie I — Comprendre la chaîne
  - index.md
---

Plusieurs référentiels se partagent le sujet. Ils se complètent, à condition de savoir ce que chacun regarde.

## 4.1 SLSA : l'artefact

SLSA, que l'on prononce « salsa », répond à une question : *quelle confiance accorder à la façon dont cet artefact a été produit ?* La version 1.2 distingue deux échelles.[^slsa]

L'échelle de **construction** compte trois niveaux au-dessus de zéro. Au premier, il existe une déclaration de provenance. Au deuxième, elle est signée par une plateforme hébergée, et non par l'auteur. Au troisième, la plateforme isole les constructions les unes des autres et garde ses clés de signature hors de portée du code construit.

L'échelle de **source**, plus récente, en compte quatre : le code est versionné ; son historique est conservé et attesté ; des contrôles techniques s'appliquent en permanence ; deux personnes ont approuvé chaque changement.

SLSA ne dit rien de la qualité du code. Un paquet malveillant construit dans les règles obtient un excellent niveau. L'affaire TanStack l'a montré, et cela n'invalide pas le cadre : la provenance a permis d'identifier en quelques minutes l'exécution fautive.

## 4.2 SSDF : l'organisation

Le *Secure Software Development Framework* du NIST (SP 800-218) décrit les pratiques d'un producteur de logiciel en quatre familles : préparer l'organisation, protéger le logiciel, produire un logiciel bien sécurisé, répondre aux vulnérabilités.[^ssdf] C'est une liste de résultats à atteindre, sans outil imposé. On s'en sert pour dialoguer avec un acheteur ou un auditeur.

## 4.3 OWASP CI/CD : la chaîne

Le *Top 10 CI/CD Security Risks* dresse la liste des faiblesses d'une chaîne d'intégration : contrôle de flux insuffisant, gestion des identités, abus des dépendances, exécution empoisonnée, permissions excessives, hygiène des secrets, configuration, services tiers, intégrité des artefacts, journalisation.[^cicd] C'est la meilleure grille pour un audit.

## 4.4 Le règlement européen

Le *Cyber Resilience Act* transforme une partie de ces bonnes pratiques en obligations pour tout produit comportant des éléments numériques vendu dans l'Union. Depuis le 11 septembre 2026, un fabricant doit signaler les vulnérabilités activement exploitées et les incidents graves : alerte sous vingt-quatre heures, notification sous soixante-douze heures, puis rapport final.[^cra] Les autres exigences, dont l'inventaire des composants, s'appliquent le 11 décembre 2027. Le chapitre 29 y revient.

| On se demande… | On ouvre… |
|---|---|
| Puis-je faire confiance à ce fichier ? | SLSA |
| Mon organisation développe-t-elle sérieusement ? | SSDF |
| Où ma chaîne est-elle fragile ? | OWASP CI/CD |
| Que m'impose la loi ? | CRA, NIS 2, DORA |

[^slsa]: SLSA, [spécification 1.2, échelle de construction](https://slsa.dev/spec/v1.2/build-track-basics) et [échelle de source](https://slsa.dev/spec/v1.2/source-requirements).
[^ssdf]: NIST, [*Secure Software Development Framework*](https://csrc.nist.gov/projects/ssdf).
[^cicd]: OWASP, [*Top 10 CI/CD Security Risks*](https://owasp.org/www-project-top-10-ci-cd-security-risks/).
[^cra]: Commission européenne, [*Cyber Resilience Act, reporting obligations*](https://digital-strategy.ec.europa.eu/en/policies/cra-reporting).

---
