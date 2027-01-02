---
title: Taxonomie de la cybersécurité
source: Cyber/11 Concepts/Cartes & familles/Taxonomie de la cybersécurité.md
format: cours
revue: '2027-01-02'
---

## Référentiel complet de taxonomie cyber — principes, familles d'attaques, défenses et raisonnement SOC/IR

**Principes, attaques, défenses et réponse à incident**

Ce référentiel rassemble **14 parties, 319 chapitres et 10 annexes**. Il relie les familles d’attaques aux moyens de défense et propose des cas d’investigation ainsi que des tableaux de correspondance.

> **Nature de ce document.** C'est un *référentiel structurant* (une taxonomie), exhaustif **en largeur**. Il donne la carte du territoire et le raisonnement ; les cours spécialisés de la bibliothèque approfondissent ensuite chaque domaine (CTI, forensic, AD, cloud, web, malware…). Sa force est de *ranger, relier et raisonner*, pas de tout détailler en profondeur opérationnelle.

> **Fil rouge du cours :** `actif → menace → vulnérabilité → risque → attaque → impact → détection → réponse → remédiation`

> **Posture :** légal, défensif, pédagogique. Mécanismes, impacts, signaux de détection et défenses — sans payload offensif ni procédure d'exploitation.

---

### Parcours de lecture

**Fondations, principes défensifs, GRC**
Introduction · Partie 1 (fondations : actif, menace, vulnérabilité, risque, CIA, AAA, surfaces, contrôles) · Partie 2 (principes : défense en profondeur, moindre privilège, Zero Trust, assume breach, tiering, hardening, secure by design, threat modeling, sauvegarde) · Partie 3 (GRC : PSSI, analyse de risque, homologation, gestion des vulnérabilités/actifs, classification, audit, sensibilisation, supply chain, crise). Chapitres 1–39.

**Surfaces d'attaque & vulnérabilités**
Partie 4 (22 surfaces : poste, serveur, réseau, AD/IAM, web, API, cloud, conteneurs, CI/CD, messagerie, navigateur, mobile, IoT, OT/ICS, Wi-Fi, VPN, SaaS, identité, données, humain, physique, firmware) · Partie 5 (20 familles de vulnérabilités, vocabulaire CWE). Chapitres 40–81.

**Attaques web et applicatives**
Partie 6 : Broken Access Control, IDOR/BOLA, élévation de privilèges, famille XSS complète, famille SQLi complète, command/LDAP/XPath injection, SSTI, XXE, SSRF (+blind/métadonnées), file inclusion (LFI/RFI/traversal), upload, Zip Slip, désérialisation, CSRF, clickjacking, CORS, open redirect, host header, request smuggling, cache poisoning, web cache deception, prototype pollution, rate limit bypass, business logic, GraphQL. Chapitres 82–126.

**Réseau et infrastructure**
Partie 7 : reconnaissance/scan, énumération, sniffing, spoofing (ARP/DNS/DHCP), DNS tunneling, MITM, replay, downgrade, exploitation de services, SMB/RDP/VPN, pivoting, tunneling, lateral movement, DoS/DDoS, reflection/amplification, botnet, VLAN hopping, Wi-Fi evil twin, rogue AP, deauth, BGP hijacking. Chapitres 127–154.

**Identité, Active Directory et privilèges**
Partie 8 : identité-périmètre, structure AD, Kerberos/NTLM/LDAP, comptes, tiering, Kerberoasting, AS-REP roasting, spraying/brute force/stuffing, pass-the-hash/ticket, overpass-the-hash, golden/silver ticket, DCSync/DCShadow, abus de délégation/RBCD, GPO/ACL abuse, shadow credentials, AD CS abuse, credential dumping, lateral movement Windows, PAM/bastion. Chapitres 155–183.

**Malware, phishing et client-side**
Partie 9 : classification des malwares (virus, ver, trojan, ransomware, wiper, spyware, infostealer, RAT, backdoor, loader/dropper/downloader, rootkit/bootkit, fileless, macro, LotL/LOLBins) ; ingénierie sociale (phishing, spear/whaling, smishing, vishing, quishing, BEC, malspam, drive-by, malvertising, SEO poisoning, watering hole, MFA fatigue, consent phishing). Chapitres 184–217.

**Cloud, API, conteneurs et supply chain**
Partie 10 : principes cloud/responsabilité partagée, IAM cloud, buckets/secrets/clés, métadonnées, élévation/lateral movement cloud, API (BOLA/BFLA/exposition/consommation), Kubernetes RBAC, container escape, images/registres, CI/CD, pipeline poisoning, dependency confusion, typosquatting, paquets/build compromis, signature/intégrité, SBOM, secrets management. Chapitres 218–244.

