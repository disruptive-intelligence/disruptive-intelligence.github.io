---
title: Chapitre 24 — Confinement par type d'incident
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - Partie V — Confinement, décision et préservation de preuve
  - index.md
---

Ce chapitre détaille les stratégies de confinement spécifiques aux types d'incidents les plus courants.

**Ransomware :** confinement réseau immédiat des segments touchés (priorité absolue), isolation du C2 (blocage du domaine/IP au pare-feu), protection immédiate des sauvegardes (déconnexion physique du NAS si sur le même réseau), vérification de l'intégrité des sauvegardes offline. Par défaut, on n'éteint pas les machines avant la collecte forensic, car la mémoire contient des preuves critiques ; l'exception est expliquée plus bas. Il faut aussi préserver au moins un contrôleur de domaine : sans lui, la reconstruction prendra des semaines.

**Compromission de compte / BEC :** désactivation du compte, reset du mot de passe, révocation de toutes les sessions actives, vérification des règles de forwarding email, notification aux contacts qui ont pu recevoir des emails frauduleux.

Se contenter d'un nouveau mot de passe est l'erreur la plus répandue de cette catégorie : l'attaquant garde sa session, sa règle de transfert et l'application qu'il s'est autorisée.

**Exfiltration / espionnage :** bloquer le canal d'exfiltration identifié (mais attention : l'attaquant peut avoir plusieurs canaux), évaluer si l'observation contrôlée est préférable au confinement immédiat (pour comprendre l'étendue avant de couper).

**Équipement de bordure :** isoler l'équipement, copier son état et ses journaux, puis changer tous les secrets qu'il contenait (comptes locaux, compte de liaison avec l'annuaire, certificats, clés de VPN). Appliquer le correctif et considérer l'affaire close est le scénario classique du retour de l'attaquant deux mois plus tard.

**OT :** confinement de l'interface IT/OT (coupure des passerelles de supervision, isolation du réseau OT via le pare-feu IT/OT), vérification de l'intégrité des configurations d'automates avec les ingénieurs de production. Ne JAMAIS redémarrer un automate sans validation des ingénieurs — un automate dans un état intermédiaire peut causer un accident physique.

**Supply chain :** isolation immédiate du lien avec le tiers compromis (désactivation VPN, blocage des flux réseau, révocation des API keys), notification du fournisseur.

Une fois l'accès d'un tiers coupé, il ne se rouvre pas sur simple parole. On demande ce qui a été trouvé, ce qui a été corrigé, et on rouvre avec des comptes neufs.

**Faut-il allumer, éteindre ou mettre en veille ?** La règle « ne jamais éteindre » est une bonne règle par défaut, pas une loi. Une machine virtuelle se met en pause, ou se fige dans un instantané avec sa mémoire : on ne perd rien. Une machine physique Windows peut passer en veille prolongée, ce qui écrit la mémoire sur le disque. Si ce n'est pas possible, on débranche le réseau et on la laisse allumée. Mais quand le chiffrement avance sous les yeux de l'équipe et qu'aucun autre moyen ne l'arrête, il faut **éteindre** : on perd la mémoire, on sauve des fichiers. Les données d'un serveur peuvent valoir plus que sa mémoire. Ces choix suivent la fiche du CERT-FR[^c24-rfx].

Pour retrouver l'essentiel en quelques secondes :

| Type | Premiers gestes | À ne pas faire |
|---|---|---|
| **Rançongiciel** | Couper Internet, mettre les sauvegardes hors d'atteinte, isoler, préserver un contrôleur de domaine | Restaurer trop tôt, éteindre sans réfléchir |
| **Compte ou messagerie** | Bloquer, révoquer les sessions, retirer règles et applications, prévenir les contacts | Se contenter d'un nouveau mot de passe |
| **Vol de données, espionnage** | Couper le canal connu, chercher les autres | Prévenir l'attaquant pour un gain minime |
| **Équipement de bordure** | Isoler, copier son état, changer les secrets qu'il contient | Appliquer le correctif et considérer l'affaire close |
| **Industriel (OT)** | Couper le lien avec l'informatique, passer en mode isolé, vérifier les automates | Redémarrer un automate sans la production |
| **Tiers compromis** | Couper son accès, révoquer clés et comptes | Rouvrir sur simple parole |

Les gestes détaillés sont aux chapitres 46 à 52.

[^c24-rfx]: CERT-FR, [Chiffrement ou effacement en cours — Endiguement](https://cert.cyber.gouv.fr/fiche/CERTFR-2024-RFX-002/), mesure 2.

---
