---
title: Chapitre 18 — Pièges, faux positifs et erreurs d'investigation
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - 'Partie III — Investigation : méthodes par domaine'
  - index.md
---

Les erreurs d'investigation sont rarement dues à un manque de connaissances techniques. Elles viennent plutôt d'une supposition que personne n'a vérifiée, parce qu'elle semblait évidente. Voici les plus fréquentes, avec la façon de les éviter.

Les **fuseaux horaires** arrivent en tête. Un journal de proxy en heure de Paris et un journal de pare-feu en UTC créent un décalage fantôme d'une ou deux heures : l'effet semble précéder la cause, et l'on finit par écarter la bonne explication. La règle est de tout ramener en UTC, et de noter le fuseau de chaque source dès le départ.

Le **NAT, le proxy et le VPN** font mentir les adresses. L'adresse source vue par le pare-feu peut être celle du proxy, pas celle du poste. Il faut toujours croiser avec les journaux d'authentification ou ceux du proxy pour identifier la machine réelle. Le **DHCP** ajoute sa propre difficulté : l'adresse relevée ce matin appartenait-elle à WKS-PROD-112 au moment de l'alerte ? Seul le bail le dira.

Sur un **serveur RDS**, plusieurs utilisateurs partagent la même adresse et la même machine. Sans l'identifiant de session, on accuse la mauvaise personne.

Les **comptes de service** produisent un bruit massif, se connectent en continu et à des horaires atypiques. La tentation est de les exclure. Il vaut mieux connaître leur habitude, puis surveiller tout changement : un compte de sauvegarde qui demande soudain des tickets Kerberos pour huit services n'a plus rien de normal.

Les **scanners de vulnérabilités** (Nessus, Qualys) imitent une attaque, puisque c'est leur métier. On les déclare et on documente l'exclusion, sans cesser de surveiller le compte qu'ils utilisent : il a souvent des droits partout, ce qui en fait une cible de choix.

Le tableau récapitule ces pièges et en ajoute trois, que l'on rencontre moins souvent mais qui coûtent cher :

| Piège | Ce qui se passe | Parade |
|---|---|---|
| **Fuseaux horaires** | Un décalage d'une ou deux heures casse la chronologie | Tout en UTC, noter le fuseau de chaque source |
| **NAT, proxy, VPN** | L'adresse n'est pas celle du poste | Croiser avec le proxy ou les connexions |
| **DHCP** | L'adresse a changé de machine | Vérifier le bail à l'heure de l'alerte |
| **Serveur partagé** (RDS) | Une adresse, vingt utilisateurs | Utiliser l'identifiant de session |
| **Comptes de service** | Bruit permanent | Connaître leur habitude, alerter sur l'écart |
| **Scanners de vulnérabilités** | Ils imitent une attaque | Les déclarer, mais surveiller leur compte |
| **Outil renommé** | `svchost.exe` lancé depuis `Temp` | Regarder le chemin et l'empreinte, pas le nom |
| **Absence de résultat** | Le journal n'est pas collecté | Prouver que la source **parle** avant de conclure |
| **Champ mal nommé** | La requête ne renvoie rien | Chercher d'abord sans filtre |

**Les biais de l'enquêteur.** Le plus connu est le biais de **confirmation**. L'analyste qui pense « phishing » cesse de chercher autre chose, et ne voit plus que ce qui va dans son sens. Peut-être que le document était légitime, et l'alerte due à une macro inoffensive. La question qui protège est simple : « quel résultat me donnerait tort ? ».

L'**ancrage** consiste à garder jusqu'au bout le premier titre de l'alerte, même quand les faits s'en éloignent. L'**habitude** est plus sournoise : « cette alerte est toujours fausse ». Le jour où elle sera vraie, elle aura exactement la même tête que les autres. L'**urgence**, enfin, pousse à isoler une machine avant d'avoir relevé ce que l'isolement fera perdre.

Reste une confusion déjà rencontrée au § 10.2 : l'administrateur qui utilise PsExec légitimement. La détection est correcte, l'action est bénigne, c'est un vrai positif bénin. C'est l'**exception** qui manque, pas la règle qui est mauvaise.

**Prouver qu'une source parle.** « Aucune trace » est une phrase lourde de sens, et l'on ne devrait l'écrire qu'après avoir vérifié que les traces auraient été visibles. Trois recherches suffisent :

```text
index=sysmon host="WKS-PROD-112" earliest=-72h | timechart span=1h count
index=sysmon host="WKS-PROD-112" earliest=-72h | stats count by EventCode
index=sysmon host="WKS-PROD-112" EventCode=3 earliest=-72h | stats count
```


La première montre l'activité heure par heure, la deuxième les types d'événements reçus, la troisième un type précis dont on a besoin.

| Résultat | Conclusion permise |
|---|---|
| Des événements à chaque heure, de tous les types utiles | « Aucune trace » a un sens |
| Un trou de plusieurs heures | Poste éteint, agent arrêté, ou coupure : chercher laquelle |
| Aucun événement 3 | Le réseau n'est **pas journalisé** ici : ne rien conclure |

**Cinq phrases à ne plus écrire.** Elles sont courantes dans les tickets, et chacune affirme plus que ce que l'on sait réellement :

| Phrase | Pourquoi | À la place |
|---|---|---|
| « Le fichier est propre, VirusTotal ne dit rien » | Inconnu n'est pas sain | « Empreinte inconnue de VirusTotal » |
| « C'est bloqué, je clos » | L'objet est arrivé jusque-là | « Bloqué. Origine : lien reçu par e-mail, retiré » |
| « C'est un compte admin, c'est normal » | Cible préférée de l'attaquant | « Confirmé par la personne, opération n° … » |
| « Aucune activité suspecte » | Suspecte selon quoi ? | « Rien dans Sysmon et le proxy entre … et … » |
| « L'adresse est en France, donc OK » | Une adresse se loue | « Adresse inconnue du compte, hébergeur X » |

---
