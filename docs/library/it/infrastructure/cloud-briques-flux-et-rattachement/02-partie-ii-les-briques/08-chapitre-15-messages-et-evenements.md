---
title: Chapitre 15 — Messages et événements
source: IT/06 Infrastructure & architecture/Cloud/Cloud — briques, flux et rattachement.md
note: Cloud — briques, flux et rattachement
up:
- - Cloud — briques, flux et rattachement
  - ../index.md
- - Partie II — Les briques
  - index.md
---

## 15.1 Pourquoi ne pas s'appeler directement

Un client valide une commande. L'application doit prévenir le stock, la facturation, le transporteur et la messagerie. Si elle les appelle un par un, elle est aussi lente que le plus lent, et tombe avec le premier qui tombe.

Elle peut aussi déposer un message et continuer. Chacun le lira quand il pourra. On dit que les composants sont **découplés**. C'est l'une des idées les plus fécondes des architectures modernes.

## 15.2 Trois outils

Une **file** garde les messages jusqu'à ce qu'un destinataire les traite. Chacun est traité une fois, en principe. Un **sujet**, ou *topic*, distribue le même message à plusieurs abonnés. Un **flux**, comme Kafka ou Kinesis, conserve une suite d'événements ordonnés, que plusieurs lecteurs parcourent à leur rythme et peuvent relire.

## 15.3 Ce que l'on doit savoir

Un message peut arriver *deux fois*. Le destinataire doit donc supporter un doublon sans débiter deux fois un client. On retrouve l'idempotence.

Un message peut *échouer sans cesse*. On le range alors dans une **file des échecs**, ou *dead letter queue*, que quelqu'un doit surveiller. Une file des échecs jamais consultée est un cimetière de commandes perdues.

Enfin, une file qui s'allonge est un excellent signal d'alarme, bien plus parlant que l'usage d'un processeur.

## 15.4 Une commande, de bout en bout

Reprenons la commande de HELIOMED avec cette architecture. L'application enregistre la commande dans sa base et publie un seul message : « commande 4812 validée ». Quatre abonnés le reçoivent.

Le stock réserve les articles. La facturation prépare le document. Le transport crée l'étiquette. La messagerie prévient la cliente. Si le service de facturation est en panne pendant une heure, son message attend dans sa file. Les trois autres ont terminé, et la cliente ne s'aperçoit de rien. Au retour, la facturation traite son retard.

L'ajout d'un cinquième abonné, comme les statistiques, ne demande aucune modification de l'application d'origine. Voilà le vrai gain : on peut *ajouter* sans toucher à ce qui marche.

## 15.5 Le prix du découplage

Rien n'est gratuit. Le résultat n'est plus immédiat : pendant quelques secondes, le stock et la commande ne disent pas la même chose. On parle de **cohérence à terme**. L'écran doit donc annoncer « votre commande est en cours de traitement » et non « votre facture est disponible ».

L'enquête devient aussi plus difficile. Une commande perdue a pu s'arrêter à cinq endroits. On attribue donc un identifiant unique à chaque commande dès l'entrée, et chaque service l'inscrit dans ses journaux. Une seule recherche raconte alors toute l'histoire.

Enfin, l'ordre d'arrivée n'est pas garanti dans tous les services. Une annulation peut être lue avant la commande qu'elle annule. Quand l'ordre compte, on choisit une file ordonnée, moins rapide, ou l'on rend chaque message capable de se comprendre seul.

## 15.6 Quand s'en passer

Pour une petite application avec trois écrans, un appel direct suffit largement. On introduit une file quand un traitement est lent, quand un partenaire est peu fiable, quand la charge arrive par vagues ou quand plusieurs services doivent réagir au même événement. Sans l'une de ces raisons, on ajoute seulement une pièce à surveiller.
