---
title: Chapitre 1 — Pourquoi on met à jour
source: Cyber/07 Vulnérabilités & MCS/Maintenir dans la durée/Guide des mises à jour Windows et WSUS.md
note: Guide des mises à jour Windows et WSUS
up:
- - Guide des mises à jour Windows et WSUS
  - ../index.md
- - Partie I — Les bases
  - index.md
---

> 🧱 **Les bases**
>
> - Un **système d'exploitation** (Windows) est un logiciel de plusieurs dizaines de millions de lignes de code. Il contient forcément des erreurs.
> - Un **correctif** (*patch*, *update*) est une modification publiée par l'éditeur pour remplacer des fichiers ou des réglages défectueux.
> - Le **MCO** (maintien en condition opérationnelle) vise à ce que le système *fonctionne*. Le **MCS** (maintien en condition de sécurité) vise à ce qu'il reste *sûr* dans le temps : correctifs, configuration, suivi des vulnérabilités. Les deux se recoupent : une mise à jour est à la fois un acte de sécurité et un changement qui peut casser la production.

## 1.1 Du bug à la vulnérabilité

Un **bug** est un comportement non prévu du logiciel. Il devient une **vulnérabilité** quand quelqu'un peut l'exploiter pour obtenir quelque chose qu'il ne devrait pas avoir : exécuter du code, lire des données, obtenir des droits plus élevés, arrêter un service.

On classe généralement les vulnérabilités Windows par **effet** :

| Effet | Sigle anglais | Ce que l'attaquant obtient | Exemple d'usage |
|---|---|---|---|
| Exécution de code à distance | RCE | lancer son programme sur la machine, sans y avoir accès | entrée initiale dans le réseau |
| Élévation de privilèges | EoP | passer d'un compte utilisateur à SYSTEM ou administrateur | après une première intrusion |
| Divulgation d'information | — | lire de la mémoire, des fichiers, des secrets | préparer une autre attaque |
| Contournement de sécurité | — | désactiver une protection (SmartScreen, Secure Boot…) | rendre une attaque possible |
| Déni de service | DoS | planter un service ou la machine | interruption |
| Usurpation | — | se faire passer pour un autre (fichier, site, utilisateur) | hameçonnage, relais |

Un correctif modifie des fichiers (DLL, pilotes, exécutables), parfois des clés de registre ou des valeurs par défaut. C'est pour cela que **la protection n'est effective qu'une fois le fichier corrigé chargé en mémoire**, donc souvent après redémarrage (Ch.8).

## 1.2 Le cycle de vie d'une vulnérabilité

```mermaid
flowchart LR
    A["Découverte"] --> B["Signalement<br/>à Microsoft"]
    B --> C["Correctif préparé<br/>en secret"]
    C --> D["Patch Tuesday<br/>correctif et avis"]
    D --> E["Les attaquants<br/>comparent avant<br/>et après"]
    E --> F["Exploit<br/>disponible"]
    F --> G["Cibles : ceux qui<br/>n'ont pas installé"]
    A -. "exploitée avant<br/>le correctif : 0-day" .-> G
```


- **Divulgation coordonnée** : le chercheur prévient Microsoft, qui publie le correctif et l'avis en même temps. C'est le cas normal.
- **0-day** (*zero-day*) : la faille est exploitée **avant** que le correctif existe. Microsoft l'indique par la mention *Exploitation Detected* dans son avis.
- **n-day** : la faille est connue et corrigée, mais encore exploitable sur les machines non mises à jour. C'est le terrain principal du MCS : la plupart des vulnérabilités exploitées le sont **après** leur publication.
- **Patch diffing** : en comparant les fichiers avant et après le correctif, un attaquant voit ce qui a changé et en déduit la faille. Plus le délai est long entre publication et installation, plus le risque monte (Ch.6, *Exploit Wednesday*).

**Ce que disent les chiffres de 2026**

