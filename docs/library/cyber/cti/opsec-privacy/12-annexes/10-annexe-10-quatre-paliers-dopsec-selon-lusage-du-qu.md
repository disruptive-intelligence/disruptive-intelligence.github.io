---
title: Annexe 10 — Quatre paliers d’OPSEC selon l’usage, du quotidien au maximum
source: Cyber/01 CTI & renseignement/OPSEC/OPSEC & privacy.md
note: OPSEC & privacy
up:
- - OPSEC & privacy
  - ../index.md
- - Annexes
  - index.md
---

> Les niveaux N1 à N3 (Ch 2.6) décrivent **qui tu es**. Les paliers A à D décrivent **ce que tu fais maintenant**. Une journaliste N3 regarde ses vidéos en palier A, et c’est normal.

## 10.1 Choisir son palier

Une seule question : **que se passe-t-il si quelqu’un relie cette activité à ton nom ?**

```mermaid
flowchart TD
    Q["Si on relie cette activité<br/>à ton nom ?"]
    Q -->|"rien"| A["Palier A<br/>Ordinaire"]
    Q -->|"une gêne"| B["Palier B<br/>Discret"]
    Q -->|"de vrais ennuis"| C["Palier C<br/>Cloisonné"]
    Q -->|"un danger"| D["Palier D<br/>Maximal"]
```


|Palier|Exemples|Contre qui|Le montage en une ligne|
|---|---|---|---|
|**A. Ordinaire**|YouTube, achats, banque, administration|Publicité, voleurs de comptes|Navigateur propre, DNS chiffré, appareil à jour|
|**B. Discret**|Santé, droit, politique, recherche d’emploi|FAI, moteurs, régies publicitaires|VPN + navigateur séparé, sans aucun compte|
|**C. Cloisonné**|Pseudonyme durable, enquête, contact avec une source|Plateformes, adversaire motivé|Identité dédiée dans un environnement dédié|
|**D. Maximal**|Alerte, source en danger, pays hostile|État, logiciel espion, saisie du matériel|Tails + Tor, matériel dédié, ailleurs que chez soi|

- **Pour regarder YouTube, le palier A suffit.** Le vrai sujet y est la publicité et l’historique du compte, pas l’anonymat.
- **Pour la banque et l’administration, monter de palier nuit.** Tor ou un VPN déclenche des blocages, et l’organisme te connaît déjà.

## 10.2 Le comparatif, couche par couche

|Couche|A. Ordinaire|B. Discret|C. Cloisonné|D. Maximal|
|---|---|---|---|---|
|**Navigateur**|Firefox ou Brave + bloqueur|Mullvad Browser, sans compte|Un profil ou une machine par identité|Tor Browser, « Le plus sûr »|
|**Réseau**|Connexion normale|VPN mutualisé|Tor, ou VPN réservé à l’identité|Tor, avec pont si Tor te signale|
|**DNS**|Chiffré, ou maison (19.10)|Celui du VPN|Celui du VPN ou de Tor|Celui de Tor, rien à régler|
|**Système**|Windows, macOS ou Linux durci|Le même|Whonix, ou qube dédié|Tails, sans stockage persistant|
|**Téléphone**|À jour, permissions triées|Le même, avec VPN|GrapheneOS, profil séparé|Aucun sur place, ou GrapheneOS dédié|
|**Messagerie**|Signal|Signal, messages éphémères|SimpleX, ou Signal sous un numéro dédié|Canal prévu par le destinataire : SecureDrop, OnionShare|
|**E-mail**|Fournisseur sérieux + alias|Alias unique|Boîte dédiée, créée via Tor|Aucun, ou jetable via Tor|
|**Paiement**|Carte|Carte virtuelle|Séparé de l’identité civile (Ch 32)|Éviter de payer : Tails et Tor sont gratuits|
|**Traces locales**|Disque chiffré|Navigation effacée à la fermeture|Machine virtuelle supprimable|Mémoire vive, effacée à l’arrêt|
|**Effort**|Une heure, une fois|Quelques minutes par usage|Une discipline quotidienne|Une demi-journée par opération|

**Trois règles pour lire ce tableau :**

1. **Le palier réel est celui de la couche la plus faible.** Tor Browser avec un compte à son nom, c’est du palier A en plus lent.
1. **On ne change pas de palier en cours de route.** Une activité commencée en A ne devient pas D : les premières traces existent déjà. Repartir de zéro.
1. **Le palier D sert rarement, et peu de temps.** On y entre pour une tâche, on en sort.

## 10.3 Le palier maximal, pièce par pièce

**Avant**

1. Écrire l’objectif en une phrase, et l’adversaire en face. Sans adversaire précis, redescendre d’un palier.
1. Préparer la clé **Tails** sur un ordinateur sain, vérifier l’image, la mettre à jour. Tester le démarrage : pas sur un Mac à puce Apple (17.2).
1. Prévoir un **ordinateur dédié**, jamais utilisé avec ton identité. Un portable d’occasion suffit, si l’on accepte de ne pas connaître son passé.
1. Choisir le lieu : un réseau sans lien avec toi, sans habitude, sans caméra au-dessus de l’écran.
1. Laisser le **téléphone chez soi, allumé**, comme un soir ordinaire. L’emporter éteint crée un trou qui se remarque.

**Pendant**

