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

Ils occupent pourtant la meilleure place possible pour un attaquant : à la frontière, avec un pied de chaque côté, et souvent un compte de l'annuaire en mémoire. Beaucoup d'incidents récents ont commencé par une faille sur l'un d'eux, exploitée quelques jours, parfois quelques heures, après sa publication.

## 50.1 Qualifier

La question se pose dans deux situations : l'enquête remonte jusqu'à l'équipement, ou bien une faille vient d'être annoncée et l'on se demande si quelqu'un l'a utilisée avant le correctif. Dans les deux cas, on cherche les mêmes signes :

- la version installée est-elle touchée par une faille **exploitée** ?
- l'interface d'administration était-elle joignable depuis Internet ?
- comptes locaux inconnus, ou créés récemment ?
- configuration modifiée : règle ouverte, tunnel ajouté, export de configuration ?
- connexions **depuis** l'équipement vers l'intérieur ? Il ne devrait presque jamais en initier.

Le dernier est souvent le plus parlant. Un pare-feu transporte les connexions des autres et n'en ouvre presque jamais lui-même vers un serveur de fichiers. S'il le fait avec le compte qui lui sert à interroger l'annuaire, le doute n'est plus permis.

## 50.2 Agir, dans cet ordre

L'ordre compte ici plus qu'ailleurs, car le geste réflexe, installer la mise à jour, efface sur beaucoup de modèles les journaux qui auraient répondu à la question.

1. **Isoler** depuis un **autre** équipement. Virtuel : mettre en pause.
2. **Copier** : instantané, ou configuration, archive de diagnostic et journaux.
3. **Réduire** : services inutiles fermés, administration retirée d'Internet.
4. **Filtrer la sortie** de l'équipement lui-même.
5. **Corriger**, ou réinstaller si l'attaquant a exécuté du code dessus.
6. **Changer tous les secrets** qu'il contenait.
7. **Chercher à l'intérieur** ce que l'attaquant a fait ensuite.

On isole depuis un **autre** équipement parce que celui-ci obéit peut-être à quelqu'un d'autre : une règle de blocage ajoutée dans son interface peut être ignorée ou retirée.

Le CERT-FR distingue deux niveaux : un **accès utilisateur** au service, et un **accès interne**, où l'attaquant exécute du code sur le boîtier. Le second est plus grave et plus difficile à expulser[^c50-rfx].

## 50.3 Les secrets oubliés

Un équipement de bordure est relié à tout : à l'annuaire pour vérifier les utilisateurs, aux autres sites, aux outils de supervision. Il conserve donc une collection de secrets que l'on ne voit jamais ensemble. Tous sont à changer :

- [ ] comptes locaux d'administration ;
- [ ] compte de service **LDAP ou Active Directory** : souvent trop puissant ;
- [ ] secret RADIUS, clés SAML ;
- [ ] clés partagées des tunnels entre sites ;
- [ ] certificats et leurs clés privées ;
- [ ] communautés SNMP, clés d'API ;
- [ ] mots de passe des utilisateurs VPN, et sessions ouvertes.

Le compte LDAP est celui qui coûte le plus cher quand on l'oublie. Il a souvent été créé administrateur du domaine le jour de l'installation, « le temps que ça marche », et personne n'y est revenu depuis.

> **Piège fréquent :** « nous avons appliqué le correctif, c'est réglé ». Le correctif ferme la porte. Il ne fait pas sortir la personne déjà entrée et ne change pas les mots de passe qu'elle a copiés.

[^c50-rfx]: CERT-FR, [Compromission d'un équipement de bordure réseau — Endiguement](https://cert.cyber.gouv.fr/fiche/CERTFR-2025-RFX-002/), août 2025.

---
