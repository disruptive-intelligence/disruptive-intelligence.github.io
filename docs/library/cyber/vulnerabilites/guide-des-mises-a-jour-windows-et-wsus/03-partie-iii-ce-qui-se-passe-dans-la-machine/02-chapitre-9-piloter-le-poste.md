---
title: Chapitre 9 — Piloter le poste
source: Cyber/07 Vulnérabilités & MCS/Maintenir dans la durée/Guide des mises à jour Windows et WSUS.md
note: Guide des mises à jour Windows et WSUS
up:
- - Guide des mises à jour Windows et WSUS
  - ../index.md
- - Partie III — Ce qui se passe dans la machine
  - index.md
---

horaires, redémarrages, échéances, bande passante

> 🧱 **Les bases**
>
> - Une **stratégie** (GPO ou Intune) dit à Windows Update quand chercher, quand installer et quand redémarrer.
> - Une **échéance** (*deadline*) est le délai au bout duquel l'installation devient obligatoire ; la **période de grâce** est le délai minimal laissé à l'utilisateur avant le redémarrage forcé.
> - La **bande passante** est la quantité de données qu'un lien réseau transporte par seconde. Un site relié par un petit lien sature vite quand tous ses postes téléchargent en même temps.

Approuver un correctif ne suffit pas : il reste à le faire installer sur des machines que des gens utilisent. Trop doux, le réglage laisse des semaines de redémarrages en attente. Trop dur, il coupe une présentation client, et l'équipe reçoit l'ordre de tout désactiver. Ce chapitre explique les réglages qui font tenir l'équilibre.

## 9.1 Ce que voit l'utilisateur

Du point de vue de la personne devant l'écran, une mise à jour passe par quatre moments. D'abord rien : la recherche et le téléchargement se font en arrière-plan. Puis une notification annonce qu'un redémarrage est nécessaire, avec trois choix (redémarrer maintenant, ce soir, ou à une heure précise). Si rien n'est fait, Windows tente de redémarrer seul **en dehors des heures d'activité**. Enfin, quand l'échéance est atteinte, un dernier message non refusable apparaît quinze minutes avant le redémarrage forcé.

