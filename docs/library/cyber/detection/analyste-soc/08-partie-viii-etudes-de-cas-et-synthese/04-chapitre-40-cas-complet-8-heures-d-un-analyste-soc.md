---
title: 'Chapitre 40 — Cas complet : 8 heures d''un analyste SOC — la réalité du shift'
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - Partie VIII — Études de cas et synthèse
  - index.md
---

Ce cas est un format unique : une journée de travail complète, pas une investigation unique. 8 heures de poste avec des alertes banales, des fausses pistes, des doutes, et celle qui change tout. Pour chacune, il est utile de chercher le verdict **avant** de lire la suite.

**07 h 15 — Alerte « Voyage impossible » (VPN).** Un utilisateur se connecte au VPN depuis Paris à 07 h 00, puis depuis le Brésil à 07 h 12. L'analyste compare les deux connexions : même appareil enregistré, même navigateur. Au téléphone, la personne explique qu'elle utilise un VPN personnel, dont le point de sortie est au Brésil. **Verdict : faux positif** pour la compromission. Il rappelle tout de même la règle d'usage, parce qu'un VPN personnel masquerait aussi bien une vraie attaque. *Temps : 8 minutes.*

**08 h 02 — Alerte « PowerShell encodé » (serveur).** Une commande PowerShell encodée s'exécute sur un serveur de production. Le processus parent est SCCM, l'outil de déploiement, et la commande décodée installe un correctif prévu. **Verdict : vrai positif bénin.** La détection est correcte, PowerShell a bien été lancé avec une commande encodée, mais l'action est légitime. L'analyste vérifie si ce cas figure dans les exceptions de la règle ; il n'y est pas. Il en propose une, étroite : cet outil, ce compte, ce script. *Temps : 12 minutes.*

**09 h 30 — Alerte « Balayage de ports interne » (IDS).** Une machine interroge toutes les autres sur le réseau interne. La source est le scanner de vulnérabilités. L'analyste ne s'arrête pas là et vérifie que le balayage était bien **planifié** à cette heure : un attaquant qui prendrait le contrôle du scanner disposerait de la couverture idéale. Il l'était. **Verdict : vrai positif bénin.** L'exception demandée porte sur l'adresse **et** sur les plages horaires prévues. *Temps : 5 minutes.*

**10 h 45 — Alerte « Envoi volumineux » (proxy).** 2,1 Go sont partis vers Google Drive depuis un poste des ressources humaines. L'utilisatrice partage un dossier de candidatures avec un cabinet de recrutement externe, ce que sa responsable confirme. **Verdict : vrai positif bénin** du point de vue de la sécurité. Le sujet n'est pas clos pour autant, car des données personnelles partent vers un service non prévu : un signalement est adressé au délégué à la protection des données. L'analyste résiste aussi à la tentation d'exclure Google Drive de la règle, puisque c'est également un canal de vol très pratique. *Temps : 15 minutes.*

**11 h 30 — Alerte « Mimikatz détecté » (EDR).** L'EDR signale l'outil sur DC01, le contrôleur de domaine du client. **Le monde change.** L'analyste ouvre l'arbre des processus : `lsass_dump.exe`, un fichier renommé dont l'empreinte correspond à Mimikatz, a été lancé à 11 h 28 par le compte `admin-it-03`. Le parent est `cmd.exe`, lui-même lancé par `explorer.exe` ; quelqu'un a donc une session interactive ouverte sur le contrôleur. Un pivot vers les connexions montre un 4624 de type 10, du RDP, à 11 h 25, depuis WKS-ADMIN-03.

Il appelle l'administrateur concerné. « Non, ce n'est pas moi, je suis en réunion depuis 10 h. »

**Verdict : contrôleur de domaine compromis**, escalade immédiate. WKS-ADMIN-03 est isolé et le compte désactivé. Pour DC01, la décision est prise **avec** l'équipe système, car isoler un contrôleur touche tout le domaine. La journée bascule en mode incident, et les alertes en attente sont confiées à un collègue, par écrit.

**Ce que montre cette journée.** Quatre alertes bénignes pour une seule vraie, et rien dans leur titre ne permettait de le savoir d'avance. Les quarante minutes bien employées le matin ont laissé une file vide au moment où l'alerte grave est arrivée. Et l'appel téléphonique a tranché deux fois, plus vite et plus sûrement que n'importe quelle requête.

C'est aussi la réalité du métier : de longues heures calmes, traitées avec soin, puis un moment où tout s'accélère. Celui qui a bâclé les quatre premières alertes ne voit pas toujours la cinquième.

---
