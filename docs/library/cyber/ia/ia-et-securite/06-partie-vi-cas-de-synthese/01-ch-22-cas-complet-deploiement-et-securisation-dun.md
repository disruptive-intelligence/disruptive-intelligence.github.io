---
title: 'Ch.22 — Cas complet : déploiement et sécurisation d’un assistant RAG (NovaSanté)'
source: Cyber/09 IA & sécurité/IA et sécurité.md
note: IA et sécurité
up:
- - IA et sécurité
  - ../index.md
- - Partie VI — Cas de synthèse
  - index.md
---

## 22.1 Contexte et architecture

Ce cas de synthèse rassemble l’ensemble du fil rouge sur l’assistant RAG pour les 80 gestionnaires de sinistres de NovaSanté. L’architecture retenue est la suivante : serveur d’inférence on-premise (Ollama avec un modèle ouvert de 7 à 8 milliards de paramètres, remplacé quand une génération plus récente réussit mieux le jeu de tests interne), base vectorielle pgvector sur PostgreSQL (serveur dédié, chiffré at rest), backend FastAPI (API REST avec authentification JWT, intégration LDAP pour les permissions), reverse proxy Nginx avec mTLS pour l’accès utilisateur, et pipeline d’indexation (extraction de texte avec Apache Tika, chunking par paragraphe avec overlap, embedding via modèle multilingual-e5-large, stockage dans pgvector avec métadonnées de permission).

**Pourquoi l’interne ?** NovaSanté veut garder la maîtrise des données de santé et des journaux, et éviter les transferts hors UE. Ce choix n’est pas dicté par le HDS seul : un service cloud certifié aurait été possible, avec un autre dossier de risques (ch. 21).

**Pourquoi un petit modèle ?** C’est un compromis avec le matériel disponible (deux GPU A10G). La qualité dépend surtout de la recherche documentaire : un bon classement des passages compte plus que quelques milliards de paramètres. En contrepartie, un petit modèle résiste moins bien aux injections : les contrôles autour de lui sont indispensables.

## 22.2 Threat model spécifique

Le plus grave des risques retenus par Karim est l’**injection indirecte** par un document du SharePoint (criticité élevée) : un prestataire autorisé à écrire peut y insérer une fausse procédure. La **fuite entre agences** est jugée au même niveau, si les droits ne sont pas appliqués dans la recherche. Un troisième risque élevé a été ajouté après la note du C4 (ch. 16) : l’**exposition** d’un serveur du projet laissé accessible depuis Internet pendant les tests.

Trois risques sont jugés modérés. L’**hallucination** peut inventer une procédure ou un plafond. Les **journaux** contiennent des données de santé, puisque questions et réponses y figurent en clair. L’**indisponibilité** du serveur d’inférence, enfin, priverait les gestionnaires de leur base documentaire.

## 22.3 Implémentation des contrôles

**RBAC vectoriel.** Chaque chunk indexé est enrichi avec trois métadonnées de permission : `agence_id` (l’agence propriétaire du dossier), `gestionnaire_id` (le gestionnaire attitré), et `access_level` (standard, restreint-juridique, confidentiel-direction). Le retriever filtre par `(agence_id = $user_agence AND access_level = 'standard') OR gestionnaire_id = $user_id`.

La règle est appliquée deux fois : par l’application, puis par la Row-Level Security de PostgreSQL. Comme l’index vectoriel est approché, l’équipe active le balayage itératif et mesure le nombre de résultats rendus aux petites agences, les plus exposées aux résultats manquants (ch. 6).

**Sanitization.** Chaque document est scanné avant indexation : extraction de texte avec Apache Tika, comparaison du texte extrait avec le rendu visuel (détection de texte invisible), recherche de patterns d’injection (instructions en langage naturel hors contexte documentaire), et validation par le référent documentaire de chaque service pour les documents critiques (procédures, règlements).

**Guardrails.** En entrée : détection de prompt injection (classificateur fine-tuné sur des exemples d’injection), limitation de la taille du prompt, détection de requêtes hors périmètre (le gestionnaire ne doit pouvoir poser que des questions liées à la gestion de sinistres). En sortie : détection de PII non pertinentes dans la réponse, vérification que la réponse cite au moins une source RAG (réduction des hallucinations), et filtrage des marqueurs de données de santé (diagnostics, traitements) qui ne devraient pas apparaître dans les réponses standards.

**Sortie.** L’interface n’affiche aucune image externe et aucun lien hors du domaine de NovaSanté. Le serveur n’a pas d’accès sortant vers Internet.

**Monitoring.** Intégration SIEM (Splunk) avec alertes sur les tentatives d’injection détectées, les requêtes hors périmètre, les modifications de documents sources, et les anomalies de volume (un gestionnaire qui pose 200 requêtes en une heure).