- **Environ une vulnérabilité exploitée sur quatre l'est avant ou le jour même de sa publication** : 23 % au premier semestre 2026 selon VulnCheck[^w1-vc]. Les trois quarts restants sont des n-days : un correctif existait.
- **Le temps d'avance du défenseur a fondu.** Dans les enquêtes de Mandiant, le délai moyen entre correctif et exploitation est devenu négatif, à environ −7 jours[^w1-mt]. C'est une moyenne, tirée par des attaques très précoces sur les équipements exposés (VPN, pare-feu).
- **Corriger prend toujours des semaines** : 43 jours en délai médian dans le rapport 2026 de Verizon, contre 32 l'année précédente[^w1-db].

La conséquence pratique : un cycle mensuel bien tenu couvre l'essentiel, mais il ne suffit pas seul. Il faut aussi une **voie d'urgence** (Ch.20) et des **mesures d'attente** (bloquer un port, désactiver un rôle) pour les jours où l'attaque précède le correctif.

La **fenêtre d'exposition** est la durée entre la publication du correctif et le moment où il est **actif** sur la machine. Réduire cette fenêtre, sans casser la production, est tout l'objet du métier.

> 💡 **Exemple — Deux cas réels qui fondent la discipline**
>
> - **MS17-010 / WannaCry** : Microsoft corrige une faille du protocole SMBv1 le 14 mars 2017. Le rançongiciel WannaCry l'exploite à grande échelle le 12 mai 2017, soit **deux mois** plus tard. Un correctif était disponible depuis huit semaines, sauf pour les systèmes déjà hors support (Windows XP, Server 2003), que Microsoft a corrigés à titre exceptionnel dans les heures qui ont suivi l'attaque.
> - **CVE-2025-59287 (WSUS)** : faille critique dans WSUS lui-même, publiée au Patch Tuesday du 14 octobre 2025 avec un correctif **incomplet**. Un code d'exploitation devient public, Microsoft publie un correctif hors calendrier le **23 octobre 2025**[^w1-oob], et des exploitations sont observées dans les heures qui suivent. Le serveur qui distribue les correctifs était lui-même la cible (Ch.19).

## 1.3 Le dilemme sécurité / stabilité

Mettre à jour vite réduit le risque d'attaque. Mais une mise à jour est aussi un **changement** non maîtrisé : Microsoft teste sur des millions de machines, pas sur *vos* applications métier, *vos* imprimantes, *vos* pilotes.

> 💡 **Exemple — Régressions réelles**
>
> - **KB5034441** (janvier 2024) : mise à jour de l'environnement de récupération (WinRE) qui échouait avec l'erreur **0x80070643** sur les machines dont la partition de récupération était trop petite. Des milliers de postes en échec « rouge » dans les rapports, pour un problème de partitionnement.
> - Les correctifs de **PrintNightmare** (2021) ont durci le spouleur d'impression et cassé l'installation de pilotes d'imprimante pour les utilisateurs non administrateurs dans beaucoup d'entreprises.
> - **Décembre 2026** : la cumulative du 8 décembre casse les appels mains libres en Bluetooth sur certains postes ; correction le 11. Les machines en hotpatch, elles, risquaient de ne plus démarrer (erreur 0xC0000428) ; correction le 14[^w1-dec]. L'histoire complète est au Ch.6.

D'où la méthode de toute équipe MCS : **tester sur un petit groupe représentatif, puis élargir** (les « anneaux », Ch.20), avec une **voie rapide** pour les failles exploitées.

## 1.4 D'où vient cette organisation : une brève histoire

Beaucoup de choses paraissent arbitraires dans les mises à jour Windows : pourquoi un mardi, pourquoi une seule mise à jour par mois, pourquoi WSUS porte un nom de service web. Un détour de quelques lignes les explique.

À la fin des années 1990, Microsoft ouvre un site, Windows Update, où chaque utilisateur vient chercher lui-même ses correctifs. Les entreprises, elles, n'ont aucun moyen de choisir ce qui s'installe. En 2002 paraît un petit serveur gratuit, *Software Update Services* (**SUS**), qui recopie les mises à jour à l'intérieur du réseau et laisse l'administrateur les approuver. Tout WSUS est déjà là.

