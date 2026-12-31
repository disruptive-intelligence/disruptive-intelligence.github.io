---
title: Chapitre 23 — Identité hybride et comptes de secours
source: Cyber/08 Gouvernance & résilience/Résilience/Résilience au rançongiciel.md
note: Résilience au rançongiciel
up:
- - Résilience au rançongiciel
  - ../index.md
- - Partie V — Reconstruire l'identité
  - index.md
---

La plupart des organisations ont deux annuaires, l'un chez elles et l'autre chez un fournisseur, reliés par une synchronisation. Une attaque peut passer de l'un à l'autre dans les deux sens.

## 23.1 Un pont à deux sens

Le serveur de synchronisation lit l'annuaire local et écrit dans l'annuaire hébergé. Il possède des droits considérables des deux côtés. L'ANSSI le range parmi les machines de confiance maximale, à réinstaller lors d'une éviction. S'il est compromis, le nuage l'est aussi.

Dans l'autre sens, un administrateur du locataire hébergé peut souvent agir sur les postes et les serveurs, par les outils de gestion à distance. On a vu des attaquants chassés du réseau y revenir par la console d'administration des postes.

Deux règles simples limitent la contagion. Les comptes d'administration du service hébergé sont créés **dans** ce service et ne sont jamais synchronisés. Les comptes d'administration du domaine ne sont jamais synchronisés vers lui.

## 23.2 Quand le nuage reste debout

Il y a aussi une bonne nouvelle. Dans beaucoup d'attaques, la messagerie hébergée continue de fonctionner. La British Library a conservé sa messagerie, ses finances et sa paie, parce qu'elles se trouvaient ailleurs. Encore faut-il pouvoir s'y connecter. Si l'authentification est renvoyée vers un serveur local, ce serveur est à terre et la porte se ferme de l'intérieur.

On vérifie donc que les utilisateurs peuvent s'authentifier auprès du fournisseur **sans** aucun composant local. C'est un réglage de la synchronisation, à décider avant.

## 23.3 Les comptes bris de glace

Deux comptes, au moins, permettent d'entrer quand tout le reste a échoué. Ils sont permanents, sans lien avec une personne, exemptés des règles d'accès conditionnel qui pourraient les bloquer, protégés par une clé physique et par un mot de passe très long, rangés dans deux coffres différents. Personne ne les utilise jamais. Toute connexion déclenche une alerte immédiate.

On en prévoit pour chaque chose dont on a dressé la liste au chapitre 6 : service hébergé, console de virtualisation, îlot de sauvegarde, pare-feu, gestionnaire de noms de domaine, opérateur télécom. L'enveloppe est ouverte et essayée deux fois par an. Une enveloppe jamais ouverte contient, avec une régularité étonnante, un mot de passe périmé.

---
