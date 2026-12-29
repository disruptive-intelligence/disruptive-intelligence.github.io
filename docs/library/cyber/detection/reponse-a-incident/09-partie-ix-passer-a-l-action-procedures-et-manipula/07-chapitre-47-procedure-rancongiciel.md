---
title: 'Chapitre 47 — Procédure : rançongiciel'
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - 'Partie IX — Passer à l''action : procédures et manipulations'
  - index.md
---

*L'ordre suit les priorités de la fiche réflexe du CERT-FR, complétées par la suite de l'incident.*[^c47-rfx]

Un rançongiciel laisse peu de temps, et presque toutes les erreurs graves se commettent dans la première heure. La procédure est donc construite autour d'une idée simple : sauver d'abord ce qui peut encore l'être, comprendre ensuite. Chacune des étapes suivantes suppose que la précédente est faite, ou qu'une autre personne s'en occupe.

## 47.1 Reconnaître

Le premier appel est rarement clair. Quelqu'un signale que « le partage ne marche plus » ou que « les documents sont bizarres ». Plusieurs signes permettent de trancher en quelques minutes :

- fichiers renommés avec une même extension, illisibles ;
- note de rançon dans chaque dossier ou en fond d'écran ;
- alertes en rafale, serveurs lents, partages inaccessibles ;
- commandes qui suppriment les copies de volume (`vssadmin`, `wmic shadowcopy`) ;
- machines virtuelles arrêtées et fichiers `.vmdk` renommés sur l'hyperviseur.

La suppression des copies de volume mérite une attention particulière, car elle précède en général le chiffrement. Si l'alerte est vue à temps, il reste parfois quelques minutes pour agir. À l'inverse, une note de rançon sans aucun fichier chiffré existe aussi : certains groupes ne font plus que voler. On passe alors au chapitre 51.

## 47.2 Priorité absolue : dans l'heure

Cinq gestes, dans cet ordre. Le premier coupe la main de l'attaquant, les trois suivants protègent ce qui reste, le dernier est un choix par défaut.

1. **Couper Internet**, entrant et sortant, VPN compris. Décider pour les liens entre sites.
2. **Mettre les sauvegardes hors d'atteinte** : débrancher le serveur ou le stockage, retirer les supports, suspendre les tâches de sauvegarde (elles écraseraient les bonnes copies avec des fichiers chiffrés).
3. **Protéger les serveurs de fichiers non sauvegardés** : les débrancher, même s'ils semblent intacts.
4. **Isoler les machines qui chiffrent** : pause pour une machine virtuelle, veille prolongée pour un Windows physique, sinon débrancher.
5. **Éteindre en dernier recours** une machine en cours de chiffrement que rien d'autre n'arrête.

Pourquoi préférer la pause ou la veille prolongée à l'extinction ? Parce que la mémoire peut contenir la clé de chiffrement ou le programme lui-même, et qu'elle disparaît à l'arrêt. Mais ce raisonnement a une limite. Si une machine continue de détruire des fichiers et que rien d'autre ne l'arrête, on l'éteint sans regret : les données de l'organisation valent plus que la preuve.

## 47.3 Ensuite : préserver un contrôleur de domaine

Ce geste paraît secondaire au milieu de l'urgence. C'est pourtant l'un de ceux qui déterminent la durée de la crise, en jours ou en mois.

L'annuaire contient les comptes, les groupes, les droits et l'identité de chaque poste. Si tous les contrôleurs de domaine sont chiffrés et qu'aucune sauvegarde n'est utilisable, il faut le recréer entièrement, puis rattacher chaque machine une par une. On choisit donc un contrôleur sain en apparence ; un **seul** suffit. S'il est physique, on l'éteint et on le met de côté. S'il est virtuel, on exporte la machine hors de l'hyperviseur.

Il servira plus tard à reconstruire un annuaire neuf, après nettoyage (chapitre 49). On ne le rallume pas « pour voir ».

## 47.4 Arrêter la propagation

Des machines ont été isolées, et pourtant d'autres se mettent à chiffrer. Cela signifie presque toujours que l'attaquant n'agit pas machine par machine : il a détourné un outil central, qui distribue le programme à sa place. C'est cet outil qu'il faut trouver :

