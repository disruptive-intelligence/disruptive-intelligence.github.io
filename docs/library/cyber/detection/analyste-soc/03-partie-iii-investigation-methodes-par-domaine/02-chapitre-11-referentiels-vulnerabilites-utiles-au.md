---
title: Chapitre 11 — Référentiels vulnérabilités utiles au SOC
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - 'Partie III — Investigation : méthodes par domaine'
  - index.md
---

CVE, CWE, CVSS, EPSS, KEV

_Quand une alerte, un indicateur ou un bulletin CTI mentionne une vulnérabilité, l'analyste SOC doit savoir exactement de quoi on parle. Ce chapitre pose les repères indispensables pour lire correctement une vulnérabilité, comprendre son niveau de risque réel, et l'intégrer dans la qualification d'incident sans confondre sévérité technique et gravité opérationnelle._

| Sigle | Question | Ce que ce n'est pas |
|---|---|---|
| **CVE** | De quelle vulnérabilité parle-t-on ? | Un score |
| **CWE** | Quel type de faiblesse ? | Une vulnérabilité précise |
| **CVSS** | Est-elle grave techniquement ? | La gravité de l'incident chez nous |
| **EPSS** | Sera-t-elle probablement exploitée dans les 30 jours ? | Une preuve d'exploitation |
| **KEV** | Est-elle exploitée dans le monde réel ? | Une preuve d'exploitation **chez nous** |

## 11.1 Pourquoi ce vocabulaire compte pour le SOC

Avant même de parler de score, il faut écarter une confusion classique. Une **CVE** n'est pas un score. Une **CWE** n'est pas une vulnérabilité exploitée. Un **CVSS** ne dit pas si l'incident est grave pour l'organisation. Un **EPSS** n'est pas une preuve d'exploitation. Une présence en **KEV**, en revanche, change fortement la lecture opérationnelle.

Au SOC, ces sigles apparaissent partout : alertes du scanner, bulletins du CERT-FR, rapports CTI, tickets de correctifs, rapports d'éditeurs, EDR, SIEM. Le problème n'est pas seulement de les connaître, mais de **savoir à quoi ils servent dans une décision**. Mal lus, ils conduisent à deux erreurs opposées. La première est de sur-réagir à une vulnérabilité « critique » que personne ne peut atteindre chez soi. La seconde, plus dangereuse, est de sous-réagir à une vulnérabilité au score moyen, mais déjà utilisée par des attaquants.

**Le SOC ne lit pas une vulnérabilité pour faire de la théorie ; il la lit pour décider quoi investiguer, quoi escalader, et quoi prioriser.**

---

## 11.2 CVE — identifier précisément la vulnérabilité

Une **CVE** est un identifiant unique attribué à une vulnérabilité connue, au format `CVE-2026-20833` : l'année, puis un numéro. Elle permet à tout le monde de parler de la même vulnérabilité, et de retrouver au même endroit l'avis de l'éditeur, la fiche du NVD, les règles de détection, les indicateurs et les éventuelles preuves de concept. C'est tout, et c'est déjà beaucoup : ce n'est ni un score, ni une preuve d'exploitation, ni une mesure de gravité.

Quand une alerte ou un bulletin mentionne une CVE, l'analyste doit pouvoir répondre à quatre questions, dans cet ordre :

1. quel produit ?
2. quelles versions ?
3. comment s'exploite-t-elle : à distance, sans compte, avec un clic ?
4. quels systèmes, chez nous, sont concernés ?

La troisième demande de lire l'avis lui-même, pas seulement son titre. Une faille qui exige un compte administrateur et une faille qui s'exploite à distance sans compte n'ont pas la même urgence, même à score proche. Il faut aussi se souvenir que le lien n'est pas d'un pour un : plusieurs CVE peuvent être corrigées par une seule mise à jour, et une seule CVE peut toucher des dizaines de produits qui embarquent le même composant.

> La CVE dit **de quelle vulnérabilité on parle**. Elle ne dit pas encore **pourquoi elle existe** ni **à quel point elle est dangereuse chez nous**.

---

## 11.3 CWE — comprendre la faiblesse sous-jacente

Une **CWE** décrit une **catégorie de faiblesse**, logicielle ou de conception : injection SQL (`CWE-89`), désérialisation (`CWE-502`), contrôle d'accès absent (`CWE-862`), débordement de tampon, utilisation d'une zone mémoire déjà libérée. La CVE désigne un cas précis, la CWE la famille à laquelle il appartient.

