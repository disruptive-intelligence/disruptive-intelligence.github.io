---
title: Annexes
source: Cyber/07 Vulnérabilités & MCS/Connaître & prioriser/Recherche de vulnérabilités.md
note: Recherche de vulnérabilités
up:
- - Recherche de vulnérabilités
  - index.md
---

## Annexe A — Fiche réflexe : j'ai trouvé une faute

1. Noter la version exacte, l'environnement et l'heure.
2. Conserver l'entrée d'origine, puis en créer une copie **réduite**.
3. Reproduire trois fois, sur une installation propre.
4. Répondre aux quatre questions du chapitre 1 : qui, quoi, quel gain, quel obstacle.
5. Chercher si elle est déjà connue ou corrigée.
6. S'arrêter à la démonstration minimale. Ne toucher à aucune donnée réelle.
7. Chercher les variantes proches.
8. Écrire le rapport, le relire le lendemain.
9. L'envoyer par un canal **privé**, à la bonne personne.
10. Convenir d'un calendrier. Conserver les échanges.


## Annexe B — Auto-évaluation d'un projet

- [ ] Nous savons quelles données viennent de l'extérieur, et où elles entrent.
- [ ] Les protections du compilateur sont actives, et nous l'avons vérifié.
- [ ] Les tests s'exécutent aussi avec des assainisseurs.
- [ ] L'analyse statique porte sur chaque modification.
- [ ] Ses alertes sont lues, et les règles bruyantes corrigées.
- [ ] Chaque lecteur de format exposé a un harnais.
- [ ] Nous regardons la couverture atteinte.
- [ ] Le corpus et les anciennes fautes sont conservés.
- [ ] Les droits sont testés avec un compte d'une autre organisation.
- [ ] Chaque correction de sécurité apporte un test.
- [ ] Nous cherchons les variantes après chaque faille.
- [ ] Le nouveau code sensible est écrit dans un langage sûr quand c'est possible.
- [ ] Un fichier `security.txt` ou `SECURITY.md` existe, et l'adresse répond.
- [ ] Quelqu'un est désigné pour recevoir les signalements, avec un remplaçant.
- [ ] Un résultat produit par une IA n'est transmis qu'une fois reproduit.
- [ ] Nous savons publier un correctif urgent en moins de deux jours.


## Annexe C — Atelier : trouver, comprendre, corriger

*Durée : trois heures. Une machine virtuelle Linux avec GCC suffit pour les étapes 1 à 4, exécutées pour la rédaction. L'étape 5 demande Clang et n'a pas été rejouée.*

**1.** Copier le programme du chapitre 11 dans `maree.c`. Créer les deux fichiers d'essai. Compiler sans option et observer.

**2.** Recompiler avec `-fsanitize=address,undefined`. Lire la trace : quelle ligne écrit, quelle ligne a réservé, de combien dépasse-t-on ?

**3.** Lancer `gcc -fanalyzer -c maree.c -o /dev/null`. Comparer les deux diagnostics. Lequel a demandé un fichier d'essai ?

**4.** Corriger sans regarder la solution. Créer un troisième fichier, `printf '\040Brest' > court.bin`, et vérifier les trois cas.

**5.** Écrire un harnais libFuzzer pour la fonction `lire`, le lancer sur la version fautive, mesurer le temps avant la première faute. Le relancer dix minutes sur la version corrigée.

**Variante sans C.** Reprendre `cible.py` et `fuzz.py`. Ajouter une quatrième lettre à la signature et mesurer l'effet sur le nombre d'essais, avec et sans guidage. Corriger la cible, puis chercher une autre faute que l'on aura demandé à un collègue d'y cacher.


## Annexe D — Exercices et corrigés

**1.** Un rapport indique : « En modifiant le fichier de configuration, un administrateur peut exécuter une commande. Gravité critique. » Votre avis ?

*Corrigé.* L'administrateur avait déjà ce pouvoir, donc aucune frontière n'est franchie. La réponse change si un utilisateur ordinaire peut écrire dans ce fichier.

**2.** Un fuzzer tourne depuis une semaine sans rien trouver. Le responsable conclut que le logiciel est sûr. Que demandez-vous ?

*Corrigé.* La couverture. Il est peut-être bloqué par une somme de contrôle dès les premiers octets. On vérifie aussi que les assainisseurs sont actifs.

**3.** Dans `trace.py`, ajouter `html.escape` aux nettoyeurs supprimerait-il à raison une alerte sur `execute` ?