| Où chercher | Quoi |
|---|---|
| **Stratégies de groupe** | Créées ou modifiées ces derniers jours |
| **SYSVOL** | Scripts et exécutables récents |
| **Télédéploiement** | Paquet inconnu, tâche lancée la nuit |
| **Tâches planifiées, services** | Même nom sur de nombreuses machines |
| **Console EDR ou antivirus** | Exclusion ajoutée, politique modifiée |
| **Hyperviseur** | Connexions d'administration, SSH activé, groupe Active Directory « ESX Admins » créé |

Les deux premières lignes se vérifient rapidement depuis un poste d'administration sain :

```powershell
# Stratégies modifiées dans les 15 derniers jours
Get-GPO -All | Where-Object ModificationTime -gt (Get-Date).AddDays(-15) |
  Sort-Object ModificationTime -Descending |
  Select-Object DisplayName, Id, CreationTime, ModificationTime, Owner

# Fichiers récents dans SYSVOL
Get-ChildItem "\\$env:USERDNSDOMAIN\SYSVOL" -Recurse -File -ErrorAction SilentlyContinue |
  Where-Object LastWriteTime -gt (Get-Date).AddDays(-15) |
  Sort-Object LastWriteTime -Descending |
  Select-Object LastWriteTime, Length, FullName
```


Une stratégie créée au milieu de la nuit par un compte dont le titulaire dort ne laisse guère de doute. On la **copie** avant de la délier, car son contenu dira quel programme a été distribué, et à quelles machines.

Si aucun compte précis n'est identifié : créer un compte d'administration **neuf**, réservé à l'urgence, puis changer les mots de passe des comptes à privilèges.

## 47.5 Garder ce qui servira

Dans la précipitation, on efface facilement ce qui aurait permis de déchiffrer, de porter plainte ou d'identifier le groupe. Quelques éléments sont à mettre de côté, même quand on est certain de restaurer :

- [ ] la note de rançon ;
- [ ] un petit et un gros fichier chiffrés, avec leur version d'origine si elle existe ;
- [ ] le programme de chiffrement, dans une archive avec mot de passe ;
- [ ] la mémoire d'une machine en cours de chiffrement ;
- [ ] les journaux du pare-feu, du VPN, de l'EDR, des contrôleurs ;
- [ ] les fichiers chiffrés eux-mêmes : un outil gratuit peut sortir plus tard.

Le dernier point paraît inutile et ne l'est pas. Il arrive que des clés soient saisies par la police ou publiées des mois plus tard, et des organisations ont alors récupéré des données qu'elles croyaient perdues.

Chercher la famille sur [No More Ransom](https://www.nomoreransom.org/fr/index.html), qui propose des outils de déchiffrement gratuits. Un outil inadapté abîme les fichiers : essayer sur des **copies**.

## 47.6 Répondre aux quatre questions de la direction

Dès que le chiffrement est arrêté, la direction pose toujours les mêmes questions. Il vaut mieux les anticiper et y affecter quelqu'un, plutôt que d'improviser une réponse au téléphone :

| Question | Comment y répondre |
|---|---|
| **Peut-on restaurer ?** | Tester une sauvegarde hors réseau, mesurer la durée |
| **Des données sont-elles sorties ?** | Volumes sortants, `rclone`, archives récentes (chapitre 51) |
| **L'annuaire est-il pris ?** | Vérifications du chapitre 49 |
| **Par où sont-ils entrés ?** | VPN, équipement de bordure, compte volé, prestataire |

Tant qu'une réponse n'est pas établie, on dit quand elle le sera. « Nous saurons ce soir à 20 h si la sauvegarde est exploitable » aide davantage à décider que « normalement, oui ».

## 47.7 Rouvrir

La pression pour rouvrir commence le deuxième jour. Or une réouverture ratée coûte plus cher que l'attente : le même attaquant revient par la même porte, avec cette fois la certitude que l'organisation n'a plus de sauvegarde fraîche. Quelques conditions ne se négocient donc pas :

- Rien ne redémarre tant que la porte d'entrée n'est pas connue et fermée.
- Vérifier d'abord la passerelle Internet : version, comptes d'administration, configuration.
- Rouvrir en **liste blanche**. Un flux entrant demande un second facteur.
- Restaurer sur des systèmes réinstallés (chapitre 28).

[^c47-rfx]: CERT-FR, [Chiffrement ou effacement en cours — Endiguement](https://cert.cyber.gouv.fr/fiche/CERTFR-2024-RFX-002/), version 2, août 2025.

---
