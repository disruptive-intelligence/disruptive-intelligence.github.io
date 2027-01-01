---
title: Partie VII — Juger, signaler, corriger
source: Cyber/07 Vulnérabilités & MCS/Connaître & prioriser/Recherche de vulnérabilités.md
note: Recherche de vulnérabilités
up:
- - Recherche de vulnérabilités
  - index.md
---

## Chapitre 20 — Évaluer la gravité

### 20.1 Ne pas réciter un score

CVSS décrit la gravité technique d'une faille. Il ne dit pas si elle est exploitée, ni si elle vous concerne. [CVE, CWE, CVSS, EPSS, KEV](../../notions/cve-cwe-cvss-epss-kev.md) explique ces indicateurs.

Celui qui a trouvé une faille connaît des détails que personne d'autre n'a. Il les donne en phrases avant de donner une note :

- la **condition** : configuration par défaut, ou option rare ?
- l'**accès** nécessaire : aucun, un compte, un clic de la victime ?
- le **résultat démontré**, et non imaginé ;
- la **fiabilité** : à chaque fois, ou une fois sur mille ?
- les **versions** touchées, et la première à contenir la faute ;
- ce qui **empêche** l'exploitation en attendant.

### 20.2 L'honnêteté paie

Exagérer fait perdre la confiance du destinataire, et le prochain rapport sera lu en dernier. On écrit : « J'ai obtenu un arrêt du programme. Je n'ai pas démontré d'exécution de code. L'écriture est contrôlée sur 200 octets, ce qui la rend plausible. » Cette phrase est plus utile que « RCE critique ».

---


## Chapitre 21 — Signaler

### 21.1 Trouver la bonne porte

On cherche, dans l'ordre : un fichier `security.txt` sur le site, dont le format est normalisé ;[^rfc] un fichier `SECURITY.md` dans le dépôt ; la fonction de signalement privé de la plateforme ; une adresse `security@`. À défaut, le CERT national peut servir d'intermédiaire.

En France, le code de la défense (article L. 2321-4) prévoit qu'une personne de bonne foi qui transmet à la seule ANSSI une information sur l'existence d'une vulnérabilité bénéficie d'une protection : l'agence préserve la confidentialité de son identité, et n'est pas tenue de dénoncer les faits au procureur. Ce texte ne légalise pas une intrusion commise auparavant.

### 21.2 Un bon rapport

```text
Objet : libmaree 1.4.2, écriture hors limites dans lire_corps

Résumé
  Un fichier de relevés de 6 octets provoque une écriture hors limites.
  La longueur annoncée n'est pas comparée à la taille réelle.

Conditions
  Version 1.4.2 et antérieures jusqu'à 1.0. Configuration par défaut.
  Il suffit que le programme ouvre un fichier fourni par l'attaquant.

Reproduire
  ./maree-info minimal.bin        (fichier joint, 6 octets)
  Trace AddressSanitizer jointe.

Conséquence démontrée
  Arrêt du programme. L'écriture est contrôlée sur 200 octets au plus.
  Je n'ai pas cherché à obtenir une exécution de code.

Correction proposée
  Correctif et test joints.

Calendrier
  Je propose une publication coordonnée dans 90 jours, à ajuster ensemble.
  Crédit souhaité : Anouk Ferrand.
```


Il tient en une page. Le destinataire peut reproduire en cinq minutes, sans poser de question.

### 21.3 Le calendrier

La **divulgation coordonnée** laisse à l'éditeur le temps de corriger avant la publication. Quatre-vingt-dix jours sont un usage répandu, parfois prolongé pour laisser le temps d'installer le correctif. Ce délai se négocie : plus court si la faille est déjà exploitée, plus long si la correction est réellement complexe et que l'éditeur **communique**.

Sans réponse, on relance, on change de canal, on passe par un CERT. On ne menace pas, et l'on ne lie **jamais** le silence à un paiement. Ce serait du chantage.

### 21.4 Côté éditeur

Depuis le 11 septembre 2026, le règlement européen sur la cyberrésilience oblige les fabricants de produits numériques à signaler les vulnérabilités **activement exploitées** : alerte sous 24 heures, notification sous 72 heures, rapport final au plus tard 14 jours après la mise à disposition d'une mesure corrective. Tout passe par une plateforme unique gérée par l'ENISA. Les structures qui soutiennent des logiciels libres seront concernées à partir du 11 décembre 2027.[^cra]

