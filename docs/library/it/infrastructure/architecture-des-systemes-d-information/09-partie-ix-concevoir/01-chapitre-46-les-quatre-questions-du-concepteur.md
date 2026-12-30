---
title: Chapitre 46 — Les quatre questions du concepteur
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE IX — Concevoir
  - index.md
---

## 46.1 La symétrie

| Le lecteur demande | Le concepteur demande |
|---|---|
| Qu'est-ce qui circule ? | Que doit-on servir, et à qui ? |
| Par où ? | Quelles contraintes s'imposent ? |
| Qu'est-ce qui tombe si ceci tombe ? | Qu'accepte-t-on de perdre ? |
| Où peut-on agir ? | Quels compromis assume-t-on, et les a-t-on écrits ? |

Cette symétrie a une utilité pratique. Chaque question de conception se vérifie avec la question de lecture correspondante. Une architecture que ses propres auteurs ne savent pas lire est mal conçue.

## 46.2 ① Que doit-on servir, à qui ?

On saute souvent cette question, et son absence produit les architectures les plus coûteuses. Elle en contient cinq. *Quel service métier ?* Il se formule du point de vue de l'utilisateur. *Combien d'utilisateurs, et où ?* Quarante personnes sur un site et quatre mille sur trois continents n'appellent pas la même réponse. *Quels usages, à quels moments ?* La charge est-elle régulière ou en pointes, aux heures de bureau ou en permanence ? *Quelles données, et de quelle sensibilité ?* C'est la donnée qui commande. *Qui exploitera ?* Une personne à mi-temps, ou une équipe de vingt ?

La dernière est la plus négligée et souvent la plus déterminante. Une architecture qui exige plus de compétences que l'organisation n'en possède échouera, quelle que soit sa qualité technique.

## 46.3 ② Quelles contraintes s'imposent ?

### Le vocabulaire professionnel : les exigences non fonctionnelles

