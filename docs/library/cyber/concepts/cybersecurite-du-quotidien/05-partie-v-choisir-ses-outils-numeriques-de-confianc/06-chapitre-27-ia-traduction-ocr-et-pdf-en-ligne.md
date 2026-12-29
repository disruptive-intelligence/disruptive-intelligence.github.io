---
title: Chapitre 27 — IA, traduction, OCR et PDF en ligne
source: Cyber/11 Concepts/Au quotidien/Cybersécurité du quotidien.md
note: Cybersécurité du quotidien
up:
- - Cybersécurité du quotidien
  - ../index.md
- - Partie V — Choisir ses outils numériques de confiance
  - index.md
---

pratique ou fuite invisible ?

*Beaucoup d'incidents du quotidien ne viennent pas d'une attaque sophistiquée, mais d'un mauvais choix d'outil : par confort, par urgence, ou par manque d'alternative connue. C'est probablement le chapitre le plus important de la Partie V — envoyer ses données sans s'en rendre compte à un outil en ligne est devenu l'une des fuites les plus banales.*

## 27.1 Le problème : l'externalisation invisible des données

Quand on dépose un fichier sur un convertisseur PDF gratuit, qu'on colle un mail dans un assistant IA pour le résumer, ou qu'on transfère un document professionnel vers son Gmail personnel pour « travailler ce weekend », on ne fait pas une erreur de sécurité au sens classique. On fait une **délégation invisible** : le fichier sort de son périmètre maîtrisé, et entre dans un périmètre sur lequel on n'a aucun contrôle réel.

Les questions qu'on ne se pose pas :

- Où le fichier est-il stocké, et pour combien de temps ?
- Qui peut y accéder ?
- Sert-il à entraîner un modèle, est-il revendu, ou simplement conservé « par défaut » ?
- Si le service est piraté demain, mon fichier sera-t-il exposé ?
- Si je veux supprimer le fichier, est-ce que je peux ? Et la suppression est-elle effective ?

Pour la majorité des outils gratuits en ligne, la réponse à toutes ces questions est : **on ne sait pas vraiment**. Et même si les conditions d'utilisation sont rassurantes, elles peuvent changer, l'éditeur peut être racheté, ou l'éditeur peut être piraté.

## 27.2 Les cas concrets

**Convertir, compresser, fusionner un PDF** sur un site gratuit (iLovePDF, Smallpdf, et des dizaines d'autres) : l'usage est massif et la majorité des utilisations sont sans gravité. Mais déposer un **contrat client**, un **bulletin de salaire**, un **avis d'imposition**, une **CNI numérisée**, ou un **document interne** sur un service tiers gratuit pose un vrai problème — le document quitte votre environnement, sa durée de conservation est floue, et aucun contrat ne vous lie à ce prestataire. Pour ces cas, préférer un outil local : Aperçu sur macOS, LibreOffice, « Imprimer au format PDF », ou un logiciel installé.

Il existe aussi de **faux convertisseurs**. Des sites et de petits logiciels « PDF gratuits » servent surtout à installer des programmes malveillants, et ils apparaissent volontiers dans les annonces des moteurs de recherche.

**Coller un texte dans une IA conversationnelle publique** (ChatGPT, Claude, Gemini grand public) pour le résumer, le traduire, le reformuler : l'usage est devenu quotidien. Selon le service et l'abonnement, les conversations peuvent servir à entraîner les modèles, être conservées ou relues.

Un réglage est donc à vérifier dans chaque service. Il s'appelle « améliorer le modèle » ou « utiliser mes données pour l'entraînement », et il est souvent actif par défaut sur les comptes personnels. Se méfier aussi du **lien de partage** d'une conversation, qui la rend publique.

Les éléments à NE JAMAIS coller dans une IA grand public sans cadre de l'organisation :

- Documents internes confidentiels (rapports, comptes rendus, présentations stratégiques)
- Données clients (noms, emails, adresses, identifiants)
- Données RH (bulletins de salaire, évaluations, contrats)
- Code source avec secrets, jetons ou clés d'API
- Données de santé (résultats médicaux, ordonnances, dossiers patients)
- Informations financières non publiques
- Documents juridiques (contrats avec clauses de confidentialité)
- Journaux ou exports techniques contenant de vrais identifiants

La **règle simple** : *« Si je n'aurais pas le droit d'envoyer ce document à une personne extérieure, je ne dois pas le déposer dans un outil externe non validé. »* Cette règle s'applique aussi à l'usage personnel — un avis d'imposition collé dans une IA pour le « comprendre » est en train d'être transmis à un service tiers dont la politique de conservation n'est pas claire.

**Si l'usage de l'IA est nécessaire**, plusieurs solutions existent, à choisir selon ce que l'on y met.

Au travail, le bon réflexe est le **compte d'entreprise sous contrat** : pas d'entraînement sur les données, un accord de sous-traitance (DPA) et une conformité au RGPD. C'est l'organisation qui a négocié ces garanties, pas vous qui les espérez.

L'**anonymisation avant collage** consiste à remplacer les noms, modifier les chiffres et retirer les identifiants. Elle est acceptable ponctuellement, mais fragile : le contexte trahit souvent la personne ou le projet, surtout dans un petit secteur.

Une **IA locale** tourne sur sa propre machine. Des modèles ouverts comme **Mistral**, **Llama** ou **Gemma** s'utilisent avec **Ollama**, **LM Studio** ou **GPT4All**. Ils sont plus modestes que les grands modèles distants, mais rien ne sort de l'ordinateur tant qu'on n'active pas de fonction en ligne.

Entre les deux, il existe des **services orientés vers la confidentialité**. **Lumo**, l'assistant de Proton, annonce ne pas conserver de journaux et ne pas entraîner ses modèles sur les conversations.[^q27-lumo] Ces garanties sont sérieuses, mais une IA distante reste une IA distante : le texte est traité sur un serveur pour produire la réponse.

Dans l'**administration**, La Suite numérique propose un **Assistant IA** aux agents, et la DINUM fournit l'infrastructure **Albert API**.

Comme pour les autres outils, **aucune solution n'est « parfaite » dans l'absolu** : une IA locale a des limites de capacités, un service en ligne évolue dans le temps, une IA d'entreprise dépend du contrat signé. Le bon choix dépend du niveau de sensibilité du contenu et des obligations de l'organisation.

**Les IA qui agissent** (agents, extensions de navigateur) posent une question nouvelle. Une IA qui lit vos emails ou navigue à votre place peut **obéir à des instructions cachées** dans une page ou un message : c'est l'*injection d'instructions*. Elle ne distingue pas toujours ce que vous lui demandez de ce qu'elle lit. Ne pas lui donner accès à la banque, à l'email principal ou aux démarches, et garder la validation manuelle pour tout envoi, achat ou suppression. Le mécanisme est expliqué dans le cours *IA et sécurité*.

**Traduire un document confidentiel** dans un traducteur web gratuit : même logique que l'IA. Préférer un outil intégré au système (comme la traduction d'Apple en mode local), ou la version d'entreprise d'un traducteur.

