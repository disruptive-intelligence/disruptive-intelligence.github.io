---
title: Chapitre 16 — L'annuaire (Active Directory, LDAP)
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE II — Les composants d'infrastructure
  - index.md
---

Une précision de vocabulaire s'impose. Un **service d'annuaire** est le concept général : un composant qui détient des identités, des groupes et des règles. **Active Directory** en est l'implémentation la plus répandue en entreprise, et c'est elle que ce chapitre décrit, parce qu'elle rend le concept concret. Les contrôleurs, domaines, forêts, relations d'approbation et politiques dont il sera question appartiennent à ce modèle. D'autres services d'identité fonctionnent autrement : annuaires ouverts, fournisseurs d'identité en ligne comme Microsoft Entra ID, bases propres à une application. Ne transportez pas ce modèle sur eux sans vérifier. Le cours [Active Directory](../../../active-directory/active-directory/index.md) entre dans le détail.

## 16.1 À quoi ça sert

L'annuaire détient les identités, les groupes et les règles, et répond à deux questions : *qui es-tu* et *à quoi as-tu droit*.

Sans lui, chaque application possède ses propres comptes. Un salarié qui part doit être retiré de trente endroits, et il le sera de vingt-huit. La centralisation règle le problème du cycle de vie des identités, et en crée un autre : une dépendance universelle.

## 16.2 Les trois mécanismes, et pourquoi il faut les distinguer

**LDAP** interroge et modifie l'annuaire : chercher un utilisateur, lister un groupe. Sur un schéma, il apparaît avec les ports 389 ou 636. **Kerberos** authentifie : il délivre un ticket qui prouve l'identité, sans renvoyer le mot de passe à chaque service. On le dessine rarement. La **résolution de noms** permet de localiser les contrôleurs eux-mêmes, et on ne la dessine jamais.

Deux conséquences sont importantes. D'abord, LDAP n'est pas, à proprement parler, l'authentification. Certaines applications s'en servent pour vérifier un mot de passe, mais dans un domaine Active Directory, l'authentification repose principalement sur Kerberos, avec un protocole plus ancien, NTLM, que Microsoft cherche à faire disparaître. Un schéma qui ne montre qu'un flux LDAP vers l'annuaire ne montre donc pas tout.

Ensuite, un poste trouve ses contrôleurs *par la résolution de noms*. Si celle-ci est défaillante, le poste ne trouve pas l'annuaire. Le symptôme est une panne d'authentification, alors que l'annuaire fonctionne parfaitement. Voilà deux composants invisibles dont l'un dépend de l'autre : c'est l'un des diagnostics les plus difficiles de ce cours. L'horloge joue également un rôle : par défaut, Kerberos refuse un écart de plus de cinq minutes.

### Exemple — Marie ouvre un dossier partagé

Le geste dure une seconde. Son poste demande au DNS où se trouve un contrôleur. Il demande à ce contrôleur un ticket pour le serveur de fichiers, en présentant celui que Marie a obtenu le matin. Il présente ce ticket au serveur de fichiers, qui le vérifie sans rappeler le contrôleur, et y lit les groupes de Marie. Le serveur compare enfin ces groupes aux droits du dossier.

On comprend mieux un cas fréquent. Marie vient d'être ajoutée à un groupe, l'administrateur le confirme, et le dossier reste refusé. Rien n'est cassé : ses groupes ont été inscrits dans son ticket au moment de sa connexion. Elle ferme sa session, la rouvre, et tout fonctionne.

## 16.3 La cascade d'une panne

L'annuaire cesse de répondre. Sur le moment, rien ne se voit : les sessions ouvertes continuent, car les tickets déjà délivrés restent valides. Quelques minutes plus tard, les nouvelles authentifications échouent : un partage que l'on n'avait pas encore ouvert, une application à laquelle on se connecte. Au bout de quelques heures, les tickets expirent et les accès tombent un à un ; leur durée de vie est en général de dix heures. Un poste déjà utilisé peut encore ouvrir une session grâce aux identifiants gardés en cache, mais l'utilisateur n'atteint plus rien. Un nouvel utilisateur, lui, reste bloqué devant l'écran de connexion.