Sur Windows 11 22H2 et suivants, les notifications sont **discrètes par défaut** : elles sont suspendues pendant les 24 premières heures de l'attente, pour laisser à Windows une chance de redémarrer la nuit sans déranger personne. L'utilisateur peut demander à être prévenu immédiatement (*Paramètres > Windows Update > Options avancées > Me prévenir lorsqu'un redémarrage est requis*) ; ce réglage lui appartient, l'administrateur ne le contrôle pas[^w9-gpo].

## 9.2 Les heures d'activité

Les **heures d'activité** (*active hours*) sont la plage pendant laquelle Windows s'interdit de redémarrer tout seul. Par défaut, elles vont de **8 h à 17 h**, et la plage peut s'étendre à **18 heures** au maximum[^w9-restart]. Windows sait aussi les ajuster d'après l'utilisation réelle du poste ; dans la plupart des cas, laisser ce comportement est préférable à une plage imposée.

Leur limite est importante : les heures d'activité protègent **avant l'échéance, pas après**. Une fois l'échéance et la grâce dépassées, le redémarrage a lieu quelle que soit l'heure.

## 9.3 L'échéance et la période de grâce

C'est le réglage central. Il répond à deux questions distinctes : au bout de combien de jours l'installation est-elle obligatoire, et combien de temps l'utilisateur garde-t-il la main une fois l'installation faite ?

| Réglage | Compté à partir de | Rôle |
|---|---|---|
| **Échéance** (qualité ou fonctionnalités) | la **découverte** de la mise à jour par la machine | date limite d'installation et de redémarrage |
| **Période de grâce** | l'état « **redémarrage en attente** » | délai minimal laissé avant le redémarrage forcé |

Le redémarrage forcé intervient à la **plus tardive des deux dates**[^w9-dead]. La grâce protège donc les machines qui reviennent d'absence : un portable rallumé après trois semaines a dépassé son échéance depuis longtemps, mais il ne redémarre pas dans la minute.

```mermaid
flowchart LR
    A["Découverte<br/>par la machine"] --> B["Installation<br/>dès que possible"]
    B --> C["Redémarrage<br/>en attente"]
    C --> D["Essais la nuit<br/>hors heures<br/>d'activité"]
    D --> E["Échéance ET grâce<br/>dépassées"]
    E --> F["Redémarrage<br/>forcé"]
```


> 💡 **Exemple — Deux postes, une échéance de 3 jours, une grâce de 2 jours**
>
> **Poste A**, allumé tous les jours. Il découvre la cumulative mercredi, l'installe dans la journée et passe en attente de redémarrage. Échéance : samedi. Fin de grâce : vendredi. La plus tardive l'emporte : redémarrage forcé **samedi**, s'il n'a pas eu lieu une nuit avant.
>
> **Poste B**, portable éteint depuis son dernier contact avec WSUS, la semaine dernière, où il avait déjà découvert la mise à jour. Rallumé lundi, il installe et passe en attente. L'échéance est dépassée, mais la grâce court jusqu'à mercredi : redémarrage forcé **mercredi**, pas lundi à 9 h 05.

Sur Windows 11 22H2 et suivants, les réglages sont séparés en deux stratégies, une pour les mises à jour de qualité, une pour celles de fonctionnalités. Une base de départ raisonnable, à adapter après un mois d'observation :

| Population | Échéance qualité | Échéance fonctionnalités | Grâce |
|---|---|---|---|
| Groupe pilote | 1 jour | 3 jours | 1 jour |
| Postes standard | 3 jours | 7 jours | 2 jours |
| Voie d'urgence (P0) | 0 à 1 jour | sans objet | 1 jour |

Ces délais s'ajoutent à ceux des anneaux : la machine ne « découvre » la mise à jour qu'une fois celle-ci approuvée pour son groupe.

> ⚠️ **Piège — Empiler les réglages de redémarrage**
>
> Windows a accumulé en quinze ans une dizaine de stratégies de redémarrage : rappels, délais, redémarrages engagés, replanification. Plusieurs n'ont **plus d'effet sur Windows 11**, et certaines se contredisent. Microsoft recommande de choisir **une seule voie**, celle des échéances, et de laisser les autres non configurées[^w9-wus].

## 9.4 « Configurer les mises à jour automatiques »

Ce réglage plus ancien (`AUOptions`, Ch.13) fixe le comportement de base : notifier, télécharger, ou installer selon un planning. Avec la valeur **4**, on choisit un jour et une heure. `ScheduledInstallDay` vaut 0 pour « tous les jours », 1 pour dimanche, 2 pour lundi, et ainsi de suite.

Il cohabite avec les échéances d'une façon qui a changé. Jusqu'en décembre 2024, une échéance faisait ignorer complètement ce planning. Depuis la mise à jour du 10 décembre 2024, sur Windows 11 22H2 et suivants, le planning est **respecté avant l'échéance, puis ignoré après**[^w9-dead]. On peut donc demander « installe à midi », tout en gardant la garantie que rien ne traînera au-delà de la date limite.

Un réglage mérite d'être évité : *No auto-restart with logged on users for scheduled automatic updates installations*. Il promet de ne jamais redémarrer tant que quelqu'un est connecté. Or, dans la plupart des bureaux, personne ne se déconnecte : on verrouille ou on ferme le capot. Résultat, la machine ne redémarre **jamais**, et la stratégie ne se voit que dans la colonne « redémarrage en attente » du rapport.

## 9.5 Les serveurs : la décision, pas l'automatisme

Un serveur n'a pas d'utilisateur à prévenir, mais des centaines de personnes en dépendent. On y cherche l'inverse du poste : que rien ne se passe sans décision. Deux valeurs conviennent :

- **3** (télécharger et notifier) : les fichiers sont prêts, l'installation attend un administrateur ou un script ;
- **7** (télécharger, notifier l'installation **et** le redémarrage), propre à Windows Server 2016 et suivants.

L'installation est ensuite lancée dans la fenêtre de maintenance (Ch.21). Laisser la valeur 4 sur des serveurs revient à accepter qu'ils redémarrent tous à 3 h du matin, contrôleurs de domaine compris.

## 9.6 La recherche : à quel rythme la machine demande

Une machine liée à WSUS le contacte par défaut toutes les **22 heures**, moins un décalage aléatoire de 0 à 20 % destiné à éviter que tout le parc arrive en même temps. Le réglage *Automatic Updates detection frequency* change ce rythme. Descendre à 4 ou 8 heures accélère la voie d'urgence, au prix d'une charge plus forte sur le serveur ; descendre à 1 heure sur un gros parc est le plus court chemin vers une erreur 503.

Ce rythme explique un malentendu quotidien : après une approbation, **il est normal que rien ne bouge avant le lendemain**. Pour un poste donné, on peut accélérer :

```powershell
# Demander une recherche maintenant
(New-Object -ComObject Microsoft.Update.AutoUpdate).DetectNow()

# Lister ce que le poste recevrait, sans rien installer
$recherche = (New-Object -ComObject Microsoft.Update.Session).CreateUpdateSearcher()
$recherche.Search("IsInstalled=0 and IsHidden=0").Updates | Select-Object Title
```


L'ancienne commande `wuauclt /detectnow`, encore présente dans beaucoup de procédures, n'a **plus d'effet** depuis Windows 10.

## 9.7 La bande passante : BITS et Delivery Optimization

Une cumulative pèse de quelques centaines de mégaoctets à plusieurs gigaoctets. Multipliée par 200 postes derrière un lien de 50 Mb/s, elle occupe la ligne une journée entière. Windows dispose de deux mécanismes pour l'éviter.

**BITS** (*Background Intelligent Transfer Service*) télécharge en arrière-plan avec la bande passante que les autres programmes laissent libre, et reprend là où il s'était arrêté. WSUS l'utilise aussi pour ses propres téléchargements.

**Delivery Optimization** (« optimisation de la distribution ») va plus loin : les machines d'un même site **se partagent** les morceaux déjà téléchargés. Une seule va les chercher loin, les autres les prennent chez leur voisine. Chez Microsoft, 76 % du contenu distribué en interne provenait ainsi d'autres postes[^w9-do]. Le **mode de téléchargement** règle qui partage avec qui :

| Mode | Nom | Partage |
|---|---|---|
| **0** | HTTP seul | aucun ; défaut des serveurs depuis 2019 |
| **1** | LAN | machines qui sortent sur Internet par la même adresse ; **défaut des postes** |
| **2** | Groupe | machines d'un même groupe (site Active Directory, domaine, ou identifiant choisi) ; **conseillé en entreprise** |
| **3** | Internet | n'importe quel PC dans le monde ; à éviter en entreprise |
| **99** | Simple | aucun service cloud ; pour les réseaux isolés |

Le mode **2** est conseillé parce que le mode 1 se trompe dès que plusieurs sites sortent par le même accès Internet : Delivery Optimization croit alors que Nantes et Lille sont voisins et fait circuler les morceaux sur le lien qu'on voulait soulager.

Quelques conditions expliquent pourquoi le partage ne se déclenche pas toujours : les fichiers de moins de 50 Mo sont ignorés, il faut au moins 4 Go de mémoire et 32 Go de disque, et rien n'est partagé par défaut sur batterie ni à travers un VPN[^w9-doref]. Surtout, **le partage entre machines a besoin de joindre les services cloud** de Delivery Optimization, même quand les fichiers viennent de WSUS. Sur un réseau sans Internet, il faut le mode 99, et compter sur les WSUS de site.

```powershell
Get-DeliveryOptimizationStatus | Select-Object FileSize, PercentPeerCaching, DownloadMode, Status
Get-DeliveryOptimizationPerfSnapThisMonth      # total du mois : HTTP, réseau local, cache
```


On peut aussi **plafonner** le débit, en pourcentage ou en valeur, avec des plages horaires (par exemple 20 % en journée, sans limite la nuit). C'est plus sûr que de décaler les installations à la main.

Pour un site distant, l'ordre de réflexion est le suivant : le partage entre postes suffit-il ? Sinon, un **WSUS aval** sur place (Ch.18), ou, si les postes viennent chercher leurs mises à jour chez Microsoft, un **Microsoft Connected Cache**, un cache local dont le logiciel est gratuit et qui se gère depuis Azure[^w9-mcc]. **BranchCache**, l'ancien mécanisme, est déprécié : ne plus bâtir dessus.

## 9.8 Ce que l'utilisateur peut faire, et ce qu'on lui retire

Par défaut, un utilisateur peut suspendre les mises à jour, lancer une recherche et, sur un poste qui n'est pas verrouillé, interroger Microsoft directement en contournant WSUS. Les stratégies suivantes ferment ces portes :

| Stratégie | Effet |
|---|---|
| *Remove access to « Pause updates » feature* | retire le bouton de suspension |
| *Remove access to use all Windows Update features* | verrouille la page Windows Update ; la recherche automatique continue |
| *Do not connect to any Windows Update Internet locations* | interdit le recours direct à Microsoft |
| *Do not include drivers with Windows Updates* | exclut les pilotes |
| *Display options for update notifications* | réduit les notifications ; la valeur qui masque aussi les avertissements de redémarrage est réservée aux écrans d'affichage et aux bornes |

La troisième a un effet de bord : elle peut empêcher le Microsoft Store et Delivery Optimization de fonctionner. À tester sur le pilote avant de généraliser.

> ✅ **Bonne pratique — Prévenir avant de forcer**
>
> Annoncer la règle une fois, clairement : « les correctifs sont installés le midi, vous avez trois jours pour redémarrer quand vous voulez, ensuite le poste redémarre seul ». Un délai connu passe mieux qu'une notification surprise. Et le support doit savoir où l'utilisateur choisit son heure de redémarrage, parce que c'est la question qui lui sera posée.

> 🧵 **Fil rouge — Lundi 9 février 2026**
>
> L'échéance de redémarrage décidée en janvier entre en service demain, avec le Patch Tuesday. Inès l'a d'abord appliquée à l'équipe informatique, et bien lui en a pris : trois collègues n'ont vu aucune notification avant le message des quinze minutes. L'explication est dans la documentation, pas dans les journaux : les avis sont suspendus pendant 24 heures, et elle avait fixé l'échéance à un jour. Elle passe à trois jours d'échéance et deux de grâce, fait valider un message de quatre lignes par la communication interne, puis étend le réglage. Fin février, les redémarrages en attente depuis plus de sept jours sont passés de 210 à 18.

> 📌 **À retenir**
>
> - Redémarrage forcé = la plus tardive de l'échéance et de la grâce ; les heures d'activité ne protègent plus ensuite.
> - Une seule voie pour les redémarrages : les échéances. Éviter « pas de redémarrage si un utilisateur est connecté ».
> - Serveurs : `AUOptions` 3 ou 7, jamais 4.
> - Après une approbation, compter jusqu'à 22 heures avant la recherche suivante.
> - Delivery Optimization en mode Groupe (2) par site ; mode 99 sans Internet.

[^w9-gpo]: Microsoft Learn, [Use Group Policy to configure Windows Update client policies](https://learn.microsoft.com/en-us/windows/deployment/update/waas-wufb-group-policy), section *End user settings for notifications*.
[^w9-restart]: Microsoft Learn, [Manage device restarts after updates](https://learn.microsoft.com/en-us/windows/deployment/update/waas-restart).
[^w9-dead]: Microsoft Learn, [Enforce compliance deadlines for updates](https://learn.microsoft.com/en-us/windows/deployment/update/wufb-compliancedeadlines).
[^w9-wus]: Microsoft Learn, [Manage additional Windows Update settings](https://learn.microsoft.com/en-us/windows/deployment/update/waas-wu-settings).
[^w9-do]: Microsoft Learn, [What is Delivery Optimization?](https://learn.microsoft.com/en-us/windows/deployment/do/waas-delivery-optimization)
[^w9-doref]: Microsoft Learn, [Delivery Optimization reference](https://learn.microsoft.com/en-us/windows/deployment/do/waas-delivery-optimization-reference).
[^w9-mcc]: Microsoft Learn, [What is Microsoft Connected Cache?](https://learn.microsoft.com/en-us/windows/deployment/do/waas-microsoft-connected-cache).

---
