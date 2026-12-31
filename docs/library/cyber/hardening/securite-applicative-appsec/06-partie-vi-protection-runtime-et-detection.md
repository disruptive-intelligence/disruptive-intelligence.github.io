---
title: Partie VI — Protection runtime et détection
source: Cyber/05 Hardening/Applications/Sécurité applicative (AppSec).md
note: Sécurité applicative (AppSec)
up:
- - Sécurité applicative (AppSec)
  - index.md
---

*Le code est en production. Cette partie couvre la protection runtime, la détection des attaques web en production, l'investigation d'incidents, et la sécurité des données. C'est ce qui connecte l'AppSec au SOC, au forensic, et à l'IR.*

---


## Chapitre 24 — WAF, RASP et défense en profondeur

Le WAF (Web Application Firewall — reverse proxy qui filtre les requêtes malveillantes ; ModSecurity CRS, AWS WAF, Cloudflare WAF). Ce que le WAF protège (injections basiques, XSS évidents, scanners automatisés, volumétrie) et ce qu'il ne protège PAS (IDOR — la requête est légitime en forme, failles de logique métier, auth failures, SSRF complexes, zero-days). Le WAF est un filet de sécurité, pas une solution — la fondation reste le code sécurisé.

Le RASP (Runtime Application Self-Protection — agent intégré dans l'application, observe le comportement de l'intérieur ; détecte ce que le WAF ne voit pas — injection dans un paramètre JSON imbriqué ; ajoute de la complexité et de la latence). Le bot management (CAPTCHAs, browser fingerprinting — TLS fingerprint, canvas, comportement souris —, rate limiting intelligent).

La stratégie de défense en profondeur : code sécurisé (fondation) → tests automatisés (vérification) → WAF (filet) → monitoring et alerting (détection) → incident response (réaction). Si une couche échoue, la suivante rattrape.

### Utiliser le WAF pour gagner du temps

Une faille est annoncée dans une bibliothèque. La mise à jour demande deux jours de tests. Une règle du WAF peut bloquer la forme d'attaque connue pendant ce délai. C'est précieux. Mais l'attaquant peut changer son message, et une autre route peut éviter le WAF. La règle reçoit donc une date de fin et la mise à jour reste prioritaire.

Commencez par observer ce que la règle aurait bloqué. Un nom de famille, un texte médical ou un morceau de code dans un message peuvent ressembler à une attaque. L'équipe corrige ces cas, active le blocage par étapes et garde un retour rapide. Une protection qui empêche les médecins de travailler sera désactivée pendant la prochaine urgence.

### Vérifier qu'on ne peut pas le contourner

Le WAF contrôle la porte principale. Si le serveur accepte encore des connexions directes depuis Internet, l'attaquant cherche son adresse et passe à côté. L'équipe limite donc les connexions au WAF, vérifie leur identité et contrôle régulièrement les anciennes adresses.

Le bot management pose une autre question : quelles personnes seront gênées ? Un navigateur ancien, un outil d'accessibilité ou un réseau partagé peuvent sembler suspects. Prévoyez une solution pour ces utilisateurs. La sécurité ne consiste pas à exclure tous ceux qui ne ressemblent pas au visiteur moyen.

---


## Chapitre 25 — Logging applicatif et détection d'attaques web

