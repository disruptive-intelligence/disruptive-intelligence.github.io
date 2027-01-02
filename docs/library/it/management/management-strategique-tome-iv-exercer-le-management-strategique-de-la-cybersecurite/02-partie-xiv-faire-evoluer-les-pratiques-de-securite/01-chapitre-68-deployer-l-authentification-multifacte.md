---
title: Chapitre 68 — Déployer l'authentification multifacteur
source: IT/10 Management & stratégie/Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité.md
note: Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité
up:
- - Management stratégique — Tome IV, Exercer le management stratégique de la cybersécurité
  - ../index.md
- - Partie XIV — Faire évoluer les pratiques de sécurité
  - index.md
---

## 68.1 Trois heures douze

M36. Le premier mois est un succès : 94 % des salariés de Lyon utilisent une seconde vérification. Mardi à 3 h 12, un technicien d'astreinte change de téléphone après l'avoir cassé. Il ne peut plus se connecter. Le support ouvre à 7 h 30. Un hôpital attend.

Il appelle Salomé, qui lui prête son compte.

Votre projet de sécurité vient de créer le partage d'identifiants qu'il devait supprimer. Que manquait-il ?

## 68.2 Ce que l'on ajoute, et pourquoi

L'**authentification multifacteur** (*multi-factor authentication*, MFA) demande au moins deux preuves de nature différente : ce que l'on sait, ce que l'on possède, ce que l'on est. Un mot de passe volé ne suffit plus.

Son intérêt est bien documenté. Une étude de chercheurs de Microsoft, sur des comptes professionnels présentant une activité suspecte, estime que la MFA réduit le risque de compromission d'environ 99 %, et encore de 98,6 % quand le mot de passe a déjà fuité[^c68-meyer]. Gardons la prudence du tome III : une seule entreprise, des attaques de l'époque, et des auteurs qui vendent le service. L'ordre de grandeur reste impressionnant.

Toutes les formes ne se valent pas. Un code reçu par message, ou recopié, peut être donné à un faux site. Une notification peut être acceptée par lassitude, à la vingtième demande. Les méthodes dites **résistantes à l'hameçonnage**, comme une clé de sécurité ou une clé d'accès (*passkey*), vérifient elles-mêmes le site auquel elles répondent. Le référentiel américain du NIST, révisé en juillet 2025, demande que les services du niveau intermédiaire proposent au moins une option de ce type[^c68-nist]. Les mécanismes sont expliqués dans [Gestion des identités et des accès (IAM)](../../../../cyber/hardening/gestion-des-identites-et-des-acces-iam/index.md).

Le projet, lui, commence une fois ce choix fait.

## 68.3 Concevoir cinq parcours, et non un

On dessine d'habitude l'enrôlement d'une personne présente, équipée d'un téléphone récent, un mardi matin. Voici les autres.

| Situation | Ce qui échoue | Solution retenue |
|---|---|---|
| **Pas de téléphone professionnel** | On suppose que chacun utilisera le sien | Une clé fournie ; le téléphone personnel reste un choix |
| **Atelier** : gants, écrans partagés | Aucun appareil personnel sur la ligne | Badge et code court, sur les seuls postes de l'atelier |
| **Prestataires**, 120 comptes | Appartiennent à une autre entreprise | Identité de leur employeur si elle est fiable ; sinon clé nominative remise contre signature |
| **Handicap** | Code qui expire trop vite, image à lire | Clé à toucher, délai long, essai avec les personnes |
| **Arrivée un dimanche soir** | Personne pour enrôler | Code temporaire remis par le chef de poste, valable huit heures |

Imposer l'usage d'un téléphone personnel abîme la relation et pose des questions de droit. La CNIL, dans une recommandation de mars 2025, constate que la pratique est répandue et invite à privilégier un équipement professionnel, ou une application qui ne collecte pas le numéro du salarié[^c68-cnil]. Une clé coûte une trentaine d'euros. Le débat coûte davantage.

La semaine d'essai avec 300 personnes a donné 281 enrôlements. Les 19 autres valent mieux qu'un sondage : onze n'avaient pas d'appareil compatible, quatre refusaient d'utiliser le leur, deux se servaient d'un lecteur d'écran incompatible, deux étaient absentes. **Aucune ne « résistait ».**

## 68.4 La récupération est la vraie porte

Un jour ou l'autre, chacun perd son second facteur. Le parcours de récupération est donc utilisé par tout le monde, y compris par l'attaquant. S'il suffit d'appeler le support et de donner son nom, toute la protection se résume à la gentillesse d'un opérateur.