### Scénario — un contrôleur sur deux tombe

Certaines ouvertures de session sont lentes, la plupart fonctionnent. On accuse les postes. En réalité, les clients tentent le premier contrôleur, attendent l'expiration du délai, puis passent au second. Le schéma aurait dû dire combien il y a de contrôleurs, et s'ils se trouvent sur des hôtes différents. Il faut vérifier que la bascule est effective, et pas seulement configurée.

## 16.4 Les notions qui suffisent à raisonner

Le **contrôleur** est la machine qui répond. Un domaine fonctionne avec un seul, mais on en recommande au moins deux pour la disponibilité. Deux contrôleurs sur le même hôte de virtualisation ne constituent pas une redondance.

Le **domaine** et la **forêt** délimitent le périmètre d'une identité ; une acquisition en ajoute souvent. Le **groupe** est l'unité de droit réelle : dans un système bien tenu, on donne rarement des droits à une personne isolée. Les **politiques**, ou GPO, sont des règles appliquées automatiquement aux postes et aux utilisateurs.

La **relation d'approbation** permet à une identité d'un périmètre d'accéder à un autre. Elle est pratique, et elle a une conséquence lourde : une compromission dans le périmètre A peut devenir une compromission dans le périmètre B. Sur un schéma, une flèche entre deux annuaires mérite donc toujours deux questions : dans quel sens, et avec quelle portée ?

## 16.5 Ce qu'il fait à la donnée

Il ne la voit pas. Mais il décide qui la voit. C'est, avec la sauvegarde, l'un des composants dont la compromission a les conséquences les plus larges. L'ANSSI lui consacre pour cette raison un guide d'administration sécurisée[^c16-ad].

## 16.6 Sur un schéma

Il est dessiné comme une boîte sans aucun trait, comme sur le schéma 1.1. Tout s'y connecte, et rien ne le montre.

### Contrainte et coût

L'annuaire donne une identité unique pour de nombreux services, permet de gérer les droits par groupes et d'appliquer des règles automatiquement. Il introduit une dépendance universelle, et une compromission qui donne presque tout. Les groupes s'accumulent et se réduisent rarement tout seuls. Les politiques forment un empilement difficile à auditer. Fédérer plusieurs périmètres ouvre un chemin de propagation entre eux.

### Trois tailles — l'annuaire

Atelier Martin a un seul contrôleur, et c'est un point de rupture assumé faute de budget. HELIOMED en a deux, plus un annuaire hérité de l'acquisition de 2019 que personne n'a fusionné. Novaris a quatre forêts, en raison de sept acquisitions en quinze ans et de trois fusions jugées trop risquées. Les douze mille salariés n'y sont pour rien.

### Vocabulaire de réunion

| Ce que vous entendrez | Ce que la personne veut dire | À vérifier |
|---|---|---|
| « Ça tape l'AD » | Le composant s'appuie sur l'annuaire | Pour interroger, avec LDAP, ou pour authentifier, avec Kerberos ? |
| « Il est dans le domaine » | La machine est jointe à l'annuaire | Elle dépend donc de lui et de la résolution de noms |
| « On a un trust avec l'autre forêt » | Une relation d'approbation existe | Dans quel sens ? Depuis quand ? Qui l'a demandée ? |
| « Le DNS est sur les DC » | Deux fonctions sur les mêmes machines | Une panne, deux effets sans rapport apparent |

[^c16-ad]: ANSSI, *Recommandations relatives à l'administration sécurisée des systèmes d'information reposant sur Microsoft Active Directory*. https://messervices.cyber.gouv.fr/guides/recommandations-pour-ladministration-securisee-des-si-reposant-sur-ad