Pour l'analyste, l'intérêt est très concret : la famille indique **quelles traces chercher**. Plusieurs CVE différentes renvoient souvent à la même faiblesse, et des incidents distincts laissent alors des traces comparables. Celui qui a déjà enquêté sur une injection de commande dans un produit saura où regarder dans un autre, même s'il ne le connaît pas.

| CWE | Traces probables |
|---|---|
| **CWE-89** Injection SQL | Requêtes web avec `UNION`, `SELECT`, erreurs 500 en série |
| **CWE-22** Traversée de répertoires | `../` ou `%2e%2e%2f` dans l'adresse |
| **CWE-78** Injection de commande | Processus système lancé par le serveur web |
| **CWE-502** Désérialisation | Processus Java ou .NET qui lance un interpréteur |
| **CWE-287** Authentification contournée | Accès à une page d'administration sans connexion préalable |

Ce raisonnement est surtout utile les premières heures, quand une faille vient d'être publiée et qu'aucun indicateur précis ne circule encore.

**La CVE nomme le cas ; la CWE aide à comprendre le mécanisme.**

---

## 11.4 CVSS — mesurer la sévérité technique

Le **CVSS** estime la sévérité technique d'une vulnérabilité, par un score de 0 à 10. Il combine plusieurs questions :

- la **facilité** : à distance ou non, complexe ou non ;
- les **droits** nécessaires avant l'attaque ;
- l'**action d'un utilisateur**, requise ou non ;
- l'**impact** sur la confidentialité, l'intégrité et la disponibilité.

Le chiffre résume, et donc il cache. Il vaut mieux lire le **vecteur** qui l'accompagne. `AV:N/PR:N/UI:N` signifie : à distance, sans compte, sans clic de l'utilisateur. C'est cette combinaison qui permet une attaque automatique, à l'échelle d'Internet, et elle dit plus de choses que le 9.8 affiché à côté.

En enquête, le CVSS éclaire donc le **potentiel technique** d'une vulnérabilité. Il ne remplace ni l'état réel de la machine, ni la criticité de l'actif, ni l'impact sur le métier, ni la propagation observée. Le chapitre 12 montre comment l'adapter à son environnement.

**CVSS répond à “à quel point cette vulnérabilité est sévère techniquement ?”, pas à “à quel point l'incident est grave pour nous ?”**

---

## 11.5 EPSS — estimer la probabilité d'exploitation

**EPSS** estime la probabilité, de 0 à 1, qu'une vulnérabilité soit exploitée quelque part **dans les 30 prochains jours**. Il est recalculé chaque jour[^s11-epss]. Son intérêt pratique apparaît quand on trie une longue liste : deux vulnérabilités notées 9.8 peuvent avoir un EPSS de 0,02 et de 0,94. Le score de sévérité ne les distingue pas ; la probabilité d'exploitation, si, et l'on commence évidemment par la seconde.

Il sert ainsi à orienter la recherche de menaces et la surveillance, à appuyer une demande de correction rapide, et à séparer la vulnérabilité « grave sur le papier » de celle qui risque de provoquer un incident demain matin.

Trois réserves sont à garder en tête. EPSS n'est **pas** une preuve que la vulnérabilité est déjà exploitée dans votre système d'information : c'est une probabilité, pas un constat. Un EPSS bas ne protège pas d'une attaque ciblée, puisqu'il mesure ce qui se passe en général. Et comme le score évolue, il faut noter la **date** à laquelle on l'a lu.

**CVSS regarde surtout la sévérité technique ; EPSS aide à regarder la vraisemblance d'exploitation.**

---

## 11.6 KEV — savoir si la menace est déjà réelle

Une vulnérabilité présente au catalogue **KEV** de la CISA est **connue comme exploitée dans le monde réel**. On n'est plus dans l'hypothèse, mais dans la menace observée. Une CVE qui y entre change le travail du jour :

- chercher l'exploitation dans les journaux, **y compris avant** la publication ;
- demander la correction en urgence ;
- remonter toute alerte liée à cette CVE.

La première action est la plus oubliée. Une faille entre au catalogue parce que quelqu'un s'en est déjà servi, parfois depuis des semaines. Corriger aujourd'hui ferme la porte, mais ne dit pas si quelqu'un est entré hier.

L'inverse n'est pas vrai pour autant : une faille **absente** du KEV peut être exploitée malgré tout. Le catalogue suit surtout les besoins des administrations américaines, et un logiciel très utilisé en France mais peu répandu là-bas peut ne jamais y figurer.