1. Une seule tâche par session. Tails recommande lui-même de redémarrer entre deux activités, et d’utiliser deux clés pour deux missions distinctes[^tailsid].
1. **Pont Tor** si le simple fait d’utiliser Tor te désigne. Tails ne cache pas que tu utilises Tor, et le laisse deviner aux sites visités[^tailstor].
1. Tor Browser au niveau « Le plus sûr », sans extension, sans agrandir la fenêtre.
1. Aucun compte existant, aucun pseudonyme déjà utilisé, aucune visite de curiosité sur ses propres pages.
1. Fichiers ouverts **hors connexion**, métadonnées nettoyées avant envoi (Ch 31).
1. Texte court et neutre : le style trahit (Ch 35.4).

**Après**

1. Éteindre complètement. La mémoire est effacée à ce moment-là.
1. Décider du sort de la clé : la garder, c’est garder un objet à expliquer.
1. Ne pas aller vérifier le résultat depuis chez soi.
1. N’en parler à personne. Presque toutes les affaires de l’annexe 8 se perdent sur une erreur humaine, pas sur la cryptographie.

**Quand l’activité dure des mois**, Tails ne suffit plus : il faut garder des fichiers et une identité. Le montage maximal devient alors **Qubes OS + Whonix** sur un ordinateur dédié, avec un téléphone **GrapheneOS** séparé (Ch 17.5 et 15.8).

## 10.4 Travailler en mémoire vive : ce qui disparaît vraiment

Un système **amnésique** charge tout en mémoire vive (RAM) et n’écrit rien sur le disque. Couper le courant efface la session.

|Outil|Efface vraiment la session ?|
|---|---|
|**Tails**|Oui. La mémoire est même réécrite à l’extinction, contre l’extraction à froid[^coldboot]|
|**Tails + stockage persistant**|Seulement ce qui n’est pas dans ce stockage. Son existence se voit sur la clé|
|**Whonix en mode Live**|Dans la machine virtuelle, oui. L’ordinateur hôte peut garder des traces|
|**Qube jetable (Qubes)**|**Non.** L’image est supprimée du disque, pas effacée de façon sûre[^qubesram]|
|**Navigation privée**|Non. Elle n’efface que l’historique du navigateur|

- **La veille annule tout** : un ordinateur en veille garde ses secrets en mémoire. Éteindre, ne pas refermer l’écran.
- **Une saisie machine allumée** livre tout ce qui est ouvert. Tails s’éteint et efface la mémoire dès que l’on retire la clé.
- **La RAM ne couvre que l’ordinateur** : la box, le Wi-Fi du lieu, le site visité et les caméras ont leur propre mémoire.

## 10.5 Ce que même le palier maximal ne couvre pas

- **L’observation des deux bouts.** Un adversaire capable de surveiller l’entrée et la sortie de Tor peut rapprocher les horaires et les volumes.
- **Le matériel piégé** : micrologiciel modifié, enregistreur de frappe.
- **Le petit nombre de suspects.** Si trois personnes seulement avaient accès au document, l’anonymat réseau ne change rien.
- **Le document lui-même** : points jaunes, filigrane, version unique par destinataire (Ch 31).
- **Le destinataire** : la source tombe souvent par l’erreur de celui qui reçoit.

**« Tout passer par Tor » n’est pas le maximum.** Se connecter par Tor à sa banque ou à sa messagerie habituelle relie l’activité Tor à son nom, et habitue à mélanger. Le maximum, c’est la **séparation**, pas la quantité d’outils.

## 10.6 Repères rapides

- **Trop haut** : tu contournes tes propres règles pour aller plus vite. Redescendre d’un palier et le tenir.
- **Trop bas** : tu hésites avant de cliquer, ou tu te censures. Monter d’un palier.
- **Progression conseillée** : A tenu partout, puis B en réflexe, puis une répétition de D **à blanc**, sans enjeu, avant d’en avoir besoin.
- **Cadre légal** : chiffrement, Tor, Tails et VPN sont licites en France (Ch 37). À l’étranger, vérifier avant de partir (Ch 36).

[^tailsid]: Tails, [Protecting your identity when using Tails](https://tails.net/doc/about/warnings/identity/index.en.html).
[^tailstor]: Tails, [Limitations of the Tor network](https://tails.net/doc/about/warnings/tor/index.en.html).
[^coldboot]: Tails, [Protection against cold boot attacks](https://tails.net/doc/advanced_topics/cold_boot_attacks/index.en.html) et [Shutting down Tails](https://tails.net/doc/first_steps/shutdown/index.en.html).
[^qubesram]: Whonix, [Disposables](https://www.whonix.org/wiki/Qubes/Disposables) : « not yet amnesic ». Mode Live : [Whonix Live Mode](https://www.whonix.org/wiki/Live_Mode).

-----

> 🟩 **Mot final**
>
> La sécurité parfaite n’existe pas. La sécurité *suffisante pour ton threat model, soutenable dans le temps*, est atteignable.
>
> Ce cours t’a appris à raisonner. Les outils changeront, les protocoles évolueront, les adversaires se transformeront. Le raisonnement, lui, dure.
>
> Trois principes à retenir au-delà de tous les chapitres :
>
> 1. **Threat model d’abord, outil ensuite.** Toujours.
> 1. **Compartimentation et minimisation** sont plus puissantes que tout outil magique.
> 1. **Durer**. Une posture brillante trois semaines puis abandonnée vaut moins qu’une posture moyenne tenue dix ans.
>
> Bonne route.

-----

*Fin du cours.*
