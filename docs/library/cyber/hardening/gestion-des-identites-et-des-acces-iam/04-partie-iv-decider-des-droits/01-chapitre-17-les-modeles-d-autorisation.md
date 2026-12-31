---
title: Chapitre 17 — Les modèles d'autorisation
source: Cyber/05 Hardening/Identités & accès/Gestion des identités et des accès (IAM).md
note: Gestion des identités et des accès (IAM)
up:
- - Gestion des identités et des accès (IAM)
  - ../index.md
- - Partie IV — Décider des droits
  - index.md
---

Une fois la personne reconnue, il reste à dire ce qu'elle peut faire. Plusieurs façons de raisonner coexistent, et l'erreur consiste à croire qu'il faut en choisir une seule.

## 17.1 Du plus simple au plus fin

La **liste d'accès** attache à chaque ressource la liste de ceux qui peuvent l'utiliser. Elle est claire pour dix dossiers, ingérable pour dix mille.

Le **modèle à rôles**, ou *RBAC*, intercale une fonction. On ne donne plus de droits à Paul, on lui donne le rôle « acheteur ». Le modèle colle à l'organisation, se comprend et s'audite. Il se dégrade quand les cas particuliers se multiplient : acheteur France, acheteur France matières premières, acheteur France matières premières sans validation. On parle d'**explosion des rôles**, et certaines entreprises finissent par en avoir davantage que de salariés.

Le **modèle à attributs**, ou *ABAC*, remplace la liste par une règle : un acheteur peut consulter les contrats **de son pays**, **pendant ses heures de travail**, **depuis un appareil géré**. Une seule règle remplace cinquante rôles. Le revers est qu'il devient difficile de répondre à la question « qui a accès à ce contrat ? », puisque la réponse dépend du moment, et que la qualité de la décision dépend entièrement de celle des attributs. Un champ « pays » mal rempli ouvre ou ferme au hasard.

Le **modèle à relations**, ou *ReBAC*, décrit les liens entre objets : je peux lire ce document parce qu'il se trouve dans un dossier, que ce dossier appartient à un projet, et que je suis membre de ce projet. Popularisé par une publication de Google sur son système interne Zanzibar, il convient aux applications de partage et de collaboration.[^zanzibar]

## 17.2 Extraire la règle du code

Dans beaucoup d'applications, les règles d'accès sont dispersées dans des milliers de lignes de code. Personne ne peut en dresser la liste, et chaque modification exige une livraison. L'approche dite *policy as code* les rassemble dans un langage dédié, évalué par un moteur séparé. On peut alors les relire, les versionner et surtout les **tester** comme n'importe quel programme.

```text
# Politique lisible, inspirée du langage Cedar
autoriser(
    utilisateur dans Groupe::"comptabilite",
    action == "valider_paiement",
    ressource est Paiement
)
quand {
    ressource.montant <= utilisateur.plafond &&
    ressource.createur != utilisateur &&
    contexte.authentification == "resistante"
};
```


La deuxième condition mérite l'attention. En une ligne, elle interdit à quiconque de valider un paiement qu'il a lui-même créé, ce que des mois de travail sur les rôles n'auraient pas garanti.

## 17.3 Ce qu'il faut retenir pour choisir

En pratique, on mélange. Un **socle de rôles** large donne ce que tout le monde reçoit selon son métier. Des **attributs** affinent selon le pays, le site ou l'appareil. Des **demandes individuelles** à durée limitée couvrent l'exception. Ce mélange est sain tant que chacun sait dans quelle case se trouve un droit donné.

## 17.4 Vérifier l'autorisation au bon endroit

Un modèle parfait ne sert à rien si l'application oublie de le consulter. L'erreur la plus répandue des applications web consiste à masquer un bouton sans contrôler l'action correspondante. L'utilisateur ne voit pas « Supprimer », mais l'appel fonctionne pour qui sait l'écrire. Une variante consiste à changer un numéro dans une adresse, `/factures/1041` devenant `/factures/1042`, et à lire la facture du voisin. Le contrôle d'accès défaillant occupe la première place du classement des risques de l'OWASP pour les applications web.

Deux principes en protègent. La vérification se fait **côté serveur, à chaque requête**, sur l'objet précis demandé et pas seulement sur le type d'action. Et le **refus est la réponse par défaut** : ce qui n'a pas été explicitement autorisé échoue. Le cours [Sécurité applicative (AppSec)](../../securite-applicative-appsec/index.md) développe ces défauts et la manière de les tester.

Les moteurs de recherche et les assistants d'IA internes ont remis ce sujet au premier plan. Un dossier trop ouvert que personne ne trouvait reste discret. Le même dossier, indexé par un assistant qui répond à toute question, devient visible le jour de son déploiement. Avant d'ouvrir un tel outil, on corrige donc les partages « à toute l'entreprise », et l'on vérifie qu'il répond avec les droits de **celui qui demande**.

[^zanzibar]: R. Pang et al., [« Zanzibar: Google's Consistent, Global Authorization System »](https://www.usenix.org/conference/atc19/presentation/pang), USENIX ATC 2019.

---