**KEV répond à la question : “est-ce que cette vulnérabilité est déjà exploitée pour de vrai ?”**

---

## 11.7 Bien lire l'ensemble : ce que chaque référentiel apporte

Les cinq référentiels ne se concurrencent pas : chacun répond à une question, et c'est leur enchaînement qui mène à une décision.

- **CVE = identifiant**
- **CWE = cause/faiblesse**
- **CVSS = sévérité**
- **EPSS = probabilité**
- **KEV = exploitation réelle**

```mermaid
flowchart LR
    A[CVE<br/>laquelle ?] --> B[Inventaire<br/>l'avons-nous ?]
    B -->|non| Z[Clore, noter]
    B -->|oui| C[KEV, EPSS<br/>attaquée ?]
    C --> D[Exposition<br/>joignable d'Internet ?]
    D --> E[Journaux<br/>traces chez nous ?]
    E -->|oui| F[Incident]
    E -->|non| G[Correction prioritaire<br/>et surveillance]
```


La question « **l'avons-nous ?** » vient en deuxième, juste après l'identification. Elle évite la moitié du travail : rien ne sert de débattre pendant une heure du score d'une faille qui touche un produit absent du parc. Encore faut-il disposer d'un inventaire digne de confiance, ce qui explique que tant d'organisations butent précisément sur cette étape.

---

## 11.8 Ce que le SOC doit en faire concrètement

Quand une vulnérabilité apparaît dans une alerte, un ticket ou un bulletin :

1. **Identifier la CVE** concernée.
2. **Comprendre le type de faiblesse** via la CWE si pertinent.
3. **Lire le score CVSS** comme un indicateur de sévérité technique, pas comme une conclusion finale.
4. **Consulter EPSS / KEV** pour estimer la pression de menace.
5. **Croiser avec le contexte interne**, en cherchant dans l'inventaire, le scanner et l'EDR :
    - exposition Internet ou non ;
    - actif critique ou non ;
    - exploit observé ou seulement théorique ;
    - contrôles compensatoires ;
    - indices d'exploitation dans les logs.
6. **Qualifier l'incident** selon la grille IR de l'organisation.

L'avant-dernier point de cette liste interne, les indices d'exploitation, est celui qui revient vraiment au SOC. L'équipe chargée des correctifs sait si la machine est vulnérable ; seul le SOC peut dire si quelqu'un en a déjà profité. On cherche donc les traces décrites dans l'avis, en remontant **avant** la date de publication.

**Le SOC ne doit jamais raisonner sur un seul indicateur isolé.**  
Il doit croiser **référentiel vulnérabilité**, **renseignement menace** et **contexte opérationnel interne**.

---

## 11.9 Fil rouge / mise en situation SOC

> **🛡️ FALCONWATCH — Référentiels de vulnérabilités en pratique**
>
> Une alerte remonte sur un serveur exposé de Norexia, avec mention d'une CVE critique : 9.8, présente au KEV. Karim identifie la CVE, vérifie la nature de la faiblesse et lit le vecteur. La sévérité technique est élevée, c'est entendu. Mais la vraie priorité dépend de trois autres questions : le système est-il exposé, observe-t-on des traces d'exploitation, et l'actif est-il critique pour le métier ?
>
> Il vérifie la **version** : le serveur est bien concerné. Il cherche ensuite dans les journaux web les requêtes décrites dans l'avis : deux tentatives, toutes deux refusées avec un code `403`, et aucun processus anormal ensuite.
>
> Sa conclusion tient en deux lignes : tentative bloquée, pas d'intrusion visible ; correctif demandé pour le jour même, surveillance renforcée jusque-là.

---

## 11.10 Transition vers le chapitre suivant

> Connaître les référentiels ne suffit cependant pas. En investigation SOC, le point décisif n'est pas seulement de savoir qu'une vulnérabilité existe, mais de comprendre ce qu'elle représente dans l'environnement réel de l'organisation. C'est tout l'enjeu du chapitre suivant : distinguer la sévérité d'une vulnérabilité, la probabilité de son exploitation, et la gravité opérationnelle de l'incident qu'elle peut provoquer.

Pour aller plus loin, voir [Vulnerability management & intelligence](../../../vulnerabilites/vulnerability-management-intelligence/index.md).

[^s11-epss]: FIRST, [Exploit Prediction Scoring System](https://www.first.org/epss/).

---