**Outils OCR en ligne** pour scanner un document : un scan d'identité, de bulletin médical, ou de contrat envoyé à un OCR en ligne quitte votre environnement. Préférer les fonctions de reconnaissance intégrées au téléphone (Notes et Photos sur iPhone, Google Lens) ou un logiciel installé.

**Signature électronique.** Le règlement européen eIDAS distingue la signature **simple**, **avancée** et **qualifiée**. Seule la qualifiée équivaut automatiquement à une signature manuscrite. Pour un document important, il faut donc choisir un prestataire reconnu (Yousign, DocuSign, Adobe Sign…) **et** le bon niveau, pas un outil gratuit inconnu.

## 27.3 Le mélange perso/pro : la fuite par déplacement

C'est le mauvais réflexe le plus banal et le plus fréquent :

- Transférer un document pro vers son Gmail personnel pour le lire ce weekend
- Déposer un fichier d'entreprise sur son Google Drive personnel pour « gagner du temps »
- Utiliser WhatsApp perso pour envoyer des documents internes sensibles à un collègue
- Photographier l'écran du PC pro avec son téléphone perso pour avoir l'info sous la main (l'image part aussitôt dans le cloud familial)
- Travailler sur l'ordinateur de la famille, que les enfants utilisent aussi
- Imprimer un document confidentiel chez soi et l'oublier

Le problème n'est pas que ces gestes soient « hackés » — c'est qu'ils créent une **perte de maîtrise** : on ne sait plus où est le document, qui peut y accéder, combien de temps il reste disponible, et comment le supprimer. Si l'entreprise subit un incident, ces fichiers personnels sont hors du périmètre de réponse. Si le particulier subit un incident (compte perso piraté, téléphone volé), les données pro sont compromises.

Le **réflexe** : utiliser exclusivement les outils validés par l'organisation pour les données pro. Si l'organisation n'a pas l'outil adapté, le signaler — c'est un manque qui doit être traité par l'IT, pas contourné par chaque salarié.

## 27.4 Les 4 questions à se poser avant de déposer un fichier

> **Avant d'envoyer ou de déposer un fichier, se poser 4 questions :**
>
> 1. Le document contient-il des données personnelles, professionnelles, médicales, bancaires ou confidentielles ?
> 2. Est-ce que je sais où le fichier est envoyé, et qui peut y accéder ?
> 3. Est-ce que je sais combien de temps il sera conservé, et si je peux le supprimer ?
> 4. Si je suis salarié(e) : mon organisation autorise-t-elle cet outil pour ce type de données ?
>
> Si la réponse à l'une de ces questions est floue, **ne pas déposer le fichier**. Trouver une alternative locale, une alternative validée, ou demander à l'IT.

> **🔵 Lina — Épisode 7 :** Lina doit préparer un document de synthèse pour un client à partir d'un long rapport interne de 80 pages. Elle pense le coller dans une IA grand public pour gagner du temps sur le résumé. Elle s'arrête : le rapport contient des données financières clients, des noms de personnes, des éléments stratégiques. Coller ce contenu dans un service grand public serait une fuite — le rapport est sous accord de confidentialité avec le client. Elle utilise l'outil IA d'entreprise (qui a une politique de non-rétention contractuelle), ou à défaut, elle anonymise fortement le contenu avant collage : noms remplacés, chiffres modifiés, projets renommés. C'est plus long mais c'est conforme.

[^q27-lumo]: Proton, [Lumo](https://proton.me/lumo).

---

<a id="chapitre-28"></a>
