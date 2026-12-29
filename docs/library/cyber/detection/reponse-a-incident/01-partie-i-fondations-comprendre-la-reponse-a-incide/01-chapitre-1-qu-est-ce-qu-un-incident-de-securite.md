---
title: Chapitre 1 — Qu'est-ce qu'un incident de sécurité
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - 'Partie I — Fondations : comprendre la réponse à incident'
  - index.md
---

## 1.1 Définition opérationnelle : événement, alerte, incident, crise

Quatre niveaux, du bruit de fond à la crise. Les confondre fait réveiller trop de monde, ou personne.

| Niveau | Définition | Exemple | Qui agit |
|---|---|---|---|
| **Événement** | Fait observable dans le système d'information | Connexion, redémarrage de service | Personne, il est journalisé |
| **Alerte** | Événement signalé comme anormal par un outil ou une personne | « PowerShell encodé sur un poste » | SOC ou exploitation |
| **Incident** | Atteinte confirmée, ou très probable, à la confidentialité, l'intégrité ou la disponibilité | Compte utilisé par un tiers | Équipe de réponse |
| **Crise** | Incident qui dépasse la capacité de réponse normale | Production arrêtée, données publiées | Direction et équipe de réponse |

Ce que le niveau déclenche :

- **la mobilisation** : qui est appelé à 2 h du matin ;
- **les processus** : plan de réponse, cellule de crise, communication ;
- **les délais légaux** : ANSSI, CNIL, assurance (chapitre 9) ;
- **les interlocuteurs** : la direction n'est pas appelée pour une alerte.

**Ne pas attendre la certitude.** Un incident très probable sur un serveur critique se traite comme un incident. On requalifie ensuite, vers le haut ou vers le bas.

> **Piège fréquent :** confondre gravité technique et gravité métier. Un malware sophistiqué sur un poste isolé sans donnée sensible reste mineur. Un simple phishing sur la messagerie du directeur financier peut coûter des millions. Il faut noter les deux.

## 1.2 Taxonomie des incidents

Classer sert à trois choses : ouvrir le bon playbook, parler le même langage, comparer les incidents dans le temps.

| Axe | Valeurs courantes |
|---|---|
| **Vecteur d'entrée** | Phishing (e-mail, SMS, voix) · vulnérabilité exploitée · identifiants volés ou réutilisés · chaîne d'approvisionnement · tiers de confiance (VPN de prestataire) · personne interne · accès physique |
| **Objectif** | Extorsion · espionnage · sabotage · fraude au virement · hacktivisme · minage de cryptomonnaie |
| **Impact** | Confidentialité · disponibilité · intégrité · réputation · réglementaire · financier |
| **Gravité** | P4 (mineur) à P1 (critique), critères en Annexe G |

Où regarder en premier ? Dans les enquêtes de Mandiant menées en 2025, les entrées les plus fréquentes étaient[^c1-mt] :

- l'**exploitation de vulnérabilités** (32 %) ;
- l'**hameçonnage vocal** (11 %) ;
- une **compromission antérieure**, souvent un accès revendu (10 %, et 30 % des cas de rançongiciel) ;
- l'e-mail de phishing ne pesait plus que 6 %.

![Barres horizontales : vulnérabilité exploitée 32 %, hameçonnage vocal 11 %, compromission antérieure 10 %, hameçonnage par e-mail 6 %](../../../../assets/reponse-a-incident-vecteurs-entree-2025.webp)

*L'exploitation d'une faille arrive loin devant. Graphique réalisé pour ce cours, données : [Mandiant, M-Trends 2026](https://cloud.google.com/blog/topics/threat-intelligence/m-trends-2026).*

## 1.3 L'incident comme révélateur systémique

Un incident est le symptôme de plusieurs défenses qui ont cédé. L'équipe a deux objectifs : résoudre celui-ci, empêcher le suivant.

| Pourquoi… | Parce que… |
|---|---|
| le phishing a-t-il fonctionné ? | Pas de MFA chez le sous-traitant, pièce jointe non filtrée |
| l'attaquant est-il resté cinq semaines ? | Alertes classées en faux positifs, comptes de service peu surveillés |
| les sauvegardes ont-elles été chiffrées ? | Même réseau, mêmes identifiants que la production |

Chaque « pourquoi » mène à une faille que l'on peut corriger. La méthode est au chapitre 38.

## 1.4 Fil rouge — BLACKTIDE : l'alerte initiale

> **🔍 BLACKTIDE — Épisode 1**
>
> Vendredi 13 mars 2026, 22h17. L'EDR CrowdStrike Falcon déployé sur le contrôleur de domaine DC01 d'Arvantis déclenche une alerte de sévérité « haute » : détection de l'exécution de `PsExec.exe` depuis le répertoire `C:\Users\svc_deploy\AppData\Local\Temp\`, couplée à une modification de GPO visant à désactiver Windows Defender (commande PowerShell `Set-MpPreference -DisableRealtimeMonitoring $true` exécutée via GPO).
>
> Karim Belkacem, analyste SOC N2 en astreinte, reçoit l'alerte sur son téléphone. Il se connecte à la console EDR depuis son domicile et vérifie : aucune opération de maintenance planifiée ce soir, le compte `svc_deploy` est un compte de service rarement utilisé, et l'exécution de PsExec depuis un répertoire temporaire est anormale. Il contacte l'administrateur d'astreinte : « Tu as lancé quelque chose sur DC01 ce soir ? » Réponse : « Non, rien du tout. »
>
> Karim qualifie : **incident confirmé**. L'activité n'est pas légitime, elle cible un contrôleur de domaine, et elle implique un outil de mouvement latéral et une tentative de désactivation des défenses. Classification initiale : P2 (majeur — compromission de serveur critique), en attente de réévaluation.
>
> Il applique la procédure d'escalade : appel à l'IR lead, Nadia Moreau. Il est 22h45.
>
> Première question que personne ne pose encore : depuis combien de temps l'attaquant est-il dans le réseau ?

[^c1-mt]: Mandiant (Google Cloud), [M-Trends 2026](https://cloud.google.com/blog/topics/threat-intelligence/m-trends-2026), 23 mars 2026. Échantillon : ses propres interventions, surtout de grandes organisations.

---