L'année 2003 change l'échelle du problème. Le ver *Blaster* se propage en août par une faille corrigée depuis près d'un mois, et des parcs entiers tombent. Les correctifs sortaient alors n'importe quel jour, impossibles à planifier. En octobre 2003, Microsoft regroupe ses bulletins de sécurité à date fixe, le deuxième mardi du mois : c'est le **Patch Tuesday**[^w1-pt]. En 2005, **WSUS** succède à SUS, avec des groupes, des rapports et une vraie base de données.

Pendant dix ans, on installe des correctifs **un par un**, et l'on choisit. Chaque entreprise finit avec sa propre combinaison, que Microsoft n'a jamais testée. Windows 10, en 2015, tranche : une seule mise à jour **cumulative** par mois, tout ou rien. Le modèle s'étend aux versions plus anciennes en 2016. On perd la liberté de trier, on gagne un parc homogène et un numéro, l'UBR, qui dit tout.

La dernière étape est en cours. Le poste se met à jour directement depuis le cloud, l'administrateur fixe des délais plutôt que des approbations, et le *hotpatch* supprime une partie des redémarrages. WSUS est déprécié en 2024, puis absent de la version de Windows Server annoncée fin 2026.

| Date | Ce qui change | Ce qu'il en reste aujourd'hui |
|---|---|---|
| fin des années 1990 | site Windows Update | l'agent présent sur chaque machine |
| 2002 | SUS | l'idée d'approbation |
| 2003 | Patch Tuesday | le calendrier de toutes les équipes |
| 2005 | WSUS | groupes, rapports, SUSDB |
| 2015-2016 | cumulatives | une KB par version et par mois ; l'UBR |
| 2023 | format UUP dans WSUS | des téléchargements plus gros côté serveur |
| 2024-2026 | hotpatch, Autopatch, WSUS déprécié | la question du Ch.25 |

> 🧵 **Fil rouge — Lundi 5 janvier 2026**
>
> Premier jour d'Inès. Karim lui montre le tableau de bord WSUS : 96 % de conformité. « Ce chiffre ne veut rien dire tout seul, lui dit-il. Il faut savoir *96 % de quoi*, *depuis quand*, et *quelles machines manquent*. Le jour où on se fait attaquer, ce sera par les 4 %. » Le premier Patch Tuesday d'Inès tombe le **mardi 13 janvier**.

> 📌 **À retenir**
>
> - Une vulnérabilité est un bug exploitable ; un correctif ne protège qu'une fois installé **et actif** (souvent après redémarrage).
> - Trois vulnérabilités exploitées sur quatre l'ont été **après** leur publication ; pour les autres, il faut une voie d'urgence et des mesures d'attente.
> - Le métier MCS consiste à réduire la fenêtre d'exposition sans casser la production : tests progressifs + voie d'urgence.

[^w1-vc]: VulnCheck, [State of Exploitation 1H 2026](https://www.vulncheck.com/blog/state-of-exploitation-1h-2026), 28 juillet 2026 : 23,43 % des vulnérabilités exploitées ajoutées à son catalogue.
[^w1-mt]: Mandiant, [M-Trends 2026](https://cloud.google.com/blog/topics/threat-intelligence/m-trends-2026).
[^w1-db]: Verizon, *Data Breach Investigations Report 2026*, chiffres repris par [SecurityWeek](https://www.securityweek.com/verizon-dbir-2026-vulnerability-exploitation-overtakes-credential-theft-as-top-breach-vector/).
[^w1-oob]: Microsoft, [October 23, 2025, KB5070881 (Out-of-band)](https://support.microsoft.com/help/5070881). Les serveurs en hotpatch ont reçu un correctif séparé le lendemain, [KB5070893](https://support.microsoft.com/help/5070893).
[^w1-dec]: Microsoft, [KB5143899](https://support.microsoft.com/help/5143899) (11 décembre 2026) et [KB5144098](https://support.microsoft.com/help/5144098) (14 décembre 2026).
[^w1-pt]: Microsoft, [Microsoft Security Bulletin Summary for October 2003](https://learn.microsoft.com/en-us/security-updates/securitybulletinsummaries/2003/ms03-oct), premier regroupement mensuel. Sur SUS : SANS/GIAC, [Windows Update Derivatives: Focus on SUS](https://www.giac.org/paper/gsec/2811/windows-update-derivatives-focus-sus/104769).

---
