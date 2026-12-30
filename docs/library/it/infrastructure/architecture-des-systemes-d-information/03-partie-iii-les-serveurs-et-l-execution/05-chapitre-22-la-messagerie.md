---
title: Chapitre 22 — La messagerie
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE III — Les serveurs et l'exécution
  - index.md
---

## 22.1 À quoi ça sert

La messagerie reçoit, stocke et distribue les courriels. Elle a aussi une fonction que l'on oublie : elle sert de *moyen de récupération* pour de nombreux autres services.

## 22.2 Ce qu'il fait à la donnée

Elle la conserve pendant des années, souvent sans limite. C'est l'un des plus grands entrepôts non structurés de l'organisation : contrats, pièces jointes sensibles, mots de passe échangés par facilité, historique des décisions.

## 22.3 La dépendance croisée, et pourquoi elle est structurante

Sur un service quelconque, un utilisateur clique sur « mot de passe oublié ». Le service envoie un lien à son adresse de messagerie. Celui qui contrôle la messagerie contrôle donc la *réinitialisation* de ce service.

La messagerie est ainsi, en même temps, une voie d'entrée majeure et le point de récupération de nombreux comptes. Sa compromission est rarement limitée à elle-même. En conception, cela impose une règle : les comptes d'administration ne doivent pas dépendre de la messagerie pour leur récupération, sinon la chaîne est circulaire.

## 22.4 Deux architectures

```mermaid
flowchart TB
  subgraph A["A. Messagerie interne"]
    A0((Internet)) --> A1[Relais] --> A2[Serveur de messagerie]
  end
  subgraph B["B. Messagerie en ligne"]
    B0((Internet)) --> B1[Service du fournisseur]
    B1 -. identités synchronisées .- B2[Annuaire interne]
  end
```


La messagerie **interne** donne une maîtrise complète, et les données restent chez vous. Mais c'est un service critique à exploiter, à corriger et à sauvegarder, exposé en permanence à Internet. Les serveurs Microsoft Exchange, par exemple, ont été visés par plusieurs campagnes massives depuis 2021. La messagerie **en ligne** supprime le serveur à exploiter, au prix d'une disponibilité qui ne dépend plus de vous et d'un lien d'identités qui devient critique, comme on le verra au [§40.2](../07-partie-vii-les-architectures-modernes/02-chapitre-40-l-hybride.md#402-les-trois-liens-et-leurs-fragilites).

Le passage de l'une à l'autre ne supprime ni les données, ni la voie d'entrée, ni la dépendance croisée. Ce qui change, c'est qui exploite. Vous n'agissez plus sur l'infrastructure, mais sur la configuration, les identités et les données. Et la localisation du fournisseur, le droit auquel il est soumis et les conditions de sortie deviennent des questions d'architecture.

Dans les deux cas, trois enregistrements publics, SPF, DKIM et DMARC, permettent aux destinataires de vérifier qu'un message vient bien de vous. La fiche [SPF, DKIM, DMARC](../../../../cyber/notions/spf-dkim-dmarc.md) les explique.

## 22.5 S'il disparaît

Il n'y a plus de courriels, ce que tout le monde remarque aussitôt. Il n'y a plus de réinitialisation de mot de passe, ce qui se découvre plus tard et bloque. Et les notifications envoyées par les applications ne partent plus, si bien que des processus métier s'arrêtent en silence.

### Scénario — un processus métier s'arrête sans que personne ne le voie

Trois jours après une panne de messagerie, on découvre que des commandes n'ont pas été validées. On soupçonne les commerciaux. En réalité, le circuit de validation repose sur des notifications par courriel. Le schéma aurait dû montrer que la messagerie est une *dépendance de processus*, et pas seulement un outil. Il faut recenser les processus métier qui en dépendent, un travail rarement fait.

## 22.6 Sur un schéma

On voit en général un relais en zone démilitarisée, et un serveur ou un service en ligne derrière. Le relais est souvent le seul élément dessiné. Il le reste parfois après une migration vers le cloud : c'est l'une des anomalies du cas de synthèse A, un relais devenu inutile, toujours exposé, que plus personne ne surveille.

### Contrainte et coût

La messagerie permet de communiquer avec l'extérieur, conserve l'historique des échanges, sert de secours d'authentification et porte des notifications. Elle est aussi une voie d'entrée majeure, un volume de données dont la valeur croît sans cesse, une dépendance croisée et une cause d'arrêts silencieux.

### Vocabulaire de réunion

| Ce que vous entendrez | Ce que la personne veut dire | À vérifier |
|---|---|---|
| « On est passé sur le cloud » | La messagerie est externalisée | Le relais interne existe-t-il encore ? Est-il encore exposé ? |
| « Les mails ne partent pas » | Un envoi est bloqué | Relais, réputation ou quota ? |
| « Il a cliqué sur un lien » | Un poste ou un compte est peut-être compromis | Qu'atteignent ce poste et ce compte ? |
