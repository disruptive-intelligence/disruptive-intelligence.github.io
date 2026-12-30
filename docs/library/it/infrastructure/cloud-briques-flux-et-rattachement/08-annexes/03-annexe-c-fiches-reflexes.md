---
title: Annexe C — Fiches réflexes
source: IT/06 Infrastructure & architecture/Cloud/Cloud — briques, flux et rattachement.md
note: Cloud — briques, flux et rattachement
up:
- - Cloud — briques, flux et rattachement
  - ../index.md
- - Annexes
  - index.md
---

## C.1 Avant d'ouvrir un compte cloud

- [ ] Rattachement à l'organisation, et non à une carte bancaire personnelle
- [ ] Responsable nommé, étiquettes, alerte de budget
- [ ] Compte racine protégé et rangé
- [ ] Journal d'audit envoyé vers le compte de sécurité
- [ ] Régions autorisées, accès public au stockage bloqué

## C.2 Relire un schéma d'architecture

- [ ] Où entre un visiteur ? Existe-t-il un raccourci ?
- [ ] Où entre un administrateur ? Où entre le pipeline ?
- [ ] Que peut joindre chaque brique en sortie ?
- [ ] Quelle identité utilise chaque application ?
- [ ] Quelles données, dans quelle région, avec quelle clé ?
- [ ] Que se passe-t-il si une zone tombe ? Si le compte est supprimé ?
- [ ] Où sont les journaux ?

## C.3 Une clé a fui

1. Désactiver la clé et révoquer les sessions.
2. Lire le journal d'audit dans toutes les régions.
3. Chercher ce qui a été créé ou modifié.
4. Protéger les sauvegardes et les clés de chiffrement.
5. Conserver les preuves, prévenir, puis reconstruire.

## C.4 « Je n'arrive pas à joindre le service »

1. Quel nom, depuis quelle machine, à quelle heure ?
2. Quelle adresse répond le DNS : publique ou privée ?
3. Le port répond-il ?
4. La route existe-t-elle dans les deux sens ?
5. Le groupe de sécurité autorise-t-il la source ?
6. L'identité a-t-elle le droit ? Une erreur *403* n'est pas un problème de réseau.

## C.5 Avant d'acheter un SaaS

- [ ] Fédération et second facteur, sans supplément excessif
- [ ] Suppression automatique des comptes
- [ ] Journaux disponibles et exportables
- [ ] Localisation, sous-traitants, droit applicable
- [ ] Format d'export essayé pour de vrai
- [ ] Applications tierces sous contrôle
- [ ] Conditions de fin de contrat

## C.6 Dix questions pour une réunion

1. Quel problème cherche-t-on à résoudre ?
2. Pourquoi ce modèle de service, et pas un étage au-dessus ?
3. Qui corrige, sauvegarde et surveille ?
4. Qui peut tout supprimer ?
5. Que se passe-t-il quand le fournisseur est en panne ?
6. Combien cela coûte-t-il par mois, transfert compris ?
7. Où sont les données, et quel droit s'y applique ?
8. Comment en sort-on ?
9. Comment saura-t-on qu'on a été attaqué ?
10. Qu'est-ce que l'on éteint une fois le projet terminé ?