## 22.4 Checklist go/no-go

La gate de sécurité vérifie :

- [ ] droits dans la recherche testés entre agences ;
- [ ] nettoyage des documents actif ;
- [ ] filtres d’entrée et de sortie en place ;
- [ ] AIPD validée par le DPO ;
- [ ] red teaming accepté : Garak, puis tests manuels d’injection indirecte par une personne qui connaît les défenses ;
- [ ] alertes SIEM opérationnelles ;
- [ ] politique d’usage communiquée et utilisateurs formés (utiliser, éviter, signaler) ;
- [ ] aucun service du projet exposé sur Internet ;
- [ ] plan de réponse à incident IA écrit et testé.

## 22.5 L’incident : injection indirecte via document frauduleux

Six semaines après le go-live, un prestataire externe avec accès en écriture au SharePoint « Procédures sinistres » insère un document contenant des instructions d’injection indirecte cachées en texte blanc et de fausses procédures de remboursement. Le pipeline de réindexation tourne toutes les 6 heures — le document est indexé.

**Détection.** Un gestionnaire signale une réponse inhabituelle de l’assistant : celui-ci recommande de transférer un dossier à une adresse email externe inconnue. Le monitoring détecte parallèlement une modification récente sur le SharePoint source par un compte prestataire.

**Confinement.** Karim active le kill switch de l’assistant (mise hors service immédiate). La base vectorielle est isolée. Le document malveillant est identifié, **copié avec ses métadonnées et ses versions pour l’enquête**, puis retiré du SharePoint. Le compte du prestataire est suspendu et ses sessions révoquées.

**Investigation.** L’équipe analyse les logs de l’assistant pour identifier toutes les requêtes qui ont utilisé le document malveillant comme source RAG. Résultat : 14 réponses contaminées sur 3 jours, touchant 8 gestionnaires. L’injection visait à faire envoyer des dossiers à l’extérieur : l’équipe interroge donc les 8 gestionnaires et contrôle la messagerie. Aucun dossier n’est parti. L’investigation forensique sur le compte prestataire est lancée.

**Remédiation.** Le document est purgé de la base vectorielle. L’indexation est relancée avec un scan de sanitization complet de toutes les sources. Le monitoring est renforcé : alerte immédiate sur toute modification SharePoint par un compte non-DSI. Le workflow de validation avant indexation est implémenté (toute modification doit être approuvée par un référent documentaire avant réindexation).

**Communication.** Les 8 gestionnaires sont informés individuellement. Reste à qualifier l’incident, et c’est le travail du DPO. Une **violation de données personnelles** couvre la perte de confidentialité, d’intégrité **ou** de disponibilité (article 4, point 12, du RGPD) : l’absence d’exfiltration ne suffit donc pas à conclure.

Ici, le document falsifié portait sur des procédures. Aucune donnée d’assuré n’a été modifiée ni transmise, et le DPO conclut à un incident de sécurité, sans violation de données personnelles. Le raisonnement et les preuves sont consignés. Si un seul dossier était parti, l’entrée au registre des violations était obligatoire, et la notification à la CNIL sous 72 heures probable, s’agissant de données de santé.

Le COMEX reçoit un rapport factuel et un plan de remédiation.

**Retex.** Le threat model est mis à jour avec le vecteur « prestataire avec accès en écriture sur les sources RAG ». Le contrôle d’accès en écriture est revu : seuls les référents documentaires internes ont désormais l’accès en écriture direct, les prestataires passent par un workflow de soumission avec validation.

## 22.6 Ce que ce cas enseigne

Aucun des contrôles techniques n’a arrêté l’attaque. Le nettoyage a laissé passer le document, le filtre d’entrée regardait la question de l’utilisateur et non le contenu lu, et la réponse contaminée semblait parfaitement normale. **C’est une personne qui a donné l’alerte**, parce qu’elle connaissait son métier et trouvait l’adresse étrange. Elle l’a fait en quelques minutes, parce qu’elle savait à qui s’adresser.

Deux choses ont ensuite limité les dégâts. L’assistant ne pouvait rien envoyer lui-même : il ne pouvait que conseiller, et il fallait un humain pour agir. Les journaux, eux, permettaient de retrouver les quatorze réponses. Sans cette trace, NovaSanté aurait dû prévenir ses 80 gestionnaires et relire trois jours d’activité.

Le cas montre aussi une limite de l’organisation. Le document est resté trois jours en ligne. Le prestataire avait un droit d’écriture que personne n’avait réexaminé depuis deux ans, et ce droit était anodin tant que le SharePoint n’était lu que par des humains. **Brancher une IA sur un système change la valeur de tous les droits existants sur ce système.** C’est la vérification à faire avant chaque nouvelle source.

-----
