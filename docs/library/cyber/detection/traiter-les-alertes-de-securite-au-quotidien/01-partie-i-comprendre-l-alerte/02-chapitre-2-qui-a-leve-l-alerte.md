---
title: Chapitre 2 — Qui a levé l'alerte ?
source: Cyber/06 Détection & réponse/Détection & SOC/Traiter les alertes de sécurité au quotidien.md
note: Traiter les alertes de sécurité au quotidien
up:
- - Traiter les alertes de sécurité au quotidien
  - ../index.md
- - Partie I — Comprendre l'alerte
  - index.md
---

La première question n'est pas « est-ce grave ? » mais « **qui parle ?** ». Chaque outil voit une partie de la scène.

## Les sources du quotidien

| Source | Ce qu'elle voit | Ce qu'elle ne voit pas | Alerte typique |
|---|---|---|---|
| **Antivirus** (AV, EPP) | Fichiers connus ou ressemblants, scripts au moment de l'exécution | Le contexte : qui, avant, après | Trojan mis en quarantaine |
| **EDR** | Processus, parents, lignes de commande, connexions du poste | Les machines sans agent, le contenu des échanges chiffrés | Word lance PowerShell |
| **Passerelle de messagerie** | Expéditeur, pièces jointes, liens | Ce que l'utilisateur fait ensuite sur son poste | Phishing remis puis retiré |
| **Proxy, DNS, pare-feu, IPS** | Destinations, volumes, catégories | Le processus à l'origine de la connexion | Domaine malveillant bloqué |
| **Fournisseur d'identité** (Entra ID, AD) | Connexions, MFA, changements de compte | Le poste d'où vient la fuite du mot de passe | Voyage impossible |
| **SIEM** | Ce qu'on lui envoie, recoupé | Ce qu'on ne lui envoie pas | 50 échecs puis une réussite |
| **Utilisateur** | L'écran, le contexte, l'appel reçu | La technique | « J'ai cliqué et rien ne s'est passé » |

L'utilisateur est une vraie source. Il donne souvent en deux minutes ce que les journaux donnent en une heure.

## Dans un même agent, plusieurs modules

Une console affiche « menace bloquée » pour des mécanismes très différents. Le module qui a réagi indique **à quel moment** l'attaque a été vue.

| Module | Moment | Ce que cela suggère |
|---|---|---|
| Signature, réputation | Le fichier arrive ou est ouvert | Rien n'a forcément été exécuté |
| Protection web ou réseau (IPS) | Une connexion part ou arrive | Un processus du poste a **peut-être** déjà tourné |
| AMSI (scripts) | Un script est lu en mémoire | Quelqu'un ou quelque chose l'a lancé |
| Analyse comportementale | Un programme **est en train** d'agir | Il y a eu exécution |
| Analyse planifiée | Des jours ou des semaines après | Le fichier dormait là : depuis quand ? |
| Protection contre l'altération | On touche à l'antivirus lui-même | Administrateur maladroit ou attaquant |

!!! warning "Bloqué ne veut pas dire terminé"
    Une alerte comportementale ou IPS « bloquée » prouve que quelque chose **s'exécutait** ou **communiquait**. On cherche alors ce qui a lancé l'action, même si l'outil affiche une coche verte.