Au Royaume-Uni, le président de Marks & Spencer a expliqué à une commission parlementaire que l'attaque subie en avril 2025 était passée par une usurpation d'identité sophistiquée et avait impliqué un tiers ; l'entreprise a estimé l'effet sur son résultat à environ 300 millions de livres[^c68-ms]. On n'a pas besoin d'en savoir plus pour relire sa propre procédure.

Il faut tenir deux exigences opposées : **dépanner vite** celui qui a raison, **arrêter** celui qui ment. On y arrive en préparant la récupération *avant* la perte.

1. **Deux moyens dès le premier jour.** Une clé en service, une seconde au coffre ou chez soi. La plupart des pertes se règlent alors sans appel.
2. **Un accompagnant.** À défaut, un collègue déjà désigné confirme de vive voix, depuis son propre compte.
3. **Un accès limité** en attendant : huit heures, aux seules applications nécessaires à l'astreinte.
4. **Un avertissement** envoyé à la personne et à son chef à chaque récupération.
5. **Jamais** de remise à zéro complète pour un administrateur par téléphone. Il vient, ou il attend.

Pour l'astreinte, une clé de secours scellée existe sur chaque site. L'ouvrir déclenche une alerte. Personne n'en demande l'autorisation : on explique après.

```mermaid
flowchart TD
    P["Second facteur perdu"] --> B{"Un second moyen<br/>déjà enregistré ?"}
    B -- oui --> U["L'utiliser, signaler la perte"]
    B -- non --> A{"Administrateur ?"}
    A -- oui --> V["Vérification en personne,<br/>ou clé scellée du site"]
    A -- non --> C["Confirmation par un collègue désigné"]
    C --> T["Accès limité, huit heures"]
    T --> N["Avertir la personne et son chef"]
    U --> N
    V --> N
    N --> R["Nouvel enrôlement, aux heures ouvrées"]
```


*Le chemin du haut doit absorber presque tous les cas. Chaque passage par le bas est à la fois une gêne et un risque.*

## 68.5 L'ordre du déploiement

Deux stratégies s'opposent. *Commencer par les plus exposés* : administrateurs, dirigeants, accès à distance. On réduit vite le risque principal. *Commencer par les volontaires* : on apprend sans casse, et l'on étend.