**SOC/réponse, défenses, synthèse + annexes**
Partie 11 (détection/SOC/IR : événement→alerte→incident, IOC/IOA/TTP, SIEM/EDR/NDR/SOAR, triage→qualification→escalade→investigation→confinement→éradication→rétablissement→REX, forensic, timeline, crise, PRA/PCA) · Partie 12 (taxonomie des défenses, reliées aux attaques) · Partie 13 (synthèse : classer/relier/prioriser, carte mentale, erreurs de raisonnement) · **Partie 14 (cas filés d'investigation SOC/IR : phishing, Kerberoasting, malware poste, exfiltration cloud, ransomware, SSRF métadonnées)** · Annexes A–J (glossaire, tableau de correspondance central multi-colonnes, tableaux surface/cadres, fiches réflexes, mini-cas, métiers, apprentissage légal, bibliographie, schémas ASCII). Chapitres 245–319.

---

### Cadres de référence mobilisés

NIST CSF 2.0 · MITRE ATT&CK · MITRE D3FEND · MITRE CAPEC · CWE · OWASP Top 10 · OWASP API Security Top 10 · OWASP ASVS · SLSA/SBOM · ISO 27001/27005 · EBIOS RM · CIS · KEV (CISA).

### Comment utiliser ce cours

1. **Lecture suivie** pour construire une vue d’ensemble des 14 parties.
2. **Lecture par besoin** pour consulter une surface d’attaque (partie 4), une famille d’attaques (parties 6 à 10) ou une défense (partie 12).
3. **Référence rapide** dans les annexes A à J (glossaire, tableaux et fiches réflexes).
4. **Méthode de raisonnement** : appliquer les chapitres 306–310 face à toute situation nouvelle.

### Repères de lecture

Encadrés récurrents utilisés tout au long du cours :

- 🎯 **À retenir** — l'essentiel d'un chapitre, mémorisable en une phrase.
- ⚠️ **Erreur fréquente** — la confusion ou la faute classique à éviter.
- 🔧 **Exemple concret** — illustration conceptuelle, jamais un payload offensif.
- 🛡️ **Défense** — les contre-mesures associées.
- 🧭 **Taxonomie** — où ranger la notion, à quoi elle se relie.

**Cadres de référence** mobilisés (utilisés comme ossature, pas recopiés) : NIST Cybersecurity Framework 2.0 (Govern, Identify, Protect, Detect, Respond, Recover), MITRE ATT&CK (tactiques/techniques/sous-techniques), MITRE D3FEND (contre-mesures), MITRE CAPEC (patterns d'attaque), CWE (faiblesses logicielles), OWASP Top 10 / API Security Top 10 / ASVS.

**Posture du cours :** légal, défensif, pédagogique. On explique les *mécanismes*, les *familles*, les *impacts*, les *signaux de détection* et les *défenses*. On ne fournit ni payload exploitable, ni procédure offensive opérationnelle.

---

## Introduction — Pourquoi une taxonomie ?

### Pourquoi la cybersécurité est illisible sans classification

La cybersécurité souffre d'un problème de **volume** et de **vocabulaire**. Un débutant rencontre en quelques jours des centaines de termes — XSS, SSRF, Kerberoasting, EDR, BOLA, golden ticket, MFA fatigue — sans grille de lecture pour les organiser. Le résultat est une connaissance en « liste de courses » : on connaît des noms, mais on ne sait pas les *ranger*, donc on ne sait pas *raisonner*.

Une taxonomie résout ce problème. Elle transforme une liste plate en **arbre** : familles, sous-familles, types, sous-types. Quand une attaque inconnue apparaît, on n'a plus besoin de la connaître par cœur : il suffit de la rattacher à une famille connue, et on hérite immédiatement de tout ce qu'on sait sur cette famille (mécanisme général, impacts probables, défenses applicables).

### Apprendre des attaques isolées vs comprendre des familles

Apprendre « le reflected XSS » isolément, c'est mémoriser un cas. Comprendre « l'injection » comme famille — *mélange de données et de code, exécuté par un interpréteur qui ne distingue pas les deux* — c'est obtenir une clé qui ouvre XSS, SQLi, command injection, LDAP injection, SSTI, etc. La famille donne le **principe** ; les sous-types ne sont que des variations de contexte (un navigateur, une base SQL, un shell, un annuaire LDAP, un moteur de templates).

C'est la différence entre retenir 300 faits et comprendre 12 principes qui génèrent ces 300 faits.

Le schéma suivant montre comment les grandes parties du cours s'enchaînent. On peut y entrer par n'importe quelle case : une alerte conduit à une attaque, une attaque à une faiblesse, une faiblesse à un choix de protection.

```mermaid
flowchart TB
    A["Ce que l'on protège<br/>actifs et surfaces<br/>(parties 1 et 4)"] --> B["Ce qui cède<br/>familles de vulnérabilités<br/>(partie 5)"]
    B --> C["Ce qui se produit<br/>attaques par surface<br/>(parties 6 à 10)"]
    C --> D["Ce que l'on voit et ce que l'on fait<br/>détection et réponse<br/>(parties 11 et 14)"]
    D --> E["Ce que l'on change<br/>principes, contrôles, gouvernance<br/>(parties 2, 3 et 12)"]
    E --> A
```


### Les limites d'une taxonomie

Ranger aide à penser, à condition de ne pas prendre le rangement pour la réalité. Un rançongiciel est à la fois un programme, une intrusion, une extorsion et une crise d'entreprise. Il figure dans une seule partie de ce cours, parce qu'il fallait bien le mettre quelque part. Lorsqu'une situation semble appartenir à deux familles, ne cherchez pas laquelle est la bonne : les deux vous apportent des défenses.

Les référentiels évoluent aussi. En 2025, l'OWASP a rattaché la SSRF au contrôle d'accès, a élargi la catégorie des composants vulnérables à toute la chaîne d'approvisionnement et a créé une catégorie pour la mauvaise gestion des situations exceptionnelles.[^owasp25] En avril 2026, ATT&CK a séparé son ancienne tactique d'évasion en deux.[^att19] Les attaques n'ont pas changé ce jour-là ; seule la manière de les décrire a progressé. Notez donc toujours l'édition que vous utilisez, surtout lorsque vous comparez deux années.

### Le fil rouge du cours

Tout le cours suit une chaîne de raisonnement unique, déclinée encore et encore :

> **comprendre → classer → relier → défendre → répondre**

Et au niveau d'un objet de sécurité, la chaîne canonique est :

> **actif → menace → vulnérabilité → risque → attaque → impact → détection → réponse → remédiation**

Retenez cette chaîne : elle est le squelette de toute la discipline. Chaque chapitre du cours occupe une position précise sur cette chaîne.

🎯 **À retenir** — La cybersécurité ne se mémorise pas, elle se *classe*. Une bonne taxonomie est un multiplicateur : elle vous fait comprendre des attaques que vous n'avez jamais vues.

[^owasp25]: OWASP, [Top 10:2025, introduction](https://owasp.org/Top10/2025/0x00_2025-Introduction/).
[^att19]: MITRE ATT&CK, [notes de version d'avril 2026 (v19)](https://attack.mitre.org/resources/updates/updates-april-2026/).

---

## Sommaire

- [Partie 1 — Fondations de la cybersécurité](01-partie-1-fondations-de-la-cybersecurite.md)
    - [Chapitre 1 — Cybersécurité, sécurité informatique, sécurité des SI](01-partie-1-fondations-de-la-cybersecurite.md#chapitre-1-cybersecurite-securite-informatique-securite-des-si)
    - [Chapitre 2 — Actif, donnée, service, système, identité](01-partie-1-fondations-de-la-cybersecurite.md#chapitre-2-actif-donnee-service-systeme-identite)
    - [Chapitre 3 — Menace, vulnérabilité, risque, impact, vraisemblance](01-partie-1-fondations-de-la-cybersecurite.md#chapitre-3-menace-vulnerabilite-risque-impact-vraisemblance)
    - [Chapitre 4 — Attaque, incident, compromission, intrusion, fuite de données](01-partie-1-fondations-de-la-cybersecurite.md#chapitre-4-attaque-incident-compromission-intrusion-fuite-de-donnees)
    - [Chapitre 5 — Confidentialité, intégrité, disponibilité (triptyque CIA)](01-partie-1-fondations-de-la-cybersecurite.md#chapitre-5-confidentialite-integrite-disponibilite-triptyque-cia)
    - [Chapitre 6 — Authentification, autorisation, traçabilité, imputabilité](01-partie-1-fondations-de-la-cybersecurite.md#chapitre-6-authentification-autorisation-tracabilite-imputabilite)
    - [Chapitre 7 — Surface d'attaque, exposition, chemin d'attaque](01-partie-1-fondations-de-la-cybersecurite.md#chapitre-7-surface-dattaque-exposition-chemin-dattaque)
    - [Chapitre 8 — Contrôles préventifs, détectifs, correctifs et dissuasifs](01-partie-1-fondations-de-la-cybersecurite.md#chapitre-8-controles-preventifs-detectifs-correctifs-et-dissuasifs)
    - [Chapitre 9 — Menace opportuniste vs menace ciblée](01-partie-1-fondations-de-la-cybersecurite.md#chapitre-9-menace-opportuniste-vs-menace-ciblee)
    - [Chapitre 10 — Risque technique vs risque métier](01-partie-1-fondations-de-la-cybersecurite.md#chapitre-10-risque-technique-vs-risque-metier)
- [Partie 2 — Grands principes défensifs](02-partie-2-grands-principes-defensifs.md)
    - [Chapitre 11 — Défense en profondeur](02-partie-2-grands-principes-defensifs.md#chapitre-11-defense-en-profondeur)
    - [Chapitre 12 — Moindre privilège](02-partie-2-grands-principes-defensifs.md#chapitre-12-moindre-privilege)
    - [Chapitre 13 — Besoin d'en connaître](02-partie-2-grands-principes-defensifs.md#chapitre-13-besoin-den-connaitre)
    - [Chapitre 14 — Séparation des tâches](02-partie-2-grands-principes-defensifs.md#chapitre-14-separation-des-taches)
    - [Chapitre 15 — Cloisonnement et segmentation](02-partie-2-grands-principes-defensifs.md#chapitre-15-cloisonnement-et-segmentation)
    - [Chapitre 16 — Microsegmentation](02-partie-2-grands-principes-defensifs.md#chapitre-16-microsegmentation)
    - [Chapitre 17 — Zero Trust](02-partie-2-grands-principes-defensifs.md#chapitre-17-zero-trust)
    - [Chapitre 18 — Assume Breach](02-partie-2-grands-principes-defensifs.md#chapitre-18-assume-breach)
    - [Chapitre 19 — Tiering d'administration](02-partie-2-grands-principes-defensifs.md#chapitre-19-tiering-dadministration)
    - [Chapitre 20 — Bastion, PAM et comptes privilégiés](02-partie-2-grands-principes-defensifs.md#chapitre-20-bastion-pam-et-comptes-privilegies)
    - [Chapitre 21 — Durcissement système](02-partie-2-grands-principes-defensifs.md#chapitre-21-durcissement-systeme)
    - [Chapitre 22 — Réduction de surface d'attaque](02-partie-2-grands-principes-defensifs.md#chapitre-22-reduction-de-surface-dattaque)
    - [Chapitre 23 — Sécurité par défaut](02-partie-2-grands-principes-defensifs.md#chapitre-23-securite-par-defaut)
    - [Chapitre 24 — Secure by design](02-partie-2-grands-principes-defensifs.md#chapitre-24-secure-by-design)
    - [Chapitre 25 — Threat modeling](02-partie-2-grands-principes-defensifs.md#chapitre-25-threat-modeling)
    - [Chapitre 26 — Journalisation et traçabilité](02-partie-2-grands-principes-defensifs.md#chapitre-26-journalisation-et-tracabilite)
    - [Chapitre 27 — Supervision continue](02-partie-2-grands-principes-defensifs.md#chapitre-27-supervision-continue)
    - [Chapitre 28 — Sauvegarde, restauration et résilience](02-partie-2-grands-principes-defensifs.md#chapitre-28-sauvegarde-restauration-et-resilience)
- [Partie 3 — Gouvernance, risque et conformité (GRC)](03-partie-3-gouvernance-risque-et-conformite-grc.md)
    - [Chapitre 29 — PSSI, politiques, standards et procédures](03-partie-3-gouvernance-risque-et-conformite-grc.md#chapitre-29-pssi-politiques-standards-et-procedures)
    - [Chapitre 30 — Analyse de risque](03-partie-3-gouvernance-risque-et-conformite-grc.md#chapitre-30-analyse-de-risque)
    - [Chapitre 31 — Homologation et acceptation du risque](03-partie-3-gouvernance-risque-et-conformite-grc.md#chapitre-31-homologation-et-acceptation-du-risque)
    - [Chapitre 32 — Gestion des vulnérabilités](03-partie-3-gouvernance-risque-et-conformite-grc.md#chapitre-32-gestion-des-vulnerabilites)
    - [Chapitre 33 — Gestion des actifs](03-partie-3-gouvernance-risque-et-conformite-grc.md#chapitre-33-gestion-des-actifs)
    - [Chapitre 34 — Classification de l'information](03-partie-3-gouvernance-risque-et-conformite-grc.md#chapitre-34-classification-de-linformation)
    - [Chapitre 35 — Gestion des exceptions](03-partie-3-gouvernance-risque-et-conformite-grc.md#chapitre-35-gestion-des-exceptions)
    - [Chapitre 36 — Audit et contrôle](03-partie-3-gouvernance-risque-et-conformite-grc.md#chapitre-36-audit-et-controle)
    - [Chapitre 37 — Sensibilisation](03-partie-3-gouvernance-risque-et-conformite-grc.md#chapitre-37-sensibilisation)
    - [Chapitre 38 — Sécurité des tiers et supply chain](03-partie-3-gouvernance-risque-et-conformite-grc.md#chapitre-38-securite-des-tiers-et-supply-chain)
    - [Chapitre 39 — Gestion de crise cyber](03-partie-3-gouvernance-risque-et-conformite-grc.md#chapitre-39-gestion-de-crise-cyber)
- [Partie 4 — Taxonomie des surfaces d'attaque](04-partie-4-taxonomie-des-surfaces-d-attaque.md)
    - [Chapitre 40 — Poste utilisateur](04-partie-4-taxonomie-des-surfaces-d-attaque.md#chapitre-40-poste-utilisateur)
    - [Chapitre 41 — Serveur](04-partie-4-taxonomie-des-surfaces-d-attaque.md#chapitre-41-serveur)
    - [Chapitre 42 — Réseau](04-partie-4-taxonomie-des-surfaces-d-attaque.md#chapitre-42-reseau)
    - [Chapitre 43 — Active Directory et IAM](04-partie-4-taxonomie-des-surfaces-d-attaque.md#chapitre-43-active-directory-et-iam)
    - [Chapitre 44 — Application web](04-partie-4-taxonomie-des-surfaces-d-attaque.md#chapitre-44-application-web)
    - [Chapitre 45 — API](04-partie-4-taxonomie-des-surfaces-d-attaque.md#chapitre-45-api)
    - [Chapitre 46 — Cloud](04-partie-4-taxonomie-des-surfaces-d-attaque.md#chapitre-46-cloud)
    - [Chapitre 47 — Conteneurs et Kubernetes](04-partie-4-taxonomie-des-surfaces-d-attaque.md#chapitre-47-conteneurs-et-kubernetes)
    - [Chapitre 48 — CI/CD](04-partie-4-taxonomie-des-surfaces-d-attaque.md#chapitre-48-cicd)
    - [Chapitre 49 — Messagerie](04-partie-4-taxonomie-des-surfaces-d-attaque.md#chapitre-49-messagerie)
    - [Chapitre 50 — Navigateur](04-partie-4-taxonomie-des-surfaces-d-attaque.md#chapitre-50-navigateur)
    - [Chapitre 51 — Mobile](04-partie-4-taxonomie-des-surfaces-d-attaque.md#chapitre-51-mobile)
    - [Chapitre 52 — IoT](04-partie-4-taxonomie-des-surfaces-d-attaque.md#chapitre-52-iot)
    - [Chapitre 53 — OT / ICS](04-partie-4-taxonomie-des-surfaces-d-attaque.md#chapitre-53-ot-ics)
    - [Chapitre 54 — Wi-Fi](04-partie-4-taxonomie-des-surfaces-d-attaque.md#chapitre-54-wi-fi)
    - [Chapitre 55 — VPN](04-partie-4-taxonomie-des-surfaces-d-attaque.md#chapitre-55-vpn)
    - [Chapitre 56 — SaaS](04-partie-4-taxonomie-des-surfaces-d-attaque.md#chapitre-56-saas)
    - [Chapitre 57 — Identité](04-partie-4-taxonomie-des-surfaces-d-attaque.md#chapitre-57-identite)
    - [Chapitre 58 — Données](04-partie-4-taxonomie-des-surfaces-d-attaque.md#chapitre-58-donnees)
    - [Chapitre 59 — Humain](04-partie-4-taxonomie-des-surfaces-d-attaque.md#chapitre-59-humain)
    - [Chapitre 60 — Physique](04-partie-4-taxonomie-des-surfaces-d-attaque.md#chapitre-60-physique)
    - [Chapitre 61 — Firmware et matériel](04-partie-4-taxonomie-des-surfaces-d-attaque.md#chapitre-61-firmware-et-materiel)
- [Partie 5 — Taxonomie des vulnérabilités](05-partie-5-taxonomie-des-vulnerabilites.md)
    - [Chapitre 62 — Défaut d'authentification](05-partie-5-taxonomie-des-vulnerabilites.md#chapitre-62-defaut-dauthentification)
    - [Chapitre 63 — Défaut d'autorisation](05-partie-5-taxonomie-des-vulnerabilites.md#chapitre-63-defaut-dautorisation)
    - [Chapitre 64 — Injection](05-partie-5-taxonomie-des-vulnerabilites.md#chapitre-64-injection)
    - [Chapitre 65 — Mauvaise validation d'entrée](05-partie-5-taxonomie-des-vulnerabilites.md#chapitre-65-mauvaise-validation-dentree)
    - [Chapitre 66 — Mauvaise gestion de session](05-partie-5-taxonomie-des-vulnerabilites.md#chapitre-66-mauvaise-gestion-de-session)
    - [Chapitre 67 — Mauvaise configuration](05-partie-5-taxonomie-des-vulnerabilites.md#chapitre-67-mauvaise-configuration)
    - [Chapitre 68 — Chiffrement faible ou absent](05-partie-5-taxonomie-des-vulnerabilites.md#chapitre-68-chiffrement-faible-ou-absent)
    - [Chapitre 69 — Fuite d'information](05-partie-5-taxonomie-des-vulnerabilites.md#chapitre-69-fuite-dinformation)
    - [Chapitre 70 — Vulnérabilités mémoire](05-partie-5-taxonomie-des-vulnerabilites.md#chapitre-70-vulnerabilites-memoire)
    - [Chapitre 71 — Dépendances vulnérables](05-partie-5-taxonomie-des-vulnerabilites.md#chapitre-71-dependances-vulnerables)
    - [Chapitre 72 — Logique métier](05-partie-5-taxonomie-des-vulnerabilites.md#chapitre-72-logique-metier)
    - [Chapitre 73 — Race condition](05-partie-5-taxonomie-des-vulnerabilites.md#chapitre-73-race-condition)
    - [Chapitre 74 — Désérialisation](05-partie-5-taxonomie-des-vulnerabilites.md#chapitre-74-deserialisation)
    - [Chapitre 75 — Erreurs de parsing](05-partie-5-taxonomie-des-vulnerabilites.md#chapitre-75-erreurs-de-parsing)
    - [Chapitre 76 — Permissions excessives](05-partie-5-taxonomie-des-vulnerabilites.md#chapitre-76-permissions-excessives)
    - [Chapitre 77 — Exposition de secrets](05-partie-5-taxonomie-des-vulnerabilites.md#chapitre-77-exposition-de-secrets)
    - [Chapitre 78 — Logging insuffisant](05-partie-5-taxonomie-des-vulnerabilites.md#chapitre-78-logging-insuffisant)
    - [Chapitre 79 — Absence de limitation de débit](05-partie-5-taxonomie-des-vulnerabilites.md#chapitre-79-absence-de-limitation-de-debit)
    - [Chapitre 80 — Rupture de frontière de confiance](05-partie-5-taxonomie-des-vulnerabilites.md#chapitre-80-rupture-de-frontiere-de-confiance)
    - [Chapitre 81 — Supply chain logicielle](05-partie-5-taxonomie-des-vulnerabilites.md#chapitre-81-supply-chain-logicielle)
- [Partie 6 — Attaques web et applicatives](06-partie-6-attaques-web-et-applicatives.md)
    - [Chapitre 82 — Broken Access Control](06-partie-6-attaques-web-et-applicatives.md#chapitre-82-broken-access-control)
    - [Chapitre 83 — IDOR / BOLA](06-partie-6-attaques-web-et-applicatives.md#chapitre-83-idor-bola)
    - [Chapitre 84 — Élévation de privilèges verticale et horizontale](06-partie-6-attaques-web-et-applicatives.md#chapitre-84-elevation-de-privileges-verticale-et-horizontale)
    - [Chapitre 85 — XSS — vue d'ensemble](06-partie-6-attaques-web-et-applicatives.md#chapitre-85-xss-vue-densemble)
    - [Chapitre 86 — Reflected XSS](06-partie-6-attaques-web-et-applicatives.md#chapitre-86-reflected-xss)
    - [Chapitre 87 — Stored XSS](06-partie-6-attaques-web-et-applicatives.md#chapitre-87-stored-xss)
    - [Chapitre 88 — DOM-based XSS](06-partie-6-attaques-web-et-applicatives.md#chapitre-88-dom-based-xss)
    - [Chapitre 89 — Blind XSS](06-partie-6-attaques-web-et-applicatives.md#chapitre-89-blind-xss)
    - [Chapitre 90 — Mutation XSS (mXSS)](06-partie-6-attaques-web-et-applicatives.md#chapitre-90-mutation-xss-mxss)
    - [Chapitre 91 — XSS via fichiers, SVG, markdown ou éditeurs riches](06-partie-6-attaques-web-et-applicatives.md#chapitre-91-xss-via-fichiers-svg-markdown-ou-editeurs-riches)
    - [Chapitre 92 — Injection SQL — vue d'ensemble](06-partie-6-attaques-web-et-applicatives.md#chapitre-92-injection-sql-vue-densemble)
    - [Chapitre 93 — Union-based SQL injection](06-partie-6-attaques-web-et-applicatives.md#chapitre-93-union-based-sql-injection)
    - [Chapitre 94 — Error-based SQL injection](06-partie-6-attaques-web-et-applicatives.md#chapitre-94-error-based-sql-injection)
    - [Chapitre 95 — Boolean-based blind SQL injection](06-partie-6-attaques-web-et-applicatives.md#chapitre-95-boolean-based-blind-sql-injection)
    - [Chapitre 96 — Time-based blind SQL injection](06-partie-6-attaques-web-et-applicatives.md#chapitre-96-time-based-blind-sql-injection)
    - [Chapitre 97 — Out-of-band SQL injection](06-partie-6-attaques-web-et-applicatives.md#chapitre-97-out-of-band-sql-injection)
    - [Chapitre 98 — Second-order SQL injection](06-partie-6-attaques-web-et-applicatives.md#chapitre-98-second-order-sql-injection)
    - [Chapitre 99 — NoSQL injection](06-partie-6-attaques-web-et-applicatives.md#chapitre-99-nosql-injection)
    - [Chapitre 100 — Command injection](06-partie-6-attaques-web-et-applicatives.md#chapitre-100-command-injection)
    - [Chapitre 101 — LDAP injection](06-partie-6-attaques-web-et-applicatives.md#chapitre-101-ldap-injection)
    - [Chapitre 102 — XPath injection](06-partie-6-attaques-web-et-applicatives.md#chapitre-102-xpath-injection)
    - [Chapitre 103 — SSTI (Server-Side Template Injection)](06-partie-6-attaques-web-et-applicatives.md#chapitre-103-ssti-server-side-template-injection)
    - [Chapitre 104 — XXE (XML External Entity)](06-partie-6-attaques-web-et-applicatives.md#chapitre-104-xxe-xml-external-entity)
    - [Chapitre 105 — SSRF (Server-Side Request Forgery)](06-partie-6-attaques-web-et-applicatives.md#chapitre-105-ssrf-server-side-request-forgery)
    - [Chapitre 106 — Blind SSRF](06-partie-6-attaques-web-et-applicatives.md#chapitre-106-blind-ssrf)
    - [Chapitre 107 — SSRF vers métadonnées cloud](06-partie-6-attaques-web-et-applicatives.md#chapitre-107-ssrf-vers-metadonnees-cloud)
    - [Chapitre 108 — File inclusion (vue d'ensemble)](06-partie-6-attaques-web-et-applicatives.md#chapitre-108-file-inclusion-vue-densemble)
    - [Chapitre 109 — LFI (Local File Inclusion)](06-partie-6-attaques-web-et-applicatives.md#chapitre-109-lfi-local-file-inclusion)
    - [Chapitre 110 — RFI (Remote File Inclusion)](06-partie-6-attaques-web-et-applicatives.md#chapitre-110-rfi-remote-file-inclusion)
    - [Chapitre 111 — Path traversal / Directory traversal](06-partie-6-attaques-web-et-applicatives.md#chapitre-111-path-traversal-directory-traversal)
    - [Chapitre 112 — Unrestricted file upload](06-partie-6-attaques-web-et-applicatives.md#chapitre-112-unrestricted-file-upload)
    - [Chapitre 113 — Zip Slip (archive extraction abuse)](06-partie-6-attaques-web-et-applicatives.md#chapitre-113-zip-slip-archive-extraction-abuse)
    - [Chapitre 114 — Insecure deserialization](06-partie-6-attaques-web-et-applicatives.md#chapitre-114-insecure-deserialization)
    - [Chapitre 115 — CSRF (Cross-Site Request Forgery)](06-partie-6-attaques-web-et-applicatives.md#chapitre-115-csrf-cross-site-request-forgery)
    - [Chapitre 116 — Clickjacking](06-partie-6-attaques-web-et-applicatives.md#chapitre-116-clickjacking)
    - [Chapitre 117 — CORS misconfiguration](06-partie-6-attaques-web-et-applicatives.md#chapitre-117-cors-misconfiguration)
    - [Chapitre 118 — Open redirect](06-partie-6-attaques-web-et-applicatives.md#chapitre-118-open-redirect)
    - [Chapitre 119 — Host header injection](06-partie-6-attaques-web-et-applicatives.md#chapitre-119-host-header-injection)
    - [Chapitre 120 — HTTP request smuggling](06-partie-6-attaques-web-et-applicatives.md#chapitre-120-http-request-smuggling)
    - [Chapitre 121 — Cache poisoning](06-partie-6-attaques-web-et-applicatives.md#chapitre-121-cache-poisoning)
    - [Chapitre 122 — Web cache deception](06-partie-6-attaques-web-et-applicatives.md#chapitre-122-web-cache-deception)
    - [Chapitre 123 — Prototype pollution](06-partie-6-attaques-web-et-applicatives.md#chapitre-123-prototype-pollution)
    - [Chapitre 124 — Rate limit bypass](06-partie-6-attaques-web-et-applicatives.md#chapitre-124-rate-limit-bypass)
    - [Chapitre 125 — Business logic abuse](06-partie-6-attaques-web-et-applicatives.md#chapitre-125-business-logic-abuse)
    - [Chapitre 126 — GraphQL abuse](06-partie-6-attaques-web-et-applicatives.md#chapitre-126-graphql-abuse)
- [Partie 7 — Attaques réseau et infrastructure](07-partie-7-attaques-reseau-et-infrastructure.md)
    - [Chapitre 127 — Reconnaissance et scan](07-partie-7-attaques-reseau-et-infrastructure.md#chapitre-127-reconnaissance-et-scan)
    - [Chapitre 128 — Énumération](07-partie-7-attaques-reseau-et-infrastructure.md#chapitre-128-enumeration)
    - [Chapitre 129 — Sniffing](07-partie-7-attaques-reseau-et-infrastructure.md#chapitre-129-sniffing)
    - [Chapitre 130 — Spoofing (vue d'ensemble)](07-partie-7-attaques-reseau-et-infrastructure.md#chapitre-130-spoofing-vue-densemble)
    - [Chapitre 131 — ARP spoofing](07-partie-7-attaques-reseau-et-infrastructure.md#chapitre-131-arp-spoofing)
    - [Chapitre 132 — DNS spoofing](07-partie-7-attaques-reseau-et-infrastructure.md#chapitre-132-dns-spoofing)
    - [Chapitre 133 — DNS tunneling](07-partie-7-attaques-reseau-et-infrastructure.md#chapitre-133-dns-tunneling)
    - [Chapitre 134 — DHCP spoofing](07-partie-7-attaques-reseau-et-infrastructure.md#chapitre-134-dhcp-spoofing)
    - [Chapitre 135 — Man-in-the-Middle (MITM)](07-partie-7-attaques-reseau-et-infrastructure.md#chapitre-135-man-in-the-middle-mitm)
    - [Chapitre 136 — Replay attack](07-partie-7-attaques-reseau-et-infrastructure.md#chapitre-136-replay-attack)
    - [Chapitre 137 — Downgrade attack](07-partie-7-attaques-reseau-et-infrastructure.md#chapitre-137-downgrade-attack)
    - [Chapitre 138 — Exploitation de service exposé](07-partie-7-attaques-reseau-et-infrastructure.md#chapitre-138-exploitation-de-service-expose)
    - [Chapitre 139 — SMB abuse](07-partie-7-attaques-reseau-et-infrastructure.md#chapitre-139-smb-abuse)
    - [Chapitre 140 — RDP abuse](07-partie-7-attaques-reseau-et-infrastructure.md#chapitre-140-rdp-abuse)
    - [Chapitre 141 — VPN exploitation](07-partie-7-attaques-reseau-et-infrastructure.md#chapitre-141-vpn-exploitation)
    - [Chapitre 142 — Pivoting](07-partie-7-attaques-reseau-et-infrastructure.md#chapitre-142-pivoting)
    - [Chapitre 143 — Tunneling](07-partie-7-attaques-reseau-et-infrastructure.md#chapitre-143-tunneling)
    - [Chapitre 144 — Lateral movement](07-partie-7-attaques-reseau-et-infrastructure.md#chapitre-144-lateral-movement)
    - [Chapitre 145 — DoS (Denial of Service)](07-partie-7-attaques-reseau-et-infrastructure.md#chapitre-145-dos-denial-of-service)
    - [Chapitre 146 — DDoS (Distributed Denial of Service)](07-partie-7-attaques-reseau-et-infrastructure.md#chapitre-146-ddos-distributed-denial-of-service)
    - [Chapitre 147 — Reflection attack](07-partie-7-attaques-reseau-et-infrastructure.md#chapitre-147-reflection-attack)
    - [Chapitre 148 — Amplification attack](07-partie-7-attaques-reseau-et-infrastructure.md#chapitre-148-amplification-attack)
    - [Chapitre 149 — Botnet](07-partie-7-attaques-reseau-et-infrastructure.md#chapitre-149-botnet)
    - [Chapitre 150 — VLAN hopping](07-partie-7-attaques-reseau-et-infrastructure.md#chapitre-150-vlan-hopping)
    - [Chapitre 151 — Wi-Fi Evil Twin](07-partie-7-attaques-reseau-et-infrastructure.md#chapitre-151-wi-fi-evil-twin)
    - [Chapitre 152 — Rogue access point](07-partie-7-attaques-reseau-et-infrastructure.md#chapitre-152-rogue-access-point)
    - [Chapitre 153 — Deauthentication](07-partie-7-attaques-reseau-et-infrastructure.md#chapitre-153-deauthentication)
    - [Chapitre 154 — BGP hijacking et route leak](07-partie-7-attaques-reseau-et-infrastructure.md#chapitre-154-bgp-hijacking-et-route-leak)
- [Partie 8 — Identité, Active Directory et privilèges](08-partie-8-identite-active-directory-et-privileges.md)
    - [Chapitre 155 — L'identité comme nouveau périmètre](08-partie-8-identite-active-directory-et-privileges.md#chapitre-155-lidentite-comme-nouveau-perimetre)
    - [Chapitre 156 — Annuaire, domaine, forêt, OU, GPO](08-partie-8-identite-active-directory-et-privileges.md#chapitre-156-annuaire-domaine-foret-ou-gpo)
    - [Chapitre 157 — Kerberos](08-partie-8-identite-active-directory-et-privileges.md#chapitre-157-kerberos)
    - [Chapitre 158 — NTLM](08-partie-8-identite-active-directory-et-privileges.md#chapitre-158-ntlm)
    - [Chapitre 159 — LDAP](08-partie-8-identite-active-directory-et-privileges.md#chapitre-159-ldap)
    - [Chapitre 160 — Comptes utilisateurs, machines et services](08-partie-8-identite-active-directory-et-privileges.md#chapitre-160-comptes-utilisateurs-machines-et-services)
    - [Chapitre 161 — Groupes privilégiés](08-partie-8-identite-active-directory-et-privileges.md#chapitre-161-groupes-privilegies)
    - [Chapitre 162 — Tier 0, Tier 1, Tier 2](08-partie-8-identite-active-directory-et-privileges.md#chapitre-162-tier-0-tier-1-tier-2)
    - [Chapitre 163 — Kerberoasting](08-partie-8-identite-active-directory-et-privileges.md#chapitre-163-kerberoasting)
    - [Chapitre 164 — AS-REP roasting](08-partie-8-identite-active-directory-et-privileges.md#chapitre-164-as-rep-roasting)
    - [Chapitre 165 — Password spraying](08-partie-8-identite-active-directory-et-privileges.md#chapitre-165-password-spraying)
    - [Chapitre 166 — Brute force](08-partie-8-identite-active-directory-et-privileges.md#chapitre-166-brute-force)
    - [Chapitre 167 — Credential stuffing](08-partie-8-identite-active-directory-et-privileges.md#chapitre-167-credential-stuffing)
    - [Chapitre 168 — Pass-the-hash](08-partie-8-identite-active-directory-et-privileges.md#chapitre-168-pass-the-hash)
    - [Chapitre 169 — Pass-the-ticket](08-partie-8-identite-active-directory-et-privileges.md#chapitre-169-pass-the-ticket)
    - [Chapitre 170 — Overpass-the-hash](08-partie-8-identite-active-directory-et-privileges.md#chapitre-170-overpass-the-hash)
    - [Chapitre 171 — Golden ticket](08-partie-8-identite-active-directory-et-privileges.md#chapitre-171-golden-ticket)
    - [Chapitre 172 — Silver ticket](08-partie-8-identite-active-directory-et-privileges.md#chapitre-172-silver-ticket)
    - [Chapitre 173 — DCSync](08-partie-8-identite-active-directory-et-privileges.md#chapitre-173-dcsync)
    - [Chapitre 174 — DCShadow](08-partie-8-identite-active-directory-et-privileges.md#chapitre-174-dcshadow)
    - [Chapitre 175 — Delegation abuse (délégation Kerberos)](08-partie-8-identite-active-directory-et-privileges.md#chapitre-175-delegation-abuse-delegation-kerberos)
    - [Chapitre 176 — RBCD (Resource-Based Constrained Delegation abuse)](08-partie-8-identite-active-directory-et-privileges.md#chapitre-176-rbcd-resource-based-constrained-delegation-abuse)
    - [Chapitre 177 — GPO abuse](08-partie-8-identite-active-directory-et-privileges.md#chapitre-177-gpo-abuse)
    - [Chapitre 178 — ACL abuse](08-partie-8-identite-active-directory-et-privileges.md#chapitre-178-acl-abuse)
    - [Chapitre 179 — Shadow credentials](08-partie-8-identite-active-directory-et-privileges.md#chapitre-179-shadow-credentials)
    - [Chapitre 180 — AD CS abuse](08-partie-8-identite-active-directory-et-privileges.md#chapitre-180-ad-cs-abuse)
    - [Chapitre 181 — Credential dumping](08-partie-8-identite-active-directory-et-privileges.md#chapitre-181-credential-dumping)
    - [Chapitre 182 — Lateral movement en environnement Windows](08-partie-8-identite-active-directory-et-privileges.md#chapitre-182-lateral-movement-en-environnement-windows)
    - [Chapitre 183 — PAM, bastion et modèle tiering (synthèse défensive AD)](08-partie-8-identite-active-directory-et-privileges.md#chapitre-183-pam-bastion-et-modele-tiering-synthese-defensive-ad)
- [Partie 9 — Malware, phishing et attaques client-side](09-partie-9-malware-phishing-et-attaques-client-side.md)
    - [Chapitre 184 — Malware : classification générale](09-partie-9-malware-phishing-et-attaques-client-side.md#chapitre-184-malware-classification-generale)
    - [Chapitre 185 — Virus](09-partie-9-malware-phishing-et-attaques-client-side.md#chapitre-185-virus)
    - [Chapitre 186 — Ver (worm)](09-partie-9-malware-phishing-et-attaques-client-side.md#chapitre-186-ver-worm)
    - [Chapitre 187 — Trojan (cheval de Troie)](09-partie-9-malware-phishing-et-attaques-client-side.md#chapitre-187-trojan-cheval-de-troie)
    - [Chapitre 188 — Ransomware](09-partie-9-malware-phishing-et-attaques-client-side.md#chapitre-188-ransomware)
    - [Chapitre 189 — Wiper](09-partie-9-malware-phishing-et-attaques-client-side.md#chapitre-189-wiper)
    - [Chapitre 190 — Spyware](09-partie-9-malware-phishing-et-attaques-client-side.md#chapitre-190-spyware)
    - [Chapitre 191 — Infostealer](09-partie-9-malware-phishing-et-attaques-client-side.md#chapitre-191-infostealer)
    - [Chapitre 192 — RAT (Remote Access Trojan)](09-partie-9-malware-phishing-et-attaques-client-side.md#chapitre-192-rat-remote-access-trojan)
    - [Chapitre 193 — Backdoor](09-partie-9-malware-phishing-et-attaques-client-side.md#chapitre-193-backdoor)
    - [Chapitre 194 — Loader](09-partie-9-malware-phishing-et-attaques-client-side.md#chapitre-194-loader)
    - [Chapitre 195 — Dropper](09-partie-9-malware-phishing-et-attaques-client-side.md#chapitre-195-dropper)
    - [Chapitre 196 — Downloader](09-partie-9-malware-phishing-et-attaques-client-side.md#chapitre-196-downloader)
    - [Chapitre 197 — Rootkit](09-partie-9-malware-phishing-et-attaques-client-side.md#chapitre-197-rootkit)
    - [Chapitre 198 — Bootkit](09-partie-9-malware-phishing-et-attaques-client-side.md#chapitre-198-bootkit)
    - [Chapitre 199 — Fileless malware](09-partie-9-malware-phishing-et-attaques-client-side.md#chapitre-199-fileless-malware)
    - [Chapitre 200 — Macro malware](09-partie-9-malware-phishing-et-attaques-client-side.md#chapitre-200-macro-malware)
    - [Chapitre 201 — Living-off-the-land (LotL)](09-partie-9-malware-phishing-et-attaques-client-side.md#chapitre-201-living-off-the-land-lotl)
    - [Chapitre 202 — LOLBins](09-partie-9-malware-phishing-et-attaques-client-side.md#chapitre-202-lolbins)
    - [Chapitre 203 — Phishing](09-partie-9-malware-phishing-et-attaques-client-side.md#chapitre-203-phishing)
    - [Chapitre 204 — Spear phishing](09-partie-9-malware-phishing-et-attaques-client-side.md#chapitre-204-spear-phishing)
    - [Chapitre 205 — Whaling](09-partie-9-malware-phishing-et-attaques-client-side.md#chapitre-205-whaling)
    - [Chapitre 206 — Smishing](09-partie-9-malware-phishing-et-attaques-client-side.md#chapitre-206-smishing)
    - [Chapitre 207 — Vishing](09-partie-9-malware-phishing-et-attaques-client-side.md#chapitre-207-vishing)
    - [Chapitre 208 — Quishing](09-partie-9-malware-phishing-et-attaques-client-side.md#chapitre-208-quishing)
    - [Chapitre 209 — BEC (Business Email Compromise)](09-partie-9-malware-phishing-et-attaques-client-side.md#chapitre-209-bec-business-email-compromise)
    - [Chapitre 210 — Malspam](09-partie-9-malware-phishing-et-attaques-client-side.md#chapitre-210-malspam)
    - [Chapitre 211 — Drive-by download](09-partie-9-malware-phishing-et-attaques-client-side.md#chapitre-211-drive-by-download)
    - [Chapitre 212 — Malvertising](09-partie-9-malware-phishing-et-attaques-client-side.md#chapitre-212-malvertising)
    - [Chapitre 213 — SEO poisoning](09-partie-9-malware-phishing-et-attaques-client-side.md#chapitre-213-seo-poisoning)
    - [Chapitre 214 — Watering hole](09-partie-9-malware-phishing-et-attaques-client-side.md#chapitre-214-watering-hole)
    - [Chapitre 215 — Social engineering (synthèse)](09-partie-9-malware-phishing-et-attaques-client-side.md#chapitre-215-social-engineering-synthese)
    - [Chapitre 216 — MFA fatigue](09-partie-9-malware-phishing-et-attaques-client-side.md#chapitre-216-mfa-fatigue)
    - [Chapitre 217 — Consent phishing](09-partie-9-malware-phishing-et-attaques-client-side.md#chapitre-217-consent-phishing)
- [Partie 10 — Cloud, API, conteneurs et supply chain](10-partie-10-cloud-api-conteneurs-et-supply-chain.md)
    - [Chapitre 218 — Cloud security : principes](10-partie-10-cloud-api-conteneurs-et-supply-chain.md#chapitre-218-cloud-security-principes)
    - [Chapitre 219 — IAM cloud](10-partie-10-cloud-api-conteneurs-et-supply-chain.md#chapitre-219-iam-cloud)
    - [Chapitre 220 — Bucket public](10-partie-10-cloud-api-conteneurs-et-supply-chain.md#chapitre-220-bucket-public)
    - [Chapitre 221 — Secret exposé](10-partie-10-cloud-api-conteneurs-et-supply-chain.md#chapitre-221-secret-expose)
    - [Chapitre 222 — Clé API exposée](10-partie-10-cloud-api-conteneurs-et-supply-chain.md#chapitre-222-cle-api-exposee)
    - [Chapitre 223 — Metadata service abuse](10-partie-10-cloud-api-conteneurs-et-supply-chain.md#chapitre-223-metadata-service-abuse)
    - [Chapitre 224 — Privilege escalation cloud](10-partie-10-cloud-api-conteneurs-et-supply-chain.md#chapitre-224-privilege-escalation-cloud)
    - [Chapitre 225 — Lateral movement cloud](10-partie-10-cloud-api-conteneurs-et-supply-chain.md#chapitre-225-lateral-movement-cloud)
    - [Chapitre 226 — API security : principes](10-partie-10-cloud-api-conteneurs-et-supply-chain.md#chapitre-226-api-security-principes)
    - [Chapitre 227 — BOLA (Broken Object Level Authorization)](10-partie-10-cloud-api-conteneurs-et-supply-chain.md#chapitre-227-bola-broken-object-level-authorization)
    - [Chapitre 228 — BFLA (Broken Function Level Authorization)](10-partie-10-cloud-api-conteneurs-et-supply-chain.md#chapitre-228-bfla-broken-function-level-authorization)
    - [Chapitre 229 — Excessive data exposure](10-partie-10-cloud-api-conteneurs-et-supply-chain.md#chapitre-229-excessive-data-exposure)
    - [Chapitre 230 — Unrestricted resource consumption](10-partie-10-cloud-api-conteneurs-et-supply-chain.md#chapitre-230-unrestricted-resource-consumption)
    - [Chapitre 231 — Unsafe consumption of APIs](10-partie-10-cloud-api-conteneurs-et-supply-chain.md#chapitre-231-unsafe-consumption-of-apis)
    - [Chapitre 232 — Kubernetes RBAC abuse](10-partie-10-cloud-api-conteneurs-et-supply-chain.md#chapitre-232-kubernetes-rbac-abuse)
    - [Chapitre 233 — Container escape](10-partie-10-cloud-api-conteneurs-et-supply-chain.md#chapitre-233-container-escape)
    - [Chapitre 234 — Image vulnérable](10-partie-10-cloud-api-conteneurs-et-supply-chain.md#chapitre-234-image-vulnerable)
    - [Chapitre 235 — Registre exposé](10-partie-10-cloud-api-conteneurs-et-supply-chain.md#chapitre-235-registre-expose)
    - [Chapitre 236 — CI/CD compromise](10-partie-10-cloud-api-conteneurs-et-supply-chain.md#chapitre-236-cicd-compromise)
    - [Chapitre 237 — Pipeline poisoning](10-partie-10-cloud-api-conteneurs-et-supply-chain.md#chapitre-237-pipeline-poisoning)
    - [Chapitre 238 — Dependency confusion](10-partie-10-cloud-api-conteneurs-et-supply-chain.md#chapitre-238-dependency-confusion)
    - [Chapitre 239 — Typosquatting package](10-partie-10-cloud-api-conteneurs-et-supply-chain.md#chapitre-239-typosquatting-package)
    - [Chapitre 240 — Malicious package](10-partie-10-cloud-api-conteneurs-et-supply-chain.md#chapitre-240-malicious-package)
    - [Chapitre 241 — Build system compromise](10-partie-10-cloud-api-conteneurs-et-supply-chain.md#chapitre-241-build-system-compromise)
    - [Chapitre 242 — Signature et intégrité logicielle](10-partie-10-cloud-api-conteneurs-et-supply-chain.md#chapitre-242-signature-et-integrite-logicielle)
    - [Chapitre 243 — SBOM (Software Bill of Materials)](10-partie-10-cloud-api-conteneurs-et-supply-chain.md#chapitre-243-sbom-software-bill-of-materials)
    - [Chapitre 244 — Secrets management](10-partie-10-cloud-api-conteneurs-et-supply-chain.md#chapitre-244-secrets-management)
- [Partie 11 — Détection, SOC et réponse à incident](11-partie-11-detection-soc-et-reponse-a-incident.md)
    - [Chapitre 245 — Événement, alerte, incident](11-partie-11-detection-soc-et-reponse-a-incident.md#chapitre-245-evenement-alerte-incident)
    - [Chapitre 246 — Faux positif, vrai positif, faux négatif](11-partie-11-detection-soc-et-reponse-a-incident.md#chapitre-246-faux-positif-vrai-positif-faux-negatif)
    - [Chapitre 247 — IOC, IOA, TTP](11-partie-11-detection-soc-et-reponse-a-incident.md#chapitre-247-ioc-ioa-ttp)
    - [Chapitre 248 — Log source](11-partie-11-detection-soc-et-reponse-a-incident.md#chapitre-248-log-source)
    - [Chapitre 249 — SIEM](11-partie-11-detection-soc-et-reponse-a-incident.md#chapitre-249-siem)
    - [Chapitre 250 — EDR](11-partie-11-detection-soc-et-reponse-a-incident.md#chapitre-250-edr)
    - [Chapitre 251 — NDR](11-partie-11-detection-soc-et-reponse-a-incident.md#chapitre-251-ndr)
    - [Chapitre 252 — SOAR](11-partie-11-detection-soc-et-reponse-a-incident.md#chapitre-252-soar)
    - [Chapitre 253 — Cas d'usage SOC](11-partie-11-detection-soc-et-reponse-a-incident.md#chapitre-253-cas-dusage-soc)
    - [Chapitre 254 — Règle de détection](11-partie-11-detection-soc-et-reponse-a-incident.md#chapitre-254-regle-de-detection)
    - [Chapitre 255 — Triage](11-partie-11-detection-soc-et-reponse-a-incident.md#chapitre-255-triage)
    - [Chapitre 256 — Qualification](11-partie-11-detection-soc-et-reponse-a-incident.md#chapitre-256-qualification)
    - [Chapitre 257 — Escalade](11-partie-11-detection-soc-et-reponse-a-incident.md#chapitre-257-escalade)
    - [Chapitre 258 — Investigation](11-partie-11-detection-soc-et-reponse-a-incident.md#chapitre-258-investigation)
    - [Chapitre 259 — Containment (confinement)](11-partie-11-detection-soc-et-reponse-a-incident.md#chapitre-259-containment-confinement)
    - [Chapitre 260 — Eradication](11-partie-11-detection-soc-et-reponse-a-incident.md#chapitre-260-eradication)
    - [Chapitre 261 — Recovery (rétablissement)](11-partie-11-detection-soc-et-reponse-a-incident.md#chapitre-261-recovery-retablissement)
    - [Chapitre 262 — Lessons learned](11-partie-11-detection-soc-et-reponse-a-incident.md#chapitre-262-lessons-learned)
    - [Chapitre 263 — Forensic](11-partie-11-detection-soc-et-reponse-a-incident.md#chapitre-263-forensic)
    - [Chapitre 264 — Timeline](11-partie-11-detection-soc-et-reponse-a-incident.md#chapitre-264-timeline)
    - [Chapitre 265 — Chaîne de conservation (chain of custody)](11-partie-11-detection-soc-et-reponse-a-incident.md#chapitre-265-chaine-de-conservation-chain-of-custody)
    - [Chapitre 266 — Gestion de crise](11-partie-11-detection-soc-et-reponse-a-incident.md#chapitre-266-gestion-de-crise)
    - [Chapitre 267 — PRA / PCA](11-partie-11-detection-soc-et-reponse-a-incident.md#chapitre-267-pra-pca)
    - [Chapitre 268 — Communication de crise](11-partie-11-detection-soc-et-reponse-a-incident.md#chapitre-268-communication-de-crise)
    - [Chapitre 269 — REX et amélioration continue](11-partie-11-detection-soc-et-reponse-a-incident.md#chapitre-269-rex-et-amelioration-continue)
- [Partie 12 — Taxonomie des défenses](12-partie-12-taxonomie-des-defenses.md)
    - [Chapitre 270 — Hardening](12-partie-12-taxonomie-des-defenses.md#chapitre-270-hardening)
    - [Chapitre 271 — Patch management](12-partie-12-taxonomie-des-defenses.md#chapitre-271-patch-management)
    - [Chapitre 272 — Antivirus / EDR](12-partie-12-taxonomie-des-defenses.md#chapitre-272-antivirus-edr)
    - [Chapitre 273 — Firewall](12-partie-12-taxonomie-des-defenses.md#chapitre-273-firewall)
    - [Chapitre 274 — WAF](12-partie-12-taxonomie-des-defenses.md#chapitre-274-waf)
    - [Chapitre 275 — Reverse proxy](12-partie-12-taxonomie-des-defenses.md#chapitre-275-reverse-proxy)
    - [Chapitre 276 — Bastion](12-partie-12-taxonomie-des-defenses.md#chapitre-276-bastion)
    - [Chapitre 277 — Segmentation réseau](12-partie-12-taxonomie-des-defenses.md#chapitre-277-segmentation-reseau)
    - [Chapitre 278 — Microsegmentation](12-partie-12-taxonomie-des-defenses.md#chapitre-278-microsegmentation)
    - [Chapitre 279 — VPN](12-partie-12-taxonomie-des-defenses.md#chapitre-279-vpn)
    - [Chapitre 280 — ZTNA](12-partie-12-taxonomie-des-defenses.md#chapitre-280-ztna)
    - [Chapitre 281 — IAM](12-partie-12-taxonomie-des-defenses.md#chapitre-281-iam)
    - [Chapitre 282 — MFA](12-partie-12-taxonomie-des-defenses.md#chapitre-282-mfa)
    - [Chapitre 283 — PAM](12-partie-12-taxonomie-des-defenses.md#chapitre-283-pam)
    - [Chapitre 284 — Chiffrement](12-partie-12-taxonomie-des-defenses.md#chapitre-284-chiffrement)
    - [Chapitre 285 — DLP](12-partie-12-taxonomie-des-defenses.md#chapitre-285-dlp)
    - [Chapitre 286 — Sauvegardes](12-partie-12-taxonomie-des-defenses.md#chapitre-286-sauvegardes)
    - [Chapitre 287 — Sauvegardes immuables](12-partie-12-taxonomie-des-defenses.md#chapitre-287-sauvegardes-immuables)
    - [Chapitre 288 — Supervision](12-partie-12-taxonomie-des-defenses.md#chapitre-288-supervision)
    - [Chapitre 289 — Threat hunting](12-partie-12-taxonomie-des-defenses.md#chapitre-289-threat-hunting)
    - [Chapitre 290 — Deception et honeypot](12-partie-12-taxonomie-des-defenses.md#chapitre-290-deception-et-honeypot)
    - [Chapitre 291 — Sandbox](12-partie-12-taxonomie-des-defenses.md#chapitre-291-sandbox)
    - [Chapitre 292 — Filtrage DNS](12-partie-12-taxonomie-des-defenses.md#chapitre-292-filtrage-dns)
    - [Chapitre 293 — Sécurité mail](12-partie-12-taxonomie-des-defenses.md#chapitre-293-securite-mail)
    - [Chapitre 294 — SPF, DKIM, DMARC](12-partie-12-taxonomie-des-defenses.md#chapitre-294-spf-dkim-dmarc)
    - [Chapitre 295 — CSP](12-partie-12-taxonomie-des-defenses.md#chapitre-295-csp)
    - [Chapitre 296 — SAST](12-partie-12-taxonomie-des-defenses.md#chapitre-296-sast)
    - [Chapitre 297 — DAST](12-partie-12-taxonomie-des-defenses.md#chapitre-297-dast)
    - [Chapitre 298 — IAST](12-partie-12-taxonomie-des-defenses.md#chapitre-298-iast)
    - [Chapitre 299 — SCA](12-partie-12-taxonomie-des-defenses.md#chapitre-299-sca)
    - [Chapitre 300 — Secrets scanning](12-partie-12-taxonomie-des-defenses.md#chapitre-300-secrets-scanning)
    - [Chapitre 301 — Pentest](12-partie-12-taxonomie-des-defenses.md#chapitre-301-pentest)
    - [Chapitre 302 — Bug bounty](12-partie-12-taxonomie-des-defenses.md#chapitre-302-bug-bounty)
    - [Chapitre 303 — Purple teaming](12-partie-12-taxonomie-des-defenses.md#chapitre-303-purple-teaming)
    - [Chapitre 304 — Tabletop exercise](12-partie-12-taxonomie-des-defenses.md#chapitre-304-tabletop-exercise)
    - [Chapitre 305 — Sensibilisation](12-partie-12-taxonomie-des-defenses.md#chapitre-305-sensibilisation)
- [Partie 13 — Synthèse transversale](13-partie-13-synthese-transversale.md)
    - [Chapitre 306 — Comment classer une attaque inconnue](13-partie-13-synthese-transversale.md#chapitre-306-comment-classer-une-attaque-inconnue)
    - [Chapitre 307 — Comment relier une attaque à une vulnérabilité](13-partie-13-synthese-transversale.md#chapitre-307-comment-relier-une-attaque-a-une-vulnerabilite)
    - [Chapitre 308 — Comment relier une vulnérabilité à un contrôle](13-partie-13-synthese-transversale.md#chapitre-308-comment-relier-une-vulnerabilite-a-un-controle)
    - [Chapitre 309 — Comment relier une attaque à une détection](13-partie-13-synthese-transversale.md#chapitre-309-comment-relier-une-attaque-a-une-detection)
    - [Chapitre 310 — Comment prioriser les risques](13-partie-13-synthese-transversale.md#chapitre-310-comment-prioriser-les-risques)
    - [Chapitre 311 — Carte mentale finale de la cybersécurité](13-partie-13-synthese-transversale.md#chapitre-311-carte-mentale-finale-de-la-cybersecurite)
    - [Chapitre 312 — Les erreurs de raisonnement fréquentes](13-partie-13-synthese-transversale.md#chapitre-312-les-erreurs-de-raisonnement-frequentes)
    - [Chapitre 313 — Glossaire final (voir Annexe A)](13-partie-13-synthese-transversale.md#chapitre-313-glossaire-final-voir-annexe-a)
- [Partie 14 — Cas filés d'investigation SOC/IR (V2)](14-partie-14-cas-files-d-investigation-soc-ir-v2/index.md)
    - [Chapitre 314 — Cas 1 : Phishing avec vol d'identifiants](14-partie-14-cas-files-d-investigation-soc-ir-v2/01-chapitre-314-cas-1-phishing-avec-vol-d-identifiant.md)
    - [Chapitre 315 — Cas 2 : Suspicion de Kerberoasting](14-partie-14-cas-files-d-investigation-soc-ir-v2/02-chapitre-315-cas-2-suspicion-de-kerberoasting.md)
    - [Chapitre 316 — Cas 3 : Malware sur un poste de travail](14-partie-14-cas-files-d-investigation-soc-ir-v2/03-chapitre-316-cas-3-malware-sur-un-poste-de-travail.md)
    - [Chapitre 317 — Cas 4 : Exfiltration depuis le cloud](14-partie-14-cas-files-d-investigation-soc-ir-v2/04-chapitre-317-cas-4-exfiltration-depuis-le-cloud.md)
    - [Chapitre 318 — Cas 5 : Ransomware](14-partie-14-cas-files-d-investigation-soc-ir-v2/05-chapitre-318-cas-5-ransomware.md)
    - [Chapitre 319 — Cas 6 : SSRF vers les métadonnées cloud](14-partie-14-cas-files-d-investigation-soc-ir-v2/06-chapitre-319-cas-6-ssrf-vers-les-metadonnees-cloud.md)
- [Annexes](15-annexes.md)
    - [Annexe A — Glossaire cyber essentiel](15-annexes.md#annexe-a-glossaire-cyber-essentiel)
    - [Annexe B — Tableau de correspondance central (fiche réflexe)](15-annexes.md#annexe-b-tableau-de-correspondance-central-fiche-reflexe)
    - [Annexe C — Tableau surface → attaques typiques → logs utiles](15-annexes.md#annexe-c-tableau-surface-attaques-typiques-logs-utiles)
    - [Annexe D — Tableau de correspondance des cadres](15-annexes.md#annexe-d-tableau-de-correspondance-des-cadres)
    - [Annexe E — Fiches réflexes](15-annexes.md#annexe-e-fiches-reflexes)
    - [Annexe F — Mini-cas d'analyse défensive](15-annexes.md#annexe-f-mini-cas-danalyse-defensive)
    - [Annexe G — Cartographie des métiers cyber](15-annexes.md#annexe-g-cartographie-des-metiers-cyber)
    - [Annexe H — Apprendre les attaques sans apprendre à attaquer illégalement](15-annexes.md#annexe-h-apprendre-les-attaques-sans-apprendre-a-attaquer-illegalement)
    - [Annexe I — Bibliographie indicative et standards à surveiller](15-annexes.md#annexe-i-bibliographie-indicative-et-standards-a-surveiller)
    - [Annexe J — Schémas mentaux (ASCII)](15-annexes.md#annexe-j-schemas-mentaux-ascii)
