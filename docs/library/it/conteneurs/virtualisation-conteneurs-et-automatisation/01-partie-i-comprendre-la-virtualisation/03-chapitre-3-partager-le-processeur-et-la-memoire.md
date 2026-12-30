---
title: Chapitre 3 — Partager le processeur et la mémoire
source: IT/08 Conteneurs & automatisation/Virtualisation/Virtualisation, conteneurs et automatisation.md
note: Virtualisation, conteneurs et automatisation
up:
- - Virtualisation, conteneurs et automatisation
  - ../index.md
- - Partie I — Comprendre la virtualisation
  - index.md
---

## 3.1 Le processeur virtuel n'est pas un cœur

Quand on donne quatre processeurs virtuels, ou **vCPU**, à une VM, on ne lui réserve pas quatre cœurs. On lui donne le *droit* d'en utiliser jusqu'à quatre, quand ils sont libres. L'hyperviseur distribue le temps des cœurs physiques entre toutes les VM, comme un système le fait entre ses programmes.

On peut donc attribuer plus de vCPU qu'il n'existe de cœurs. C'est la **surallocation**. Elle est normale et souhaitable, puisque les machines ne travaillent pas toutes au même moment. Un rapport de trois ou quatre vCPU par cœur convient à des serveurs ordinaires. Une base de données exigeante en supporte beaucoup moins.

## 3.2 Pourquoi donner plus peut ralentir

Voici une erreur que presque tout le monde commet. Une application est lente ; on passe sa VM de 4 à 16 vCPU ; elle devient *plus* lente.

L'explication tient à la planification. Pour faire avancer une VM de seize processeurs, l'hyperviseur doit trouver seize créneaux à peu près simultanés. Sur un hôte chargé, elle attend. L'invité croit tourner, alors qu'il est en pause.

Cette attente se mesure. VMware l'appelle **CPU Ready** : le temps pendant lequel une VM était prête à travailler sans obtenir de processeur. Sous Linux, l'invité la voit sous le nom de *steal*, noté `st` dans la commande `top`. Au-delà de quelques pour cent, les utilisateurs le ressentent.

On dimensionne donc au plus juste, et l'on augmente à partir de mesures. Demander « seize processeurs, par sécurité » dégrade la machine et ses voisines.

## 3.3 La mémoire ne se partage pas aussi bien

Un cœur sert une VM pendant quelques millisecondes, puis une autre. La mémoire, elle, est *occupée* : ce qui s'y trouve doit y rester. La surallocation y est donc plus risquée.

Les hyperviseurs disposent de plusieurs astuces, du plus doux au plus brutal. Ils peuvent fusionner les pages identiques entre plusieurs VM, ce que Linux appelle **KSM**. Cette fonction est souvent désactivée entre machines différentes, car elle permet à une VM de deviner ce que contient une autre. Ils peuvent aussi gonfler un *ballon* : un pilote installé dans l'invité réclame de la mémoire, ce qui oblige ce système à libérer ce dont il a le moins besoin. L'hyperviseur récupère alors cette place. Ils peuvent enfin compresser des pages, et en dernier recours les écrire sur le disque.

Cette dernière étape est une catastrophe. Le système invité ignore que sa mémoire se trouve sur un disque ; tout devient mille fois plus lent, sans explication visible de l'intérieur.

En production, on évite donc de promettre plus de mémoire que l'on n'en a. Et l'on garde une réserve : si l'un des trois hôtes tombe, les deux autres doivent pouvoir accueillir ses machines. Un cluster rempli à 95 % n'a plus de haute disponibilité, quoi qu'en dise la brochure.

## 3.4 Un détail qui compte : NUMA

Un serveur à deux processeurs possède en réalité deux moitiés. Chaque processeur accède vite à sa propre mémoire, et plus lentement à celle de l'autre. Cette organisation s'appelle **NUMA**. Une VM plus grande qu'une moitié s'étale sur les deux et perd en vitesse. On le retient surtout pour les grosses bases de données : on préfère une VM qui tient dans un seul nœud.

## 3.5 Diagnostiquer une VM lente

La même question revient chaque semaine dans une équipe d'exploitation. On y répond dans l'ordre :

1. Les pilotes adaptés sont-ils installés dans l'invité ?
2. La VM attend-elle son processeur ? On regarde le CPU Ready ou le *steal*.
3. Sa mémoire est-elle récupérée ou écrite sur le disque par l'hôte ?
4. Quelle est la latence de son stockage ? C'est la cause la plus fréquente.
5. Un instantané oublié ralentit-il son disque ?
6. Une voisine consomme-t-elle tout ? On parle de *voisin bruyant*.

**Scénario.** Chaque nuit à deux heures, l'application de production de HELIOMED ralentit. Rien d'anormal dans la VM. Sur l'hôte, en revanche, la sauvegarde de douze machines démarre au même instant et sature le stockage. Il suffit d'étaler les horaires. La cause se trouvait *à côté*, et rien dans l'invité ne pouvait la révéler.

> **À retenir.** Une VM ne voit pas ce qui lui manque. Quand elle est lente sans raison apparente, il faut regarder l'hôte.
