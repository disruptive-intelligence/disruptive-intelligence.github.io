---
title: Chapitre 32 — Synthèse BLACKOUT
source: Cyber/01 CTI & renseignement/Menace cyber/APT — synthèse.md
note: APT — synthèse
up:
- - APT — synthèse
  - ../index.md
- - Partie VIII — Études de cas intégrées
  - index.md
---

attribution et réponse face à l'incertitude

Synthèse du fil rouge sous forme de cas autonome — de la détection à la réponse, en passant par l'attribution.

**Détection (J+42) :** l'EDR détecte un comportement anormal sur un poste d'ingénierie OT — rundll32 avec DLL non signée et beaconing HTTPS régulier. Le CERT remonte la chaîne.

**Investigation :** reconstitution de la timeline (exploitation Ivanti J0, persistence J+3, Kerberoasting J+5, mouvement latéral J+8, pivot OT J+15, copie de schémas jusqu'à J+30, inactivité jusqu'à J+42). Collecte des artefacts (logs Sysmon, Event Logs AD, captures réseau, dump mémoire du poste OT). Analyse des TTP (mapping ATT&CK complet).

**Attribution :** acteur étatique **très probable**. Service russe en tête (GRU ou Centre 16 du FSB), confiance faible à modérée, unité non déterminée. Cluster chinois possible, non écarté. Acteur inconnu : impossible à tester. Crime : très improbable. Faux drapeau : aucun indice. Les indicateurs de révision sont écrits.

**Réponse :**

Dès le jour de la détection, le poste d'ingénierie est coupé du réseau industriel, sous le prétexte d'une maintenance. Le danger physique est ainsi écarté sans annoncer à l'intrus qu'il est découvert. Le reste est observé sans bruit, pendant six jours au maximum, le temps d'établir la liste complète des machines et des comptes touchés. Cette limite est écrite avant de commencer, sans quoi elle glisserait d'une semaine à l'autre.
Au jour J+49, tout se fait en une seule opération. On isole d'abord l'ensemble des machines au même moment, puis on désactive les comptes. Le secret central de l'annuaire, KRBTGT, est renouvelé deux fois, avec un délai entre les deux pour ne pas casser les connexions légitimes. Le VPN est remis à zéro et tous ses secrets changent, puisque l'attaquant a pu les lire. Les systèmes sont reconstruits plutôt que nettoyés.
Côté industriel, on compare le programme de chaque automate avec une copie conservée hors ligne. L'absence d'action observée ne prouve pas l'absence de modification. Cette vérification suppose qu'une copie de référence existe, ce qui est loin d'être toujours le cas.
Le signalement suit son propre calendrier. L'ANSSI est prévenue au titre du statut d'OIV et de NIS 2, avec une alerte sous 24 heures, une notification sous 72 heures et un rapport un mois plus tard. Les autorités des trois autres pays le sont aussi, ainsi que la CNIL si des données personnelles sont parties. La plainte est déposée sous 72 heures, condition de l'indemnisation par l'assurance.
Enfin, les indices sont partagés avec les autres énergéticiens dans un cercle restreint, sous la mention TLP:AMBER. Deux opérateurs répondent qu'ils observent une activité semblable. Ce partage a coûté une heure et change toute l'analyse : on ne cherche plus un attaquant intéressé par une entreprise, mais par un secteur.

**La leçon centrale :** comprendre les acteurs est indispensable pour répondre. Sans la connaissance des profils APT par pays, l'analyste face à BLACKOUT ne sait pas interpréter le pré-positionnement OT (sabotage futur ? capacité de dissuasion ? reconnaissance ?), ne sait pas calibrer l'urgence de la réponse (un acteur qui prépare un sabotage nécessite une éradication immédiate ; un acteur en pré-positionnement stratégique peut justifier une phase de surveillance contrôlée), et ne sait pas qui alerter (le signalement ANSSI déclenche des processus différents selon que l'acteur est russe, chinois, ou inconnu). Un SOC ou un IR sans connaissance des APT est aveugle — c'est la raison d'être de ce cours.

**La note finale, en un paragraphe.** *« Un acteur très probablement étatique a disposé pendant six semaines d'un accès à notre réseau, jusqu'à un poste relié à la conduite de douze postes électriques. Nous n'avons constaté aucune action sur les automates, et leurs programmes sont conformes à la référence. L'hypothèse d'un service russe est la plus vraisemblable, avec une confiance faible à modérée ; nous n'écartons pas un acteur chinois. L'accès est fermé depuis le jour J+49. Nous restons exposés à un retour, et maintenons une surveillance renforcée pendant six mois. »* Le lecteur y trouve ce qui s'est passé, ce que l'on sait, ce que l'on ignore et ce que l'on fait. Le nom de l'attaquant occupe une phrase sur cinq, et c'est sa juste place.

---