[^rfc]: [RFC 9116 : *A File Format to Aid in Security Vulnerability Disclosure*](https://www.rfc-editor.org/rfc/rfc9116).
[^cra]: Commission européenne, [*Cyber Resilience Act: Reporting obligations*](https://digital-strategy.ec.europa.eu/en/policies/cra-reporting).

---


## Chapitre 22 — Recevoir un signalement

### 22.1 Les premières heures

On accuse réception sous deux jours ouvrés, par une personne et non par un robot. On remercie. On reproduit **avant** de discuter de la gravité. On donne une prochaine date, et on la tient.

Un chercheur bien accueilli attend volontiers. Celui qu'on ignore publie. Celui qu'on menace publie aussi, avec la lettre de l'avocat.

### 22.2 Corriger

1. Écrire un test qui échoue.
2. Corriger la **cause**, au bon niveau.
3. Chercher les variantes (chapitre 18).
4. Vérifier les versions encore maintenues.
5. Préparer un texte clair : qui est touché, que faire, comment savoir si l'on a été attaqué.
6. Demander un numéro CVE et créditer la personne.
7. Publier le correctif et l'avis **ensemble**.

### 22.3 Les primes

Un programme de récompense attire des compétences, et du bruit. L'expérience de curl est instructive : 87 vulnérabilités confirmées et plus de 100 000 dollars versés en quelques années, puis un taux de rapports valables tombé sous 5 % en 2025. On n'ouvre un programme qu'après avoir corrigé ce que l'on sait déjà, avec un périmètre précis, une équipe pour répondre, et l'exigence d'une preuve reproductible.

---


## Chapitre 23 — Installer la recherche dans une organisation

### 23.1 Par où commencer

On n'a pas besoin d'un laboratoire. On a besoin d'une habitude.

| Étape | Effort | Gain |
|---|---|---|
| Options de compilation et protections activées | Un jour | Toutes les fautes deviennent plus difficiles à exploiter |
| Assainisseurs dans les tests existants | Quelques jours | Fautes déjà présentes, révélées sans rien écrire |
| Cinq règles d'analyse statique fiables | Une semaine | Plus d'injection évidente dans le nouveau code |
| Un harnais pour le format le plus exposé | Une semaine | Souvent les premières vraies découvertes |
| Tests de la matrice des droits | Deux semaines | La famille que les outils ratent |
| Recherche de variantes après chaque faille | Une heure chaque fois | Effet cumulatif |
| Adresse de signalement et procédure | Un jour | Les autres cherchent pour vous |

### 23.2 Ceux qui ne développent pas

Une organisation qui achète ses logiciels a aussi un rôle. Elle demande aux fournisseurs s'ils fuzzent leurs formats, avec quelles protections ils compilent, comment ils reçoivent les signalements, et combien de temps ils mettent à corriger. Elle surveille les composants dont elle dépend. Elle peut enfin **financer** un mainteneur. Quelques milliers d'euros par an pour une bibliothèque présente dans quatre écluses coûtent moins cher qu'une écluse.

### 23.3 Mesurer

Le nombre de failles trouvées est un mauvais objectif, car il encourage à compter petit. On suit plutôt le délai entre la découverte et le **déploiement**, la part des corrections accompagnées d'un test, la couverture des formats exposés et le nombre de **familles** de fautes éliminées.

> **Fil rouge, épilogue**
>
> Malo répond le dimanche soir. « Merci. Le TODO a dix-sept ans, j'espérais qu'il mourrait avant moi. » Il intègre le correctif le mardi. Anouk ajoute le harnais au dépôt, avec ses quatre fichiers de quelques octets.
>
> Les ports mettent trois semaines à se mettre à jour. Le simulateur militaire ne répond pas au message, puis envoie une lettre à en-tête qui demande comment elle connaît leurs dépendances. Elles figurent à la page « À propos ».
>
> Au printemps, les quatre ports s'associent pour verser à Malo l'équivalent d'une journée de travail par mois. Il a commencé à réécrire `lire_corps` en Rust. Le logo n'a pas changé.

---
