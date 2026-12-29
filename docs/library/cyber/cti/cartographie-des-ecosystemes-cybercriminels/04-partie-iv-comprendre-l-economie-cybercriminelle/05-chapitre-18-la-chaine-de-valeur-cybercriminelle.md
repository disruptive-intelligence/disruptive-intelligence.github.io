---
title: Chapitre 18 — La chaîne de valeur cybercriminelle
source: Cyber/01 CTI & renseignement/Menace cyber/Cartographie des écosystèmes cybercriminels.md
note: Cartographie des écosystèmes cybercriminels
up:
- - Cartographie des écosystèmes cybercriminels
  - ../index.md
- - Partie IV — Comprendre l'économie cybercriminelle
  - index.md
---

## 18.1 De la conception à la conversion

La chaîne de valeur complète d'une opération ransomware typique comprend les étapes suivantes, chacune créant et captant de la valeur :

- développement de l'outil (ransomware, builder, panel) ;
- mise à disposition de la plateforme (recrutement d'affiliés, fourniture du builder) ;
- acquisition d'accès initial (campagne de phishing/infostealer, exploitation de vulnérabilité, ou achat auprès d'un IAB) ;
- compromission du réseau (élévation de privilèges, mouvement latéral, identification des actifs critiques) ;
- exfiltration de données (pour la double extorsion) ;
- déploiement du ransomware (chiffrement des systèmes) ;
- demande de rançon et négociation ;
- paiement en cryptomonnaie ;
- blanchiment (mixing, conversion, peeling chains) ;
- cash-out (exchange, OTC, mules) ;
- réinvestissement (dans l'infrastructure, les outils, et les opérations suivantes).

Toutes les étapes ne sont pas nécessaires. Dans une extorsion sans chiffrement, le déploiement du ransomware disparaît, et la négociation porte sur le seul silence de l'attaquant. L'ordre peut aussi varier, mais les deux extrémités restent les mêmes : un accès à obtenir, et de l'argent à rendre utilisable.

## 18.2 Points de concentration et points de fragilité

La chaîne de valeur révèle les points où beaucoup de valeur transite par peu d'acteurs.

Les plus concentrés sont les **hébergeurs bulletproof** dominants : une poignée de fournisseurs héberge une proportion significative de l'infrastructure malveillante mondiale. Viennent ensuite les **points de sortie vers la monnaie réelle**, où quelques plateformes et réseaux de courtiers sont utilisés de façon disproportionnée, puis les **fournisseurs de loaders et de signature de code**. Les **plateformes RaaS**, longtemps en tête de cette liste, ont vu leur concentration nettement reculer en 2026.

Ces points de concentration sont aussi les points de fragilité : si un hébergeur bulletproof majeur est déconnecté, des dizaines d'opérations sont simultanément impactées. Si un mixer est saisi (comme Chipmixer en 2023 ou Sinbad fin 2023), les acteurs doivent trouver des alternatives, ce qui prend du temps et expose les flux à davantage de traçabilité pendant la transition.

## 18.3 Fil rouge — NEXUS : la chaîne de valeur reconstituée

> **🔍 NEXUS — Épisode 17**
>
> Samira reconstitue la chaîne de valeur complète de l'attaque contre Énergis.
>
> 1. **Développement :** PhantomCrypt (opérateur RaaS) → builder v3.2
> 2. **Acquisition d'accès :** ghost_access déploie Lumma via phishing → vol de credentials → vente d'accès domain admin à kr0n0s_ops pour 12 000 $
> 3. **Compromission :** kr0n0s_ops utilise l'accès pour se déplacer latéralement vers le réseau OT
> 4. **Exfiltration :** données techniques et documents internes exfiltrés avant détection
> 5. **Déploiement :** tentative de chiffrement bloquée par l'EDR
> 6. **Extorsion :** publication sur le leak site malgré l'échec du chiffrement (les données exfiltrées suffisent pour la pression)
> 7. **Amplification :** blog de façade + canaux Telegram
>
> Le point de concentration identifié : l'hébergeur moldave héberge non seulement le C2 de cette attaque mais aussi le panel PhantomCrypt, le blog de façade, et selon les rapports CTI, 15+ autres domaines liés à des opérations RaaS distinctes. C'est un facilitateur critique, dont la perte toucherait plusieurs opérations à la fois. Reste à vérifier qu'il n'a pas de solution de repli : un hébergeur aussi exposé en a généralement une.

---
