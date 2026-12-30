---
title: Chapitre 25 — L'étoile, ou comment ne pas s'emmêler
source: IT/06 Infrastructure & architecture/Cloud/Cloud — briques, flux et rattachement.md
note: Cloud — briques, flux et rattachement
up:
- - Cloud — briques, flux et rattachement
  - ../index.md
- - Partie IV — Rattacher le cloud à l'existant
  - index.md
---

## 25.1 Le problème du nombre

Trois réseaux reliés deux à deux demandent trois liaisons. Dix en demandent quarante-cinq. Personne ne sait plus qui parle à qui.

La solution répandue s'appelle **hub and spoke**, le moyeu et les rayons. Un réseau central porte ce qui est commun : la liaison avec l'entreprise, le pare-feu, la résolution de noms, la sortie vers Internet. Chaque application possède son propre réseau, relié au centre seulement.

## 25.2 Ce que l'étoile apporte

Elle donne un point d'observation : les flux entre applications passent par le centre, où ils sont filtrés et enregistrés. Elle évite de répéter les équipements coûteux. Elle permet aussi d'ajouter une application en une heure, avec un modèle.

Elle a ses défauts. Le centre devient un point de passage obligé, donc une dépendance commune, parfois un goulot. L'équipe qui le gère devient aussi un goulot humain, si chaque ouverture demande trois semaines.

## 25.3 Un piège d'appairage

Relier directement deux réseaux virtuels s'appelle un **appairage**, ou *peering*. Cette relation n'est *pas transitive*. Si A est relié au centre, et le centre à B, A n'atteint pas B automatiquement. Il faut des routes explicites vers un équipement central. Beaucoup de débutants passent une journée sur ce point ; vous venez de la gagner.

## 25.4 Décider ce qui passe par le centre

Tout faire passer par le pare-feu central semble prudent. Cela ajoute un coût au gigaoctet, un délai et une dépendance. On distingue donc trois directions.

Le trafic **nord-sud**, entre l'extérieur et les applications, passe toujours par un contrôle. Le trafic **est-ouest**, entre applications, y passe quand les niveaux de sensibilité diffèrent. Le trafic **interne** à une application reste chez elle, filtré par ses groupes de sécurité.

HELIOMED avait d'abord tout envoyé au centre, y compris les échanges entre le portail et sa propre base. Le pare-feu est devenu la première ligne de dépense réseau, sans rien apporter. Le retour en arrière a pris une journée.

## 25.5 Un centre par région, et des règles écrites

Dans une organisation présente dans plusieurs régions, on construit un centre dans chacune, puis on relie les centres. On évite ainsi qu'une application parisienne dépende d'un équipement situé à Francfort.

Les règles du pare-feu central sont décrites par du code, dans un dépôt. Une équipe d'application propose son ouverture par une demande de modification : la source, la destination, le port, la raison, la date de fin. Un contrôle automatique refuse les règles trop larges. Une personne relit. L'ouverture prend une heure au lieu de trois semaines, et le goulot humain disparaît sans perte de contrôle.

## 25.6 Quand l'étoile est inutile

Avec deux applications et aucune liaison vers l'entreprise, une étoile est une dépense de prestige. Un réseau par application, des points d'accès privés et une bonne gestion des identités suffisent. On garde simplement un plan d'adressage propre, pour pouvoir ajouter un centre plus tard sans tout renuméroter.
