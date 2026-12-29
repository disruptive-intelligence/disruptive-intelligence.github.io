---
title: 'Chapitre 50 — Procédure : équipement de bordure compromis'
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - 'Partie IX — Passer à l''action : procédures et manipulations'
  - index.md
---

Pare-feu, passerelle VPN, routeur : ces boîtiers sont exposés, rarement surveillés, et ne portent pas d'EDR.

## 50.1 Qualifier

- la version installée est-elle touchée par une faille **exploitée** ?
- l'interface d'administration était-elle joignable depuis Internet ?
- comptes locaux inconnus, ou créés récemment ?
- configuration modifiée : règle ouverte, tunnel ajouté, export de configuration ?
- connexions **depuis** l'équipement vers l'intérieur ? Il ne devrait presque jamais en initier.

## 50.2 Agir, dans cet ordre

1. **Isoler** depuis un **autre** équipement. Virtuel : mettre en pause.
2. **Copier** : instantané, ou configuration, archive de diagnostic et journaux.
3. **Réduire** : services inutiles fermés, administration retirée d'Internet.
4. **Filtrer la sortie** de l'équipement lui-même.
5. **Corriger**, ou réinstaller si l'attaquant a exécuté du code dessus.
6. **Changer tous les secrets** qu'il contenait.
7. **Chercher à l'intérieur** ce que l'attaquant a fait ensuite.

Le CERT-FR distingue deux niveaux : un **accès utilisateur** au service, et un **accès interne**, où l'attaquant exécute du code sur le boîtier. Le second est plus grave et plus difficile à expulser[^c50-rfx].

## 50.3 Les secrets oubliés

- [ ] comptes locaux d'administration ;
- [ ] compte de service **LDAP ou Active Directory** : souvent trop puissant ;
- [ ] secret RADIUS, clés SAML ;
- [ ] clés partagées des tunnels entre sites ;
- [ ] certificats et leurs clés privées ;
- [ ] communautés SNMP, clés d'API ;
- [ ] mots de passe des utilisateurs VPN, et sessions ouvertes.

> **Piège fréquent :** « nous avons appliqué le correctif, c'est réglé ». Le correctif ferme la porte. Il ne fait pas sortir la personne déjà entrée et ne change pas les mots de passe qu'elle a copiés.

[^c50-rfx]: CERT-FR, [Compromission d'un équipement de bordure réseau — Endiguement](https://cert.cyber.gouv.fr/fiche/CERTFR-2025-RFX-002/), août 2025.

---
