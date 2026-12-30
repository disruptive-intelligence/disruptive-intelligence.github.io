---
title: Chapitre 5 — Inventaire des actifs, classification et propriété
source: Cyber/08 Gouvernance & résilience/Gouvernance & conformité/Gouvernance, risques et conformité (GRC).md
note: Gouvernance, risques et conformité (GRC)
up:
- - Gouvernance, risques et conformité (GRC)
  - ../index.md
- - Partie I — Gouvernance de la sécurité
  - index.md
---

## 5.1 L'inventaire : on ne protège pas ce qu'on ne connaît pas

L'inventaire des actifs est le fondement de toute démarche de sécurité. Il couvre plusieurs natures d'actifs, et l'erreur courante est de s'arrêter à la première :

- le **matériel** : serveurs, postes, équipements réseau, téléphones, objets connectés ;
- les **logiciels** : applications, licences, composants, versions ;
- les **données** : bases, partages de fichiers, flux entre applications ;
- les **services cloud**, qu'il s'agisse d'infrastructure, de plateforme ou de logiciel en ligne ;
- les **comptes et secrets** : comptes à privilèges, comptes de service, certificats, clés d'API ;
- les **personnes clés**, celles qui détiennent un savoir-faire que personne d'autre ne possède.

L'outil de référence est la CMDB (Configuration Management Database), qui enregistre les actifs et surtout leurs liens. Savoir qu'un serveur existe est utile. Savoir qu'il porte la base de données dont dépend la facturation l'est bien davantage, car c'est cette relation qui permet de fixer une priorité de correctif ou un délai de reprise.

Pour le constituer, on croise plusieurs sources au lieu d'en croire une seule : l'annuaire, la console de l'EDR, l'hyperviseur, les consoles cloud, un scan réseau, les contrats et les factures. Chaque écart est une information. Une machine vue par le réseau et absente de l'EDR n'est pas protégée. Une machine présente dans l'annuaire et jamais vue sur le réseau est sans doute à retirer. Un inventaire parfait n'existe pas ; un inventaire dont on connaît le taux de couverture est déjà un outil de pilotage.

ReCyF place d'ailleurs ce recensement en premier objectif, et le prend par le haut : l'entité liste ses activités et ses services, désigne un responsable pour chacun, puis rattache les systèmes d'information qui les supportent. Elle revoit cette liste chaque année et justifie les systèmes qu'elle choisit d'écarter[^c5-recyf].

## 5.2 La classification des données

Classer les données permet de proportionner l'effort. Tout protéger au niveau maximal coûte trop cher et finit par être contourné ; tout protéger au minimum expose l'essentiel. Quatre niveaux suffisent à presque toutes les organisations.

| Niveau | Impact d'une divulgation | Exemples | Mesures attendues |
|---|---|---|---|
| **C0 — Public** | Aucun | Site web, brochures | Contrôle de l'intégrité avant publication |
| **C1 — Interne** | Limité | Procédures, organisation interne | Accès authentifié |
| **C2 — Confidentiel** | Significatif | Données clients, données financières, RH | Chiffrement, accès restreint, partage contrôlé |
| **C3 — Secret** | Critique | Données de santé, stratégie, brevets | Chiffrement fort, traçabilité, besoin d'en connaître strict |

L'étiquette « Secret » d'une entreprise n'a rien à voir avec la classification de défense. Les niveaux *Secret* et *Très Secret* de l'État relèvent de l'instruction générale interministérielle n° 1300, supposent une habilitation et sont protégés pénalement. La mention *Diffusion Restreinte*, elle, n'est pas un niveau de classification mais impose des règles précises, fixées par l'instruction interministérielle n° 901. Une entreprise qui travaille avec l'État évite toute confusion en nommant autrement son niveau le plus élevé, par exemple « Strictement confidentiel ».

**Qui classe ?** Le propriétaire des données, c'est-à-dire le métier, et non l'informatique. Le directeur commercial classe les données commerciales, le directeur R&D classe les données de recherche. L'informatique héberge et applique les mesures ; elle n'est pas en mesure de juger ce que coûterait la fuite d'un fichier de tarifs.

La classification réussit lorsqu'elle change quelque chose au quotidien. On fixe pour chaque niveau des réponses simples : puis-je l'envoyer par courriel ? le déposer dans un espace partagé avec un client ? le copier sur une clé ? le soumettre à un assistant d'intelligence artificielle ? Les outils d'étiquetage aident, mais le classement par défaut fait l'essentiel : un document non étiqueté est traité comme interne, jamais comme public.

## 5.3 Le propriétaire, clé de voûte du dispositif

Un actif sans propriétaire n'est jamais corrigé, jamais revu et jamais supprimé. Le propriétaire est la personne qui répond de l'actif : il fixe son niveau de criticité, valide les accès, accepte ou refuse les risques qui le concernent et finance son maintien. C'est un responsable métier, identifié par sa fonction et pas seulement par son nom, pour que la charge soit transmise quand la personne change de poste.

Le test est rapide. On prend dix applications au hasard et l'on demande qui autorise l'arrêt de chacune pour maintenance. Si la réponse est « il faudrait demander », l'application n'a pas de propriétaire.

## 5.4 Le Shadow IT

Les services souscrits par les métiers sans validation de l'informatique sont un angle mort majeur : personne ne les sauvegarde, personne ne retire les accès des partants, personne n'a lu les conditions d'hébergement. L'usage non déclaré d'outils d'intelligence artificielle en est la forme la plus récente.

On les détecte par recoupement : un CASB (Cloud Access Security Broker), l'analyse des requêtes DNS, la liste des applications autorisées à se connecter à l'annuaire d'entreprise et, tout simplement, les relevés de cartes bancaires professionnelles. La réponse mérite plus de réflexion que la détection. La CNIL rappelle que l'informatique fantôme révèle parfois un besoin réel que l'organisation n'a pas su couvrir. Interdire sans proposer d'alternative déplace le problème vers des comptes personnels. On trie donc : régulariser ce qui est utile et maîtrisable, remplacer ce qui ne l'est pas, fermer ce qui est dangereux, et ouvrir un circuit de demande assez rapide pour que personne n'ait intérêt à le contourner.

[^c5-recyf]: ANSSI, [Référentiel Cyber France (ReCyF)](https://messervices.cyber.gouv.fr/nis2), version 2.5, objectif 1 ; [fiche pratique Gouvernance de la sécurité numérique](https://messervices.cyber.gouv.fr/documents-guides/Fiche_Gouvernance_securite_numerique_VF.pdf), décembre 2026.

---
