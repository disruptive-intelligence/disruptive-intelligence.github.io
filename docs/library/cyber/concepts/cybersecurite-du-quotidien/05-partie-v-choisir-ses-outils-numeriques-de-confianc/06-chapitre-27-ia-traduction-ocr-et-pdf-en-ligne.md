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

*Beaucoup d'incidents ne viennent pas d'une attaque, mais d'un mauvais choix d'outil : par confort, par urgence, ou faute d'alternative connue. C'est le chapitre le plus important de la Partie V.*

## 27.1 Le problème : l'externalisation invisible des données

Déposer un fichier sur un convertisseur gratuit, coller un mail dans une IA, transférer un document vers son Gmail pour « travailler ce week-end » : le fichier **sort d'un espace maîtrisé** pour entrer dans un autre, où l'on ne contrôle plus rien.

Les questions qu'on ne se pose pas :

- Où est-il stocké, et combien de temps ?
- Qui peut y accéder ?
- Sert-il à entraîner un modèle, est-il revendu, conservé « par défaut » ?
- Que devient-il si le service est piraté ou racheté ?
- Puis-je le supprimer, et est-ce effectif ?

Pour la plupart des outils gratuits : **on ne sait pas vraiment**.

## 27.2 Les cas concrets

**Convertir, compresser ou fusionner un PDF en ligne** (iLovePDF, Smallpdf et des dizaines d'autres)

- Sans gravité pour un document banal.
- À éviter pour un contrat, un bulletin de salaire, un avis d'imposition, une pièce d'identité, un document interne.
- **À la place** : Aperçu sur Mac, LibreOffice, « Imprimer au format PDF », un logiciel installé.
- **Attention aux faux convertisseurs** : des sites et de petits logiciels « PDF gratuits » servent à installer des programmes malveillants.

**Coller un texte dans une IA grand public** (ChatGPT, Claude, Gemini)

- Selon le service et l'abonnement, les conversations peuvent servir à entraîner les modèles, être conservées ou relues.
- **Le réglage à vérifier dans chaque service** : « améliorer le modèle », « utiliser mes données pour l'entraînement ». Il est souvent actif par défaut sur les comptes personnels.
- **Le lien de partage** d'une conversation la rend publique.
- **Ne jamais y coller** sans cadre de l'organisation :
    - documents internes confidentiels ;
    - données de clients ou RH ;
    - code contenant des secrets, jetons ou clés d'API ;
    - données de santé ;
    - informations financières non publiques ;
    - contrats avec clause de confidentialité ;
    - journaux techniques contenant de vrais identifiants.

**La règle simple** : *« Si je n'ai pas le droit d'envoyer ce document à une personne extérieure, je ne le dépose pas dans un outil externe non validé. »* Elle vaut aussi pour soi : un avis d'imposition collé dans une IA est transmis à un tiers.

**Si l'IA est nécessaire** :

- **Compte entreprise sous contrat** : pas d'entraînement sur les données, accord de sous-traitance (DPA), conformité RGPD. Le bon réflexe au travail.
- **Anonymisation avant collage** : noms remplacés, chiffres modifiés. Acceptable ponctuellement, mais fragile : le contexte trahit souvent la personne ou le projet.
- **IA locale** : modèles ouverts (Mistral, Llama, Gemma) avec Ollama, LM Studio ou GPT4All. Moins puissants, mais rien ne sort de la machine tant qu'on n'active pas de fonction en ligne.
- **IA orientée confidentialité** : **Lumo** (Proton) annonce ne pas conserver de journaux et ne pas entraîner ses modèles sur les conversations.[^q27-lumo] Cela reste une IA distante : le texte est traité sur un serveur.
- **Administration** : La Suite numérique propose un **Assistant IA** aux agents, et la DINUM fournit l'infrastructure **Albert API**.

**Les IA qui agissent (agents, extensions de navigateur)**

- Une IA qui lit vos emails ou navigue à votre place peut **obéir à des instructions cachées** dans une page ou un message (*injection d'instructions*).
- Ne pas lui donner accès à la banque, à l'email principal ou aux démarches. Garder la validation manuelle pour tout envoi, achat ou suppression.
- Pour comprendre le mécanisme : voir le cours *IA et sécurité*.

**Traduire un document confidentiel** : même logique. Préférer la traduction intégrée au système en mode local, ou la version d'entreprise.

**OCR en ligne** : préférer la reconnaissance intégrée au téléphone (Notes et Photos sur iPhone, Google Lens) ou un logiciel installé.

**Signature électronique** :

- Le règlement européen eIDAS distingue la signature **simple**, **avancée** et **qualifiée**. Seule la qualifiée équivaut automatiquement à une signature manuscrite.
- Pour un document important, choisir un prestataire reconnu (Yousign, DocuSign, Adobe Sign…) **et** le bon niveau, pas un outil gratuit inconnu.

## 27.3 Le mélange perso/pro : la fuite par déplacement

- Transférer un document pro vers son Gmail pour le lire ce week-end.
- Déposer un fichier d'entreprise sur son Drive « pour gagner du temps ».
- Envoyer un document interne par son WhatsApp personnel.
- Photographier l'écran du PC pro avec son téléphone (l'image part dans le cloud familial).
- Travailler sur l'ordinateur de la famille.
- Imprimer un document confidentiel chez soi et l'oublier.

**Ce que ça coûte** : une **perte de maîtrise**. On ne sait plus où est le document ni comment le supprimer. Si l'entreprise a un incident, ces copies sont hors de portée ; si votre compte perso est piraté, les données pro partent avec.

**Le réflexe** : les outils validés pour les données pro. S'ils ne conviennent pas, le signaler plutôt que contourner.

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