HELIOMED combine les deux, dans cet ordre : les administrateurs et la sécurité (on subit d'abord soi-même), un service volontaire, **les équipes de nuit, accompagnées**, les prestataires, puis tous les autres. Les dirigeants passent dans la deuxième vague. Leur demander une exemption est la première chose qui arrive ; l'accorder est la dernière chose à faire. Pierre Vasseur a tenu à être enrôlé en public, et il a oublié sa clé le lendemain. L'anecdote a fait plus que trois messages.

Le changement est aussi l'occasion de **rendre quelque chose**. L'authentification unique arrive en même temps : neuf mots de passe de moins. Pour beaucoup, c'est la première fois que la sécurité enlève un geste.

## 68.6 Mesurer l'échec légitime

On suit partout le taux d'enrôlement. Le chapitre 58 a montré ce qu'il vaut. Ajoutez la mesure manquante : **combien de fois une personne autorisée n'a-t-elle pas pu travailler ?**

| Mesure, par mois | Premier mois | Troisième mois |
|---|---:|---:|
| Comptes enrôlés | 94 % | 99 % |
| Blocages de personnes légitimes | 31 | 9 |
| … dont hors des heures du support | 11 | 2 |
| Délai médian pour retravailler, la nuit | 4 h 10 | 12 min |
| Récupérations par téléphone sans second moyen | 26 | 3 |
| Comptes ayant servi à deux personnes, repérés | 4 | 0 |

La troisième ligne et la dernière racontent la même histoire. Onze blocages la nuit ont produit quatre prêts de compte. Quand le dépannage prend douze minutes, personne n'a besoin de prêter le sien.

## 68.7 Une méthode : essayer les mauvais jours

Avant d'étendre, faites jouer six scènes par de vraies personnes : téléphone perdu la nuit ; arrivée imprévue ; prestataire inconnu ; panne du service d'authentification lui-même ; usurpateur sympathique qui appelle le support ; personne qui ne peut pas utiliser l'appareil prévu. Chronométrez. Toute scène qui dépasse **vingt minutes** pour un métier urgent bloque l'extension.

La quatrième scène est la plus oubliée. Si le service d'authentification tombe, qui entre encore, comment, et qui le saura ?

**Là où la méthode se retourne.** Une protection forte sur la connexion ne protège pas une session déjà ouverte et volée : ne promettez pas l'invulnérabilité. Demander une vérification toutes les dix minutes entraîne les gens à approuver sans regarder ; moins de demandes, mieux choisies, protègent davantage. À Rivemont, les habitants aussi devraient s'authentifier pour l'aide sociale. Une seconde vérification obligatoire écarterait justement ceux qui ont le plus besoin d'aide : elle y est proposée, et le guichet reste ouvert. Chez Atelier Martin, trois comptes comptent vraiment : la banque, la messagerie, l'hébergeur. Trois clés, et une quatrième dans le coffre du notaire. Une heure de travail.

## 68.8 Exercice : l'école d'infirmières

Une école compte 900 étudiants, 80 enseignants vacataires et 60 salariés. La direction veut la MFA « par application mobile, pour tous, à la rentrée, dans cinq semaines ». Le support compte deux personnes, de 9 h à 17 h. Les examens en ligne commencent dix jours après la rentrée.

**À produire :** trois objections chiffrées ou factuelles, un plan et la procédure de récupération pendant un examen.

??? success "Corrigé"

    *Objections.* Enrôler 1 040 personnes en une semaine, à deux, donne 104 par personne et par jour : il reste moins de cinq minutes chacune, sans aucune pause. Certains étudiants n'ont pas de téléphone compatible, et il faut connaître leur nombre avant de décider. Si 2 % sont bloqués pendant un examen, 18 étudiants perdent leur épreuve.

    *Plan.* Semaines 1 à 5 : les 60 salariés et les vacataires ayant accès aux notes, avec deux moyens chacun. À la rentrée : enrôlement des étudiants sur place, par groupes de trente, pendant une séance déjà prévue, avec cinq étudiants rémunérés pour aider. MFA demandée pour les données personnelles, **pas pour les examens de la première session**. Clés prêtées par la bibliothèque. Généralisation après les examens.

    *Pendant un examen.* Le surveillant vérifie la carte d'étudiant et délivre un code valable pour la seule durée de l'épreuve. Il le note. L'étudiant ne perd pas de temps sur son épreuve.

    Reporter tout le projet de six mois se défend moins bien : les comptes qui donnent accès aux notes sont exposés dès aujourd'hui.

    **Erreur fréquente.** Accepter la date et « renforcer la communication ».

## 68.9 À retenir

La seconde vérification protège beaucoup, et toutes les formes ne se valent pas. Le projet se joue sur les situations qui s'écartent du cas idéal. La récupération est utilisée par tout le monde, attaquant compris : on la prépare avant la perte. On mesure l'échec légitime, surtout la nuit. Un dépannage lent fabrique des comptes partagés.

**Question de transfert.** Appelez ce soir votre propre support, en disant que vous avez perdu votre téléphone. Que se passe-t-il ?

**Pour continuer.** Chapitre 69 pour les administrateurs, chapitre 47 pour les impacts, chapitre 54 pour l'apprentissage.

**Bibliographie commentée.** *Étude empirique :* Meyer et ses coauteurs, 2023, menée par l'éditeur du service étudié. *Référentiel :* NIST SP 800-63B-4, dont la section sur la récupération mérite une lecture complète. *Autorité française :* recommandation de la CNIL, utile pour le choix des données collectées. *Recherche :* A. Beautement, M. A. Sasse et M. Wonham, « The Compliance Budget », NSPW, 2008, montrent que la bonne volonté des salariés face aux règles de sécurité est une ressource limitée, que l'on dépense[^c68-budget].

[^c68-meyer]: L. A. Meyer, S. Romero, G. Bertoli et coauteurs, [*How effective is multifactor authentication at deterring cyberattacks?*](https://arxiv.org/abs/2305.00945), prépublication, 2023 : 99,22 % et 98,56 %.
[^c68-nist]: NIST, [SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html), *Digital Identity Guidelines: Authentication and Authenticator Management*, juillet 2025, sections 3.2.5 et 4.2.
[^c68-cnil]: CNIL, [recommandation relative à l'authentification multifacteur](https://www.cnil.fr/fr/recommandation-mfa), adoptée le 20 mars 2025. Il s'agit d'une recommandation, et non d'une obligation ; nous nous appuyons ici sur des présentations de ce texte.
[^c68-ms]: Chambre des communes, sous-commission de la sécurité économique, [audition du 8 juillet 2025](https://committees.parliament.uk/oralevidence/16268/html). Le président de l'entreprise n'a pas nommé le tiers.
[^c68-budget]: Texte disponible auprès de l'[University College London](https://discovery.ucl.ac.uk/id/eprint/1301853/).

---
