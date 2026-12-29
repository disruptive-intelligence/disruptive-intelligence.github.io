---
title: Chapitre 22 — Investigation des environnements hybrides, OT et dépendances tierces
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - Partie IV — Investigation et analyse
  - index.md
---

*Trois environnements avec leurs propres règles. Les cours spécialisés les approfondissent.*

## 22.1 Investigation cloud (Microsoft 365 / Entra ID)

L'attaquant ne prend pas un serveur, il prend une **session**. On cherche :

- connexions depuis un pays, un hébergeur ou un appareil inhabituel ;
- méthode MFA ou appareil ajouté juste après ;
- règle de messagerie qui transfère, déplace ou supprime ;
- application autorisée récemment, avec accès aux e-mails ou aux fichiers ;
- rôle d'administration ajouté ;
- stratégie d'accès conditionnel modifiée, exclusion ajoutée.

Trois pièges :

- changer le mot de passe **ne coupe pas** les sessions ouvertes : il faut les révoquer ;
- révoquer les sessions **ne retire pas** une application autorisée ;
- les journaux expirent (chapitre 8).

## 22.2 Investigation OT/ICS

- **La sécurité des personnes passe avant tout.** Rien ne se redémarre sans l'accord des équipes de production.
- Peu de journaux, pas d'agent, protocoles propres au métier (Modbus, S7, OPC UA).
- L'entrée est presque toujours l'informatique classique : passerelle, serveur de rebond, poste d'ingénierie relié aux deux réseaux.

Trois questions à trancher avec les automaticiens :

1. L'attaquant a-t-il atteint les postes d'ingénierie ou la supervision ?
2. Les programmes des automates sont-ils identiques à la version de référence ?
3. Le site peut-il tourner **isolé** du reste, et combien de temps ?

## 22.3 Investigation supply chain et dépendances tierces

- **Un prestataire est compromis** : couper son accès, changer les secrets partagés, lister tout ce que ses comptes ont touché, lui demander ses journaux.
- **Une mise à jour est piégée** : version installée ? implant activé ? connexions sortantes observées ?
- **Un service en ligne est compromis** : quelles données y étaient, quelles clés d'API lui avait-on confiées ?

Le CERT-FR a une fiche réflexe pour ce cas (chapitre 4). Relire le contrat tôt : délai d'alerte, droit d'audit, remise des journaux.

## 22.4 Fil rouge — BLACKTIDE : les volets spécifiques

> **🔍 BLACKTIDE — Épisode 22**
>
> **Cloud :** l'attaquant a utilisé la session d'un admin M365, dont il avait volé le cookie sur son poste de travail. Il a créé une règle de forwarding sur la boîte mail du CFO (toutes les PJ PDF redirigées vers une adresse ProtonMail externe). La règle est active depuis J-10. Les UAL E3 (180 jours) ne montrent aucune autre manipulation M365 sur la période.
>
> **OT :** le site OIV de Fos-sur-Mer utilise un SCADA Schneider Electric pour le contrôle des réacteurs. L'investigation révèle que l'attaquant a atteint le poste d'ingénierie OT (Windows 10, connecté au réseau IT via un second adaptateur réseau — la segmentation IT/OT reposait uniquement sur un VLAN, pas sur un pare-feu physique). Le ransomware a chiffré le poste d'ingénierie mais PAS les PLC Schneider (pas de système de fichiers Windows sur les automates). L'ANSSI déploie une équipe CERT-FR spécialisée OT le lundi pour vérifier l'intégrité des configurations SCADA.
>
> **Supply chain :** GestPaie est notifié de la compromission de son poste DRH le samedi matin. Réponse : « On va regarder. » Arvantis désactive immédiatement l'accès VPN de GestPaie et demande un audit de sécurité contractuel (la clause existe dans le contrat de prestation).

---
