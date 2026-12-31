---
title: 'Ch.13 — Sécuriser le RAG : sources, RBAC vectoriel et sanitization'
source: Cyber/09 IA & sécurité/IA et sécurité.md
note: IA et sécurité
up:
- - IA et sécurité
  - ../index.md
- - Partie III — Sécuriser le déploiement
  - index.md
---

## 13.1 Contrôle des sources

Seuls les documents validés et provenant de sources approuvées doivent être indexés dans le RAG. Cela suppose un inventaire des sources (SharePoint, Confluence, bases documentaires, tickets résolus), un workflow de validation (qui approuve l’ajout d’une nouvelle source ?), un contrôle d’accès en écriture sur les sources (qui peut modifier un document qui sera indexé ?), et un monitoring des modifications (alerte quand un document source est modifié).

Le RAG poisoning (voir Ch.7) exploite précisément l’absence de ces contrôles. Un prestataire avec un accès en écriture trop large sur le SharePoint peut insérer un document malveillant qui sera indexé sans validation.

**La qualité du fonds documentaire est un sujet de sécurité.** Beaucoup de projets indexent d’abord et trient ensuite. L’assistant répond alors avec une procédure abandonnée depuis trois ans, un brouillon jamais validé ou deux versions contradictoires du même contrat. Personne n’a attaqué qui que ce soit, et la décision prise est mauvaise. Un index sain a donc un responsable par source, une date de péremption par document, et une règle simple : ce qui n’est pas daté ni attribué n’entre pas.

**Le RAG révèle aussi les anciennes erreurs de partage.** Un dossier ouvert à toute l’entreprise par négligence en 2019 ne posait guère de problème tant que personne ne connaissait son existence. L’assistant, lui, le trouve en une question. Avant d’indexer un espace partagé, il faut passer en revue les droits trop larges, en commençant par les dossiers de ressources humaines, de direction et de contentieux. Ce travail ingrat évite l’incident le plus fréquent des assistants bureautiques, celui où aucun contrôle n’a été contourné puisque les droits étaient faux.

## 13.2 RBAC vectoriel en détail

L’implémentation du RBAC vectoriel passe par plusieurs étapes. Lors de l’indexation, chaque chunk de document est enrichi avec les métadonnées de permission : identifiant du propriétaire, groupe(s) autorisé(s), niveau de classification, date de validité. Ces métadonnées sont stockées dans la base vectorielle aux côtés du vecteur d’embedding.

Au moment de la recherche, l’application injecte automatiquement le filtre de droits dans la requête vectorielle, à partir de la session de l’utilisateur. Dans **pgvector**, cela se traduit par une clause `WHERE` sur les colonnes de droits, dans la même requête que la recherche. La base ne renvoie que des lignes autorisées, quel que soit l’ordre d’exécution. Dans **Pinecone, Weaviate ou Qdrant**, c’est un filtre de métadonnées natif, ou un espace séparé par client.

Avec un index approché, le filtre s’applique après le parcours : il faut prévoir un balayage itératif, un index de filtre ou un partitionnement pour ne pas perdre de résultats (ch. 6).

La **Row-Level Security** ajoute un second verrou, puisque la base applique elle-même la règle, même si un développeur oublie la clause. Attention, le propriétaire de la table et les super-utilisateurs y échappent par défaut : l’application se connecte donc avec un compte ordinaire.

Ce contrôle se prête bien à un **test automatisé**. Deux utilisateurs aux droits différents posent la même question ; aucun fragment interdit ne doit apparaître, ni dans la réponse, ni dans les sources, ni dans les journaux visibles.

Le point critique est la synchronisation des permissions : quand les droits d’un utilisateur changent dans le système source (changement d’équipe, de rôle, départ), les filtres du RBAC vectoriel doivent être mis à jour. Un mécanisme de synchronisation régulière (ou en temps réel via webhook) entre l’annuaire (AD/LDAP) et les métadonnées de la base vectorielle est nécessaire.

## 13.3 Sanitization des documents

Avant indexation, chaque document doit être scanné pour détecter les injections cachées. Les vecteurs à chercher incluent le texte invisible (police blanche sur fond blanc, texte en taille 0, texte caché par CSS ou formatage), les instructions dans les métadonnées (propriétés du document, commentaires, champs personnalisés), le contenu encodé (base64, hex, homoglyphes et caractères Unicode invisibles), et les instructions dans les champs de formulaire, les cellules Excel cachées, ou les notes de bas de page.

La sanitization peut être automatisée (extraction de texte brut et comparaison avec le texte visible, détection de patterns d’injection par classificateur ML) mais doit aussi inclure une revue manuelle pour les documents provenant de sources à risque (prestataires, partenaires, sources publiques).

**Limite.** Aucun nettoyage n’est complet. Le document doit rester une donnée non fiable même après contrôle, et l’assistant qui le lit ne doit pas disposer d’un moyen d’envoyer des données dehors.

## 13.4 Traçabilité et anti-exfiltration

Chaque réponse de l’assistant RAG doit citer les sources utilisées — les documents (ou chunks) qui ont été injectés dans le contexte pour produire la réponse. Cette traçabilité permet à l’utilisateur de vérifier la cohérence de la réponse, au monitoring de détecter l’utilisation de documents suspects, et à l’audit de retracer l’origine de toute information.

L’anti-exfiltration complète la traçabilité : un filtre de sortie vérifie que la réponse ne contient pas de données que l’utilisateur n’est pas censé voir (même après le filtrage RBAC — défense en profondeur), de PII non pertinentes pour la requête, ou de patterns d’injection (l’attaquant tente d’injecter du code ou des URLs dans la réponse via un document RAG poisoned).

**Bloquer le chargement automatique.** L’interface n’affiche ni image ni lien vers un domaine externe non approuvé. Cette mesure simple coupe le canal utilisé par EchoLeak (ch. 5).

## 13.5 Quand l’agent cherche lui-même

Le RAG classique prépare un index à l’avance. Les agents travaillent autrement : ils interrogent directement la messagerie, le partage de fichiers, le web ou une base, reformulent leur recherche et recommencent jusqu’à trouver. Cette recherche en direct a un avantage de sécurité réel. Les droits du système source s’appliquent à l’instant, sans copie à synchroniser, et un document supprimé disparaît vraiment.

Elle ouvre en contrepartie trois difficultés. **Le contrôle à l’entrée disparaît** : plus aucun nettoyage ne précède la lecture, et un courriel reçu il y a deux minutes entre tel quel dans le contexte. **Le chemin devient imprévisible** : on ne sait plus à l’avance quelles sources seront lues, ce qui complique le test comme l’audit. **Les sources se mélangent** : une même réponse peut combiner un contrat confidentiel et une page web écrite par un inconnu.

La parade consiste à garder l’étiquette collée à la donnée. Chaque extrait conserve son origine et son niveau de confiance, du début à la fin de la tâche. Dès qu’un contenu externe a été lu, l’agent perd certains droits pour le reste de la session : il ne peut plus envoyer, ni modifier, ni consulter les sources les plus sensibles sans validation. C’est l’application directe de la règle des trois conditions vue au chapitre 5.

-----
