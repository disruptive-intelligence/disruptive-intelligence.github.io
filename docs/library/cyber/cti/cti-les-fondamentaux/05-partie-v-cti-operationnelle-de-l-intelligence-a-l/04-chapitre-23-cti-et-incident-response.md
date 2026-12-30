---
title: Chapitre 23 — CTI et Incident Response
source: Cyber/01 CTI & renseignement/Menace cyber/CTI — les fondamentaux.md
note: CTI — les fondamentaux
up:
- - CTI — les fondamentaux
  - ../index.md
- - 'Partie V — CTI opérationnelle : de l''intelligence à l''action'
  - index.md
---

Le flux bidirectionnel CTI ↔ IR est le mécanisme qui rend les deux disciplines plus efficaces ensemble qu'isolément.

**En amont de l'incident :** la CTI fournit le contexte de menace que l'IR utilise pour préparer ses playbooks. « Les acteurs qui ciblent les opérateurs d'énergie utilisent typiquement T1190 (exploitation d'appliances VPN), T1574 (DLL hijacking), et T1003.006 (DCSync) — les playbooks IR doivent couvrir ces scénarios. » La CTI identifie aussi les acteurs les plus probables et leurs motivations — ce qui aide l'IR lead à cadrer la réponse (un acteur de pré-positionnement étatique nécessite une réponse différente d'un affilié RaaS).

**Pendant l'incident :** la CTI contextualise les observations de l'IR en temps réel. « Les TTP observées correspondent au cluster UNC-VOLT / profil Sandworm — anticiper les mécanismes de persistance suivants : DLL sideloading dans les répertoires d'applications, modification des ACL AD, et potentiel wiper pré-positionné. » Cette anticipation oriente l'investigation et évite les mauvaises surprises.

**Ce qu'il ne faut pas faire au milieu de la nuit.** L'équipe de réponse cherche comment contenir l'attaque, et l'analyste CTI arrive avec une théorie sur la géopolitique régionale. Mauvais moment. Pendant la crise, la CTI répond à des questions courtes : que fait ce groupe après avoir obtenu ce type d'accès ? où cache-t-il sa persistance ? efface-t-il les sauvegardes ? combien de temps avons-nous ? Et elle précise toujours si la réponse vient de cas observés ou d'une supposition. Le chapitre sur l'origine de l'attaque s'écrira la semaine suivante.

**Après l'incident :** l'IR fournit à la CTI les artefacts, les TTP observées, et les IoC. La CTI les intègre dans le profil d'acteur, met à jour les IoC dans le TIP, produit un rapport de campagne, et enrichit la base de connaissances pour les futurs incidents. Renvoi vers le cours IR de la bibliothèque pour le processus IR complet.

---
