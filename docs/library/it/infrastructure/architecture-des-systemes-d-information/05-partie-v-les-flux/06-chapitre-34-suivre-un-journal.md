---
title: Chapitre 34 — Suivre un journal
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Architecture des systèmes d'information.md
note: Architecture des systèmes d'information
up:
- - Architecture des systèmes d'information
  - ../index.md
- - PARTIE V — Les flux
  - index.md
---

C'est le flux d'exploitation par excellence. Sa rupture n'arrête aucun service : elle rend aveugle.

## 34.1 D'où naît un journal, et ce que chacun voit

| Source | Ce qu'elle voit | Ce qu'elle ne voit pas |
|---|---|---|
| **Poste** | Les processus, l'activité de la session | Ce qui se passe ensuite sur le réseau |
| **Pare-feu** | Ce qui le traverse et ce qu'il refuse | Le contenu, sauf inspection |
| **Proxy** | Les destinations, et le contenu s'il est déchiffré | Ce qui ne passe pas par lui |
| **Serveur web** | Les requêtes reçues | L'adresse réelle du client, si un reverse proxy est devant |
| **Applicatif** | Les actions métier et les autorisations | Ce qui se passe sous lui |
| **Base** | Les requêtes, parfois les données lues | L'utilisateur final, si l'applicatif utilise un compte unique |
| **Annuaire** | Les authentifications | Ce qui est fait après |

## 34.2 La perte d'identité en chemin

Voici le problème le plus structurant du chapitre. Marie consulte un dossier. Quatre journaux enregistrent l'action, chacun à sa manière :

```text
Reverse proxy    marie.durand a demandé /dossiers/4821
Web           [adresse du reverse proxy] a demandé /dossiers/4821
Applicatif    marie.durand a consulté le dossier 4821
Base          svc_app a exécuté SELECT ...
```


Le serveur web a noté l'adresse du reverse proxy, et non celle de Marie. La base a noté le compte de service. Seul l'applicatif relie l'utilisatrice à l'action métier.

Remonter d'une requête en base jusqu'à une personne oblige donc à traverser plusieurs journaux, et suppose qu'ils partagent la même heure. C'est pour cela que la synchronisation d'horloge compte parmi les flux de dépendance.

Deux mécanismes atténuent le problème. Un reverse proxy peut transmettre l'adresse d'origine dans un en-tête, souvent `X-Forwarded-For` ; il ne faut lui faire confiance que s'il vient de votre propre reverse proxy, car un client peut en fabriquer un. Une application peut aussi propager l'identité de l'utilisateur, ou un identifiant de requête, jusqu'à la base. Les deux se configurent, et l'on ne peut pas supposer qu'ils sont actifs.

## 34.3 Le chemin d'un journal

```mermaid
flowchart TB
  A["1. Production<br/>le composant écrit"] --> B["2. Stockage local<br/>effacé après quelques jours"]
  B --> C["3. Transport<br/>parfois en clair"]
  C --> D["4. Collecte<br/>mise en forme, horodatage"]
  D --> E["5. Conservation<br/>pour une durée définie, ou non"]
  E --> F["6. Exploitation<br/>recherche, alerte, corrélation"]
```


Un journal se perd en trois points. **Au transport** : si l'envoi échoue, la rotation locale finit par effacer les fichiers. **À la collecte** : un format non reconnu est bien reçu, mais inexploitable ; le volume paraît correct, et la recherche ne trouve rien. **À la conservation** : une durée trop courte ne se remarque qu'au moment d'enquêter.

Le premier est le plus pernicieux. Une chaîne de collecte cassée ne produit aucun signal, car l'absence de journaux ressemble exactement à l'absence d'activité. La protection consiste à surveiller le volume reçu *par source*, et à alerter quand il s'effondre.

Le troisième est le plus coûteux. Une intrusion peut être découverte des mois après son début, alors que les journaux ont disparu. L'ANSSI a publié un guide sur l'architecture d'un système de journalisation[^c34-anssi]. Pour les données personnelles, la CNIL recommande en général de conserver les journaux entre six mois et un an, sauf obligation ou besoin particulier[^c34-cnil].

### Scénario — l'enquête porte sur une période dont il ne reste rien

On découvre une compromission qui date de quatre mois. On veut consulter les journaux. Mais ils ne sont conservés que 90 jours. Le schéma aurait dû indiquer la durée de conservation de chaque source. Il faut l'aligner sur les délais de détection que l'on constate, et pas seulement sur le prix du stockage.

## 34.4 Ce que la journalisation dit de l'architecture

Une observation vaut méthode :

> **Un composant peut produire un journal utile s'il est en position de savoir quelque chose.**

Il y a deux façons de l'être. Un composant peut se trouver **sur un chemin** : il sait ce qui le traverse. C'est le cas du pare-feu, du proxy ou du routeur. Il peut aussi se trouver **à l'origine d'une décision** : il sait ce qu'il a décidé, sans que rien ne le traverse. C'est le cas d'une application qui autorise ou refuse, d'un poste qui lance un processus, d'un annuaire qui valide une identité.

La seconde position échappe à ceux qui ne pensent qu'en points de passage. Une application qui écrit « Marie a exporté 4 000 lignes » produit un événement métier qu'aucun équipement réseau ne peut fournir.

Devant chaque composant, posez donc une seule question : *est-il en position de savoir quelque chose que personne d'autre ne sait ?* S'il sait et qu'il journalise, tout va bien. S'il ne sait rien, il n'y a pas de journal à en attendre. S'il sait et qu'il ne journalise pas, vous tenez un angle mort structurel, le cas le plus grave. Beaucoup d'applications métier sont dans cette situation : elles connaissent l'utilisateur et l'action, et n'écrivent que leurs erreurs techniques. Le [chapitre 43](../08-partie-viii-la-vue-cybersecurite/01-chapitre-43-ou-peut-on-agir.md) approfondira.

### Vocabulaire de réunion

| Ce que vous entendrez | Ce que la personne veut dire | À vérifier |
|---|---|---|
| « On log tout » | Beaucoup de sources sont collectées | Combien de temps ? L'identité est-elle conservée ? |
| « On a un SIEM » | Une collecte centrale existe | Toutes les sources y arrivent-elles réellement ? |
| « On n'a pas les logs » | La période dépasse la conservation | Quelle durée, et décidée sur quel critère ? |
| « L'IP dans le log est celle du proxy » | L'identité s'est perdue en chemin | L'en-tête d'origine est-il transmis ? |

[^c34-anssi]: ANSSI, *Recommandations de sécurité pour l'architecture d'un système de journalisation*. https://messervices.cyber.gouv.fr/guides/recommandations-de-securite-pour-larchitecture-dun-systeme-de-journalisation
[^c34-cnil]: CNIL, *Recommandation relative aux mesures de journalisation*, 2021. https://www.cnil.fr/fr/la-cnil-publie-une-recommandation-relative-aux-mesures-de-journalisation