Les six contraintes du [§1.4](../01-partie-i-lire-un-systeme-d-information/01-chapitre-1-pourquoi-un-systeme-d-information-resse.md#14-les-six-contraintes-qui-produisent-toute-architecture) portent un nom dans le métier : les **exigences non fonctionnelles**. Elles ne disent pas ce que fait le système, mais *dans quelles conditions* il doit le faire.

| Exigence | La question posée | Ce qui la chiffre |
|---|---|---|
| **Disponibilité** | Combien de temps peut-il être arrêté ? | La durée d'interruption tolérable |
| **Reprise** | Combien de données peut-on perdre ? | La perte de données tolérable |
| **Performance** | En combien de temps doit-il répondre ? | Temps de réponse, volume, nombre d'utilisateurs simultanés |
| **Capacité** | Jusqu'où peut-il croître ? | Nombre d'utilisateurs, volume de données |
| **Sécurité** | Que protège-t-on, et contre quoi ? | Sensibilité, exposition, obligations |
| **Maintenabilité** | Comment le fait-on évoluer ? | Fréquence des changements, possibilité d'interruption |
| **Exploitabilité** | Qui le tiendra au quotidien ? | Le nombre d'exploitants disponibles |

### Les trois durées, et pourquoi il ne faut pas les confondre

La **tolérance métier maximale** répond à la question : combien de temps puis-je supporter l'arrêt avant que cela devienne inacceptable ? Seul le métier peut le dire. Les méthodes de continuité l'appellent parfois DMIA, durée maximale d'interruption admissible, ou MTPD en anglais.

Le **RTO**, ou objectif de délai de reprise, répond à : en combien de temps visons-nous la restauration ? C'est un engagement, pris en fonction des moyens. Le **RPO**, ou objectif de perte de données, répond à : quelle quantité de données, exprimée en temps, acceptons-nous de perdre ?

Les deux premières durées sont souvent confondues, alors qu'elles peuvent différer. Le métier supporte quatre heures d'arrêt ; l'équipe s'engage sur deux heures, avec une marge choisie ; et la dernière restauration *mesurée* a pris six heures. C'est ce troisième chiffre qui dit la vérité. Un RTO de deux heures affiché sur une architecture dont la restauration n'a jamais été chronométrée est une intention, pas un engagement.

Le RPO se traduit directement en décision d'architecture :

| RPO exigé | Ce qu'il impose |
|---|---|
| 24 heures | Une sauvegarde quotidienne suffit |
| 8 heures | Trois sauvegardes par jour |
| 15 minutes | La sauvegarde continue des journaux de la base, ou une réplication asynchrone |
| Aucune perte | Une réplication synchrone, coûteuse, qui ralentit les écritures |

La dernière ligne surprend souvent. Exiger une perte nulle dégrade la performance, parce que chaque écriture doit être confirmée des deux côtés. Et la réplication ne dispense pas de sauvegardes, puisqu'elle copie aussi les erreurs.

« Il faut que ce soit fiable » n'est pas une exigence. « Une interruption de quatre heures en journée est tolérable, une perte de plus de quinze minutes de données ne l'est pas » en est une, et elle décide presque à elle seule de la présence d'une redondance.

### En pratique — la fiche de contraintes

```text
DISPONIBILITÉ   Interruption tolérable :        Perte de données tolérable :
PERFORMANCE     Temps de réponse attendu :      Volume :
COÛT            Investissement :                Budget récurrent :
SÉCURITÉ        Sensibilité des données :       Exposition nécessaire :
CONFORMITÉ      Obligations applicables :       Preuve à produire :
HISTOIRE        Existant à intégrer :           Ce qu'on ne peut pas changer :
EXPLOITATION    Personnes disponibles :         Compétences présentes :
```


Remplissez-la avec des chiffres. Une case que personne ne sait remplir est une question à poser, pas une ligne à ignorer.

## 46.4 ③ Qu'accepte-t-on de perdre ?

Concevoir, c'est choisir ce que l'on accepte de perdre. Les contraintes se contredisent, et il faut en dégrader certaines. La question n'est pas « lesquelles satisfaire ? », mais « lesquelles sacrifier, et de combien ? ».

Accepter de perdre de la *disponibilité* permet une architecture simple, peu coûteuse, tenue par une personne. Accepter de perdre de la *performance* permet d'ajouter des contrôles et du chiffrement. Dépenser davantage de *budget* permet de redonder, de segmenter et d'acquérir des compétences. Renoncer à la *simplicité* permet plus de sécurité et de disponibilité. On peut enfin renoncer à une *fonctionnalité*.

Cette dernière option est rarement envisagée, alors qu'elle règle beaucoup de problèmes. Une bonne part de la complexité vient de fonctions marginales : un accès externe pour trois personnes, un export en temps réel utilisé une fois par mois, une compatibilité que deux clients demandent encore. Y renoncer est souvent l'arbitrage le moins cher, et le moins proposé.

## 46.5 ④ Quels compromis assume-t-on, et les a-t-on écrits ?

Ce qui distingue un compromis assumé d'un compromis subi, c'est qu'il est écrit.

### En pratique — le registre des compromis

| Compromis | Privilégié | Dégradé | Conséquence acceptée | Décideur | Revoir si |
|---|---|---|---|---|---|
| Un seul serveur applicatif | Coût | Disponibilité | Interruption possible de 4 h | (nom) | Le coût de licence change |
| Pas de zone démilitarisée | Simplicité | Sécurité | Aucune, tant qu'aucun service n'est publié | (nom) | Un service devient public |

Ce registre est le vrai livrable d'une conception. Le schéma montre le résultat, le registre montre *pourquoi*. C'est lui qui permettra, dans dix ans, de répondre à la question du [chapitre 4](../01-partie-i-lire-un-systeme-d-information/04-chapitre-4-la-sedimentation.md) : pourquoi est-ce comme ça ? Sans registre, vos successeurs devront redécouvrir vos raisons, ou vous jugeront naïvement. Les équipes de développement utilisent un format voisin, l'ADR, pour *Architecture Decision Record* : une page par décision, avec le contexte, le choix et ses conséquences.