*Corrigé.* Non. Ce nettoyage protège une page web et non une requête SQL. Un bon outil associe chaque nettoyage à un type de puits.

**4.** Le fichier de six octets `MAR\x02\xc8r` provoque une erreur. Expliquez chaque octet, puis corrigez `cible.py` en une ligne.

*Corrigé.* Signature, version 2, longueur 200, un octet de corps. Correction : `if annoncee > len(corps): return "tronqué"`.

**5.** Une correction ajoute `if (longueur > 15) return;` et le test passe. Pourquoi demander autre chose dans l'exemple du chapitre 11 ?

*Corrigé.* La lecture au-delà du fichier et l'affichage de mémoire non initialisée demeurent. Le test ne couvrait qu'un symptôme. On rétablit les deux conditions : source suffisante, destination adaptée.

**6.** Un assistant vous propose douze failles dans un projet libre. Combien de messages envoyez-vous au mainteneur ?

*Corrigé.* Aucun avant d'avoir reproduit. Ensuite, un seul message regroupé, trié par importance, avec les preuves et, si possible, les correctifs.

**7.** Un éditeur ne répond pas depuis quarante jours. Que faire ?

*Corrigé.* Vérifier l'adresse, essayer un autre canal, passer par un CERT, rappeler la date prévue sans menace. Ne pas publier de détails tant que le calendrier annoncé court, sauf exploitation en cours.

**8.** Pourquoi le nouveau code mérite-t-il plus d'attention que l'ancien ?

*Corrigé.* Les fautes se concentrent dans le code récent, qui n'a pas encore été éprouvé. L'ancien a été corrigé peu à peu. L'exception est l'ancien code jamais examiné, comme `libmaree`.


## Annexe E — Glossaire

| Terme | Sens |
|---|---|
| **Analyse statique, dynamique** | Examen du code ; observation de l'exécution |
| **ASLR** | Placement aléatoire en mémoire |
| **Assainisseur** | Instrumentation qui révèle les fautes à l'exécution |
| **Contamination** | Suivi d'une donnée non sûre |
| **Corpus** | Collection d'entrées de départ et d'entrées intéressantes |
| **Couverture** | Part du code parcourue |
| **Divulgation coordonnée** | Publication après un délai convenu |
| **Fuzzing** | Test par envoi massif d'entrées inattendues |
| **Harnais** | Petit programme reliant le fuzzer à une fonction |
| **Patch diffing** | Comparaison de versions pour retrouver ce qui a été corrigé |
| **Primitive** | Capacité élémentaire obtenue : lire, écrire |
| **Source, puits** | Entrée d'une donnée non sûre ; endroit dangereux |
| **Utilisation après libération** | Emploi d'une zone mémoire déjà rendue |
| **Variante** | Faute de même nature, ailleurs |


## Annexe F — Pour aller plus loin

- [*The Fuzzing Book*](https://www.fuzzingbook.org/), cours libre et exécutable, en Python.
- AFL++, [*Fuzzing in depth*](https://aflplus.plus/docs/fuzzing_in_depth/).
- GitHub, [documentation de CodeQL](https://codeql.github.com/docs/codeql-overview/about-codeql/).
- MITRE, [*CWE Top 25*](https://cwe.mitre.org/top25/).
- OWASP, [*Vulnerability Disclosure Cheat Sheet*](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerability_Disclosure_Cheat_Sheet.html).
- Google Project Zero, [blog de recherche](https://googleprojectzero.blogspot.com/), des analyses détaillées de cas réels.
- [*pwn.college*](https://pwn.college/), exercices progressifs et légaux sur la mémoire et les systèmes.
- OpenSSF, [*OSS-CRS*](https://arxiv.org/abs/2603.08566), pour essayer chez soi les systèmes issus du concours de la DARPA.

Dans la Bibliothèque : [Assembleur](../../../it/scripting/assembleur/index.md), [Sécurité applicative (AppSec)](../../hardening/securite-applicative-appsec/index.md), [Vulnerability intelligence](../vulnerability-intelligence/index.md), [Vulnerability management & intelligence](../vulnerability-management-intelligence/index.md), [Threat modeling](../../notions/threat-modeling.md), [IA et sécurité](../../ia/ia-et-securite/index.md), [Chaîne logicielle et CI-CD](../../hardening/chaine-logicielle-et-ci-cd/index.md).
