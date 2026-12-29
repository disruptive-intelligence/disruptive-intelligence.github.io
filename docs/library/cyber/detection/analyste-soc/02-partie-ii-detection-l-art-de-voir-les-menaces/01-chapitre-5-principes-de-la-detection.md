---
title: Chapitre 5 — Principes de la détection
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - 'Partie II — Détection : l''art de voir les menaces'
  - index.md
---

## 5.1 Les approches de détection

La détection par **signature / IoC** matche des indicateurs exacts : un hash, une IP, un domaine, un pattern de fichier. C'est rapide, précis (peu de FP), mais éphémère — l'attaquant change ses IoC en quelques heures. C'est le bas de la « pyramide de la douleur », expliquée au § 5.3.

La détection **comportementale** identifie des patterns d'activité suspects indépendamment des IoC : un process tree anormal (Word qui lance un interpréteur de commandes), une séquence d'actions caractéristique (logon réseau + accès LSASS + Kerberos TGS request en rafale = credential access), un volume de données sortantes anormal. Plus résiliente que la signature, mais plus de faux positifs — le comportement « suspect » peut être légitime (un admin IT qui fait un PsExec est identique à un attaquant qui fait un PsExec).

La détection par **anomalie statistique / ML** établit une baseline d'activité normale (le comportement habituel d'un utilisateur, d'une machine, d'un flux réseau) et détecte les écarts significatifs. Utile pour le beaconing (intervalles réguliers de connexion), l'impossible travel (connexion depuis deux pays en 1 heure), et les volumes anormaux. Fragile si la baseline est mal calibrée — un utilisateur qui change de comportement légitime (nouveau projet, voyage) déclenche des alertes.

La détection par **corrélation** croise plusieurs événements faibles qui ensemble forment un signal fort. Un 4624 type 3 isolé n'est rien. Un 4624 de type 3 depuis un poste RH vers un serveur, une rafale de 4769, puis un 4648 avec le compte `svc-backup`, le tout en 10 minutes : c'est une chaîne d'attaque (mouvement latéral → Kerberoasting → utilisation de credentials volées). La corrélation est l'approche la plus puissante et la plus complexe.

Aucune approche ne remplace les autres, et un SOC utilise les quatre en même temps. Le tableau résume ce que chacune apporte, et ce qui la met en défaut :

| Approche | Cherche | Force | Faiblesse |
|---|---|---|---|
| **Signature, indicateur** | Une empreinte, une adresse, un domaine exact | Rapide, peu de bruit | L'attaquant en change en quelques heures |
| **Comportement** | Une façon de faire : Word qui lance un interpréteur de commandes | Résiste aux changements d'outils | Un administrateur fait parfois la même chose |
| **Anomalie** | Un écart à l'habitude | Voit l'inattendu | Voyage, nouveau projet, clôture comptable |
| **Corrélation** | Plusieurs signaux faibles réunis | La plus parlante | La plus difficile à maintenir |

## 5.2 Le compromis précision vs couverture

Une règle très spécifique (« certutil.exe avec l'argument -urlcache ET le parent winword.exe ») a peu de FP mais rate les variantes (l'attaquant utilise bitsadmin au lieu de certutil, ou PowerShell IWR au lieu de certutil). Une règle large (« tout processus enfant de winword.exe qui fait une connexion réseau ») couvre plus de variantes mais génère du bruit (les macros légitimes qui interrogent un serveur). L'art du detection engineer est de trouver le point d'équilibre — et d'accepter que ce point bouge dans le temps (les attaquants s'adaptent, les faux positifs changent avec l'environnement).

| Règle | Bruit | Ce qu'elle rate |
|---|---|---|
| `certutil -urlcache` lancé par Word | Très faible | La même attaque avec `bitsadmin` ou PowerShell |
| Tout programme lancé par Word qui se connecte à Internet | Moyen | Peu de choses |
| Tout programme lancé par Word | Fort | Presque rien |

Plutôt que de chercher la règle parfaite, une bonne pratique consiste à en écrire deux : **une règle étroite qui alerte**, et **une règle large qui sert à la chasse**. La première réveille quelqu'un la nuit, elle doit donc avoir raison presque à chaque fois. La seconde s'examine une fois par semaine, à tête reposée, quand trente résultats douteux ne dérangent personne.

---

## 5.3 Une question à se poser devant chaque règle

Pour estimer ce que vaut une règle, une seule question suffit le plus souvent :

> « Que devrait changer l'attaquant pour que cette règle ne voie plus rien ? »

La réponse dit combien de temps la règle restera utile :

| Si la réponse est… | La règle repose sur… | Durée de vie |
|---|---|---|
| Recompiler le fichier | Une empreinte | Quelques heures |
| Changer de serveur | Une adresse, un domaine | Quelques jours |
| Changer d'outil | Un nom ou une chaîne d'outil | Quelques semaines |
| Changer **toute sa façon de faire** | Un comportement | Des mois, des années |

C'est l'idée de la **pyramide de la douleur**. En bas, on bloque une empreinte : l'attaquant recompile son fichier en une minute et n'y pense plus. En haut, on détecte sa façon de travailler : pour échapper à la règle, il doit changer ses habitudes, ses outils et sa formation. Plus on monte, plus il souffre pour s'adapter.

Les indicateurs du bas de la pyramide ne sont pas inutiles pour autant. Ils servent surtout à chercher dans le **passé** : l'adresse découverte aujourd'hui était peut-être déjà contactée il y a trois semaines par une autre machine.

---