**Quoi logger** : authentification (succès, échecs, lockouts, changements de mot de passe, MFA bypass attempts), autorisation (accès refusés, tentatives d'élévation), actions sensibles (CRUD sur données critiques, exports, partages), erreurs applicatives (500, exceptions, timeouts), événements de sécurité (violations CSP, rate limit hits, WAF blocks).

**Comment logger** : format structuré JSON, request_id unique pour corréler les logs distribués, référence de session non réutilisable (jamais le vrai jeton), user_id, IP source, user-agent, endpoint, méthode HTTP, status code, latence, champ événement. **Quoi NE PAS logger** : mots de passe (même hashés), tokens de session et JWT, clés API, données PII (numéro de sécu, carte bancaire), contenus de formulaires sensibles.

Les **patterns de détection** : brute force (volume de 401/403 depuis une même IP), credential stuffing (IPs multiples, même endpoint, mots de passe variés), scraping (volume de 200 sur les pages de données), injection (patterns SQL/XSS dans les paramètres — loggés par le WAF), IDOR (accès séquentiel à des IDs — `GET /patients/1`, `/patients/2`, `/patients/3`...), et exfiltration (volume de données anormalement élevé sur un endpoint).

L'intégration SIEM : les logs applicatifs alimentent le SOC — corrélation avec les logs infra, les alertes EDR, les événements réseau (renvoi cours SOC). Les règles de détection web sont complémentaires aux règles infra — un SOC sans logs applicatifs est aveugle sur la couche 7.

### Raconter un accès dans un journal

Une ligne « accès refusé » aide peu. L'enquêteur veut savoir quel compte a demandé quelle action, sur quel type d'objet et pourquoi le serveur a refusé. Il n'a pas besoin du diagnostic du patient ni du cookie.

```json
{
  "date": "2026-10-12T14:05:33Z",
  "evenement": "dossier.lecture_refusee",
  "demande_id": "req_7f3a",
  "utilisateur_id": "u_1842",
  "organisation_id": "org_17",
  "objet_type": "dossier_patient",
  "raison": "aucun_lien_de_soin",
  "resultat": "refus"
}
```


Le nom de l'événement reste stable, même si le message affiché change. L'identifiant de la demande permet de retrouver ses autres étapes. Les données ajoutées par un utilisateur doivent être encodées, sinon un retour à la ligne peut fabriquer un faux événement dans certains systèmes.

### Une alerte part d'une histoire

« Plus de 100 erreurs » n'explique rien. SecureHealth choisit une histoire : une personne essaie de lire beaucoup de dossiers avec lesquels elle n'a aucun lien. L'alerte regroupe les refus par compte et par période. Elle indique aussi les accès réussis juste avant et juste après, car un seul succès peut être plus important que cent refus.

L'équipe crée ensuite de faux événements pour tester la règle. Elle mesure le temps avant réception et demande à l'analyste ce qui lui manque. Une alerte utile contient déjà la première requête d'enquête et les raisons normales possibles, comme une migration ou un compte de test.

---


## Chapitre 26 — Forensic et incident response web

La méthodologie IR web en 6 étapes : (1) **Préservation des logs** (avant rotation ou écrasement — exporter les logs applicatifs, reverse proxy, WAF, cloud), (2) **Timeline** (corréler les logs pour reconstituer la chronologie), (3) **Identification du vecteur** (comment l'attaquant a pénétré : vulnérabilité applicative, credentials volés, supply chain), (4) **Évaluation de l'impact** (quelles données, quels comptes, quel périmètre), (5) **Containment** (bloquer IP/session, patcher la vulnérabilité, révoquer les credentials compromis), (6) **Éradication et durcissement** (corriger la vulnérabilité à la source, ajouter des règles de détection).

L'investigation d'un webshell (fichier récent dans le webroot, accès POST vers un fichier PHP/ASPX inhabituel, commandes système dans les logs). L'investigation d'une fuite de données via API (logs d'accès anormaux — volume, patterns séquentiels). L'articulation SOC/forensic infra (quand l'incident web dépasse la couche applicative — le webshell pivote vers l'OS → escalade vers le forensic infra et le cours IR).

### Bloquer sans attendre la fin de l'enquête

Les six étapes ne forment pas une file rigide. Si des dossiers sortent encore, l'équipe bloque le compte ou la route pendant qu'une autre personne copie les journaux. Attendre de connaître toute l'étendue avant d'agir laisserait la fuite continuer. À l'inverse, redémarrer tous les serveurs sans rien conserver peut effacer la preuve et même relancer le programme malveillant.

Une petite équipe se partage les rôles. L'une garde la chronologie, une autre agit sur le service et une troisième informe les responsables. Chaque action reçoit une heure : « 10 h 14, compte 1842 suspendu ». Le soir, cette simple liste devient l'un des documents les plus importants du dossier.

### Répondre à la question des données

L'attaquant avait-il **accès** à 20 000 dossiers, en a-t-il **ouvert** 400 ou en a-t-il **copié** 80 ? Ces trois phrases sont différentes. Les journaux ne permettent pas toujours de répondre complètement. Le rapport sépare alors ce qui est prouvé, probable et inconnu.

L'équipe juridique reçoit rapidement ces éléments avec leurs limites. Elle décide des informations à transmettre dans les délais applicables. Les techniciens continuent d'enquêter et corrigent leur première estimation si nécessaire. Une incertitude expliquée tôt vaut mieux qu'un chiffre définitif annoncé trop vite.

> **🎯 SecureHealth — incident :** SSRF dans le microservice PDF. Détection via logging centralisé (Datadog alerte sur accès metadata AWS). Timeline reconstruite via logs applicatifs + CloudTrail. Containment : rotation credentials IAM en 45 min. Impact limité : rôle IAM minimal (leçon du premier incident). Retex : threat modeling de tout nouveau service, même les « petits » microservices.

---


## Chapitre 27 — Sécurité des données

chiffrement, minimisation et traçabilité

*Ce chapitre reste sur le terrain technique de l'implémentation — pas sur le terrain juridique de la conformité (couvert par le cours GRC).*

Le **chiffrement au repos** : AES-256 pour les données en base (chiffrement par colonne pour les champs sensibles — numéro de sécurité sociale, données médicales), chiffrement du disque (LUKS, BitLocker, EBS encryption), chiffrement des sauvegardes. Le **chiffrement en transit** : TLS 1.3 pour toutes les communications, mTLS entre les microservices (le service mesh le rend transparent). Le chiffrement **par champ** (field-level encryption — les données sensibles sont chiffrées individuellement avant leur arrivée dans la base ; elles restent protégées si l'attaquant obtient seulement la base, mais pas s'il contrôle aussi l'application ou ses clés).

La **minimisation technique** : ne collecter que les données strictement nécessaires à la fonctionnalité (un formulaire d'inscription n'a pas besoin de la date de naissance si l'application ne l'utilise pas). La **pseudonymisation** (remplacer les identifiants directs par des pseudonymes — le lien avec l'identité est conservé mais séparé ; la pseudonymisation est réversible). L'**anonymisation** (irréversible — aucun moyen de relier les données à l'individu). La **suppression effective** : le soft-delete (is_deleted=true) ne supprime pas les données — il les masque dans l'interface. La suppression effective couvre la base active, les copies, les caches et les exports. Pour les sauvegardes, on prévoit une durée de vie courte et on rejoue les suppressions après une restauration. Les journaux conservés pour une obligation de sécurité suivent leur propre durée.

La **traçabilité des accès** : qui a accédé à quelle donnée, quand, depuis quelle IP, pour quelle action. Pour les données de santé (SecureHealth — HDS), la traçabilité est une obligation technique — chaque accès à un dossier patient doit être loggé et auditable. La **tokenisation** pour les données de paiement (PCI-DSS — ne pas stocker les données de carte → utiliser un PSP comme Stripe qui tokenise les cartes ; le token est inutile sans le PSP).

La **séparation des données** : les données de dev/test ne doivent pas contenir de données de production. Les dumps de base de données pour le développement doivent être anonymisés avant transfert.

### Suivre la vie d'une donnée

Un numéro saisi dans un formulaire arrive dans une base, puis dans une sauvegarde, un export, un e-mail et peut-être un journal d'erreur. Protéger seulement la première base laisse quatre copies derrière elle. L'équipe suit donc une donnée réelle ou fictive à travers tout son parcours.

La question la plus efficace vient avant le chiffrement : « Avons-nous besoin de cette donnée ? » Une information jamais collectée ne peut pas être volée. Si elle est nécessaire, demandez ensuite combien de temps et sous quelle forme. L'âge approximatif peut suffire là où une date de naissance complète semblait évidente.

### Tester la suppression

SecureHealth crée un patient fictif, ajoute un document, lance un export puis supprime le compte. Elle cherche ensuite les traces restantes. La recherche retrouve le nom dans le moteur de recherche interne et dans un fichier temporaire. Le bouton « Supprimer » fonctionnait dans la base, mais pas dans le reste du service.

Le même essai est répété après la restauration d'une ancienne sauvegarde. Sans précaution, le patient supprimé revient. L'équipe conserve donc une liste minimale des suppressions à rejouer. Elle documente aussi les données qui doivent être gardées par obligation, avec leur durée et les personnes qui peuvent y accéder.

---
