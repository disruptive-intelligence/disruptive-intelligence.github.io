---
title: Chapitre 30 — Fondamentaux du Threat Hunting
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - Partie VI — Threat hunting
  - index.md
---

Le hunting est la recherche proactive de menaces non détectées. L'analyste formule une hypothèse (basée sur la CTI, un rapport, une intuition, ou une anomalie observée) et la teste dans les données. Le hunting ne remplace pas la détection automatisée — il la complète en couvrant les angles morts (les techniques non couvertes par des règles, les variantes non anticipées, les comportements trop subtils pour les seuils automatiques).

Les approches : **par hypothèse** (la CTI fournit une hypothèse — « l'acteur X utilise le DLL sideloading sur les applications de supervision » ; on cherche), **par les données** (l'analyste cherche ce qui sort de l'ordinaire : « quels programmes n'existent que sur un seul poste ? »), et **par le renseignement** (les indicateurs et les techniques d'un rapport CTI sont recherchés dans les journaux des 90 derniers jours).

Le processus commence toujours par une phrase écrite, et se termine par une autre :

1. écrire l'hypothèse et **ce qui la confirmerait** ;
2. vérifier que les données existent sur la période ;
3. chercher, puis réduire le bruit ;
4. examiner ce qui reste, un par un ;
5. conclure par écrit ;
6. transformer le résultat en **règle**, en correction ou en source à ajouter.

L'étape 2 évite la déception la plus courante : passer une demi-journée à chercher des traces qui n'étaient pas collectées. L'étape 6 est ce qui distingue une chasse d'une promenade dans les données.

Un hunt qui ne trouve rien n'est **pas** un échec. Il enrichit la connaissance de l'environnement (les comportements « normaux » découverts en chemin éviteront de futurs faux positifs) et renforce la confiance dans la posture. À une condition toutefois : qu'il dise **ce qui a été regardé**, et ce qui ne pouvait pas l'être.

Pour commencer, voici dix chasses prêtes à lancer, de la plus simple à la plus exigeante. Les trois premières ne demandent aucune compétence avancée, et réservent presque toujours une surprise la première fois :

| Hypothèse | Source | Requête en une phrase |
|---|---|---|
| Un outil d'accès à distance non autorisé est installé | EDR | Programmes connus (AnyDesk, ScreenConnect…), hors liste autorisée |
| Un compte dormant a repris vie | 4624, Entra ID | Comptes sans connexion depuis 60 jours, puis actifs |
| Une tâche planifiée rare existe | 4698, EDR | Tâches présentes sur moins de trois postes |
| Un programme tourne depuis un dossier d'utilisateur | Sysmon 1 | Chemin `AppData`, `Public`, `Temp`, non signé |
| Un poste parle directement à d'autres postes | Pare-feu interne, EDR | Ports 445, 3389, 5985 entre postes |
| Un domaine tout neuf est contacté | DNS, proxy | Domaines vus pour la première fois, un seul poste |
| Une règle de messagerie cache des réponses | Audit M365 | Règles qui suppriment ou déplacent vers un dossier rare |
| Une application a trop de droits | Audit Entra ID | Autorisations `Mail.*` et `Files.*` données par un utilisateur |
| Un compte de service se comporte en humain | 4624 | Types 2 ou 10 pour un compte `svc-*` |
| L'annuaire a été copié | 4662, 4688 | Droits de réplication, `ntdsutil`, `ntds.dit` |

La méthode complète est dans [Threat hunting — introduction et méthodes](../../threat-hunting-introduction-et-methodes/index.md).

---
