---
title: Annexe E — Exercices corrigés
source: IT/06 Infrastructure & architecture/Cloud/Cloud — briques, flux et rattachement.md
note: Cloud — briques, flux et rattachement
up:
- - Cloud — briques, flux et rattachement
  - ../index.md
- - Annexes
  - index.md
---

## E.1 Quel modèle ?

*Une équipe veut un outil de prise de rendez-vous, sans particularité. Un développeur propose une machine virtuelle avec un logiciel libre. Votre avis ?*

**Corrigé.** Le besoin est banal, donc un SaaS vient d'abord à l'esprit. La machine virtuelle ajoute des correctifs, des sauvegardes et une surveillance, pour toujours. On compare tout de même les données traitées : si les rendez-vous révèlent un état de santé, les exigences changent et réduisent la liste des fournisseurs possibles.

## E.2 Le schéma incomplet

*Un prestataire présente un schéma : CDN, WAF, répartiteur, application, base. Il conclut que « tout passe par le WAF ». Que demandez-vous ?*

**Corrigé.** Le répartiteur accepte-t-il des connexions qui ne viennent pas du CDN ? Si oui, le WAF se contourne. On demande aussi par où entrent les administrateurs et le pipeline, absents du dessin, puis où se trouvent les journaux.

## E.3 La base injoignable

*Après la création d'un point d'accès privé, l'application du cloud fonctionne, mais les postes de Lyon reçoivent une erreur. Par où commencer ?*

**Corrigé.** Par `Resolve-DnsName` sur un poste de Lyon. L'adresse sera sans doute publique : le DNS interne ne connaît pas la zone privée. Il faut un transfert conditionnel vers le résolveur du réseau central. Ensuite seulement, on vérifie la route et le filtrage.

## E.4 La sauvegarde rassurante

*« Notre base est répliquée dans deux régions et sauvegardée chaque nuit dans le même compte. Nous sommes tranquilles. » Que manque-t-il ?*

**Corrigé.** Une suppression ou une corruption se réplique aussitôt. Une personne qui contrôle le compte peut effacer la base *et* les sauvegardes. Il faut une copie verrouillée dans un compte séparé, avec d'autres administrateurs, la clé de chiffrement correspondante, et un essai de restauration daté.

## E.5 La facture

*La facture a augmenté de 60 % en un mois. Personne n'a créé de nouveau projet. Quelles pistes, dans quel ordre ?*

**Corrigé.** On compare les deux mois par service, puis par compte et par région. Une région inhabituelle fait penser à une intrusion : on prévient la sécurité tout de suite. Une hausse du transfert oriente vers un changement de flux. Une hausse des journaux, vers un mode de débogage oublié. Une hausse du calcul, vers un ajustement automatique sans plafond ou une machine d'essai restée allumée.

## E.6 L'offre « souveraine »

*Un commercial présente une offre « 100 % souveraine, hébergée à Paris ». Quelles questions ?*

**Corrigé.** Qui possède la société, et quel droit peut l'obliger à remettre des données ? Qui peut arrêter le service ? Qui a écrit le logiciel, et que se passe-t-il sans ses mises à jour ? Ce service précis est-il qualifié, et depuis quand ? Une adresse à Paris ne répond qu'à la question de la localisation.
