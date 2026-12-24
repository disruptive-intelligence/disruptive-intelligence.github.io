---
title: Annexe B — Cheat sheets
source: Cyber/02 OSINT/Facteur humain/HUMINT & social engineering.md
note: HUMINT & social engineering
up:
- - HUMINT & social engineering
  - ../index.md
- - Annexes
  - index.md
---

## B.1 Prétextes classiques par vecteur

| Vecteur | Prétexte | Levier psychologique | Cible type |
|---|---|---|---|
| **Phishing** | Mise à jour portail RH | Obligation, urgence | Tous employés |
| **Phishing** | Invitation conférence | Curiosité, ego | Cadres, ingénieurs |
| **Phishing** | Facture / bon de commande | Routine, urgence | Comptabilité, achats |
| **Phishing** | Partage de document OneD/SharePoint | Normalité, confiance | Utilisateurs M365 |
| **Vishing** | Support IT — incident de sécurité | Autorité, peur, urgence | Tous employés |
| **Vishing** | Faux support — mise à jour du MFA ou passkey | Autorité, obligation | Tous employés, sur téléphone personnel |
| **Web** | Fausse vérification « Je ne suis pas un robot » (ClickFix) | Routine, envie d'avancer | Tous |
| **Teams** | Faux help desk après inondation d'emails | Soulagement, réciprocité | Tous |
| **Vishing** | Prestataire — intervention planifiée | Autorité, normalité | Helpdesk, réception |
| **Vishing** | Direction — demande urgente | Autorité, urgence, pression | DAF, assistants |
| **Vishing** | Recruteur — opportunité de carrière | Ego, cupidité | Ingénieurs, cadres |
| **Physique** | Technicien prestataire IT | Autorité, normalité | Gardien, réception |
| **Physique** | Auditeur privé (jamais un agent public en test) | Autorité | Gardien, employés |
| **Physique** | Employé autre site | Normalité, sympathie | Employés, réception |
| **Élicitation** | Chercheur universitaire intéressé | Flatterie, réciprocité | Ingénieurs R&D |
| **Élicitation** | Consultant secteur / networking | Réciprocité, normalité | Cadres en salon |
| **Smishing** | Notification livraison | Curiosité, urgence | Tous |

## B.2 Signaux d'alerte par technique

| Technique | Signaux d'alerte |
|---|---|
| **Phishing** | Expéditeur externe avec display name interne, urgence excessive, URL raccourcie ou lookalike, demande de credentials, pièce jointe inattendue |
| **Vishing** | Appel non sollicité demandant des informations sensibles, urgence, impossibilité de rappeler sur un numéro vérifié, name-dropping non vérifiable, demande de saisir un code ou d'enregistrer une clé |
| **ClickFix** | Page qui demande de coller une commande, d'ouvrir Exécuter ou un terminal |
| **Code d'appareil** | Code reçu par message à saisir sur une page Microsoft ou Google |
| **BEC** | Demande de virement urgente par email, confidentialité exigée, changement d'IBAN, pression hiérarchique anormale |
| **Intrusion physique** | Personne inconnue sans badge visible, prétexte de prestataire non vérifié, tentative de tailgating, refus ou contournement d'une vérification |
| **Élicitation** | Questions inhabituellement spécifiques, flatterie excessive, réciprocité forcée, transition vers canal privé, affirmations fausses qui appellent une correction, profil difficile à vérifier |

## B.3 Checklist red team SE

- [ ] Lettre de mission signée par représentant habilité
- [ ] Accords écrits des tiers (bailleur, hébergeur, prestataire dont le nom est utilisé)
- [ ] CSE consulté, salariés informés du principe des tests
- [ ] Attestation d'assurance professionnelle en cours
- [ ] Rules of engagement documentées
- [ ] Scope (sites, employés, vecteurs, limites) défini
- [ ] Protocole d'urgence (safe word, contact de référence)
- [ ] Reconnaissance OSINT complétée
- [ ] Reconnaissance physique complétée
- [ ] Prétextes construits (principal + secours)
- [ ] Infrastructure technique déployée
- [ ] OPSEC praticien validé (légendes, compartimentation)
- [ ] Matériel préparé
- [ ] Documentation en temps réel planifiée
- [ ] Rapport final livré avec recommandations P0/P1/P2
- [ ] Debriefing commanditaire réalisé
- [ ] Implants physiques retirés
- [ ] Données de test détruites après livraison

## B.4 Réflexes à afficher

- **Au téléphone** : « Je raccroche et je vous rappelle par le standard. »
- **Sur une page web** : je ne colle jamais une commande.
- **Pour un code** : je ne saisis que celui que j'ai moi-même demandé.
- **Pour un IBAN** : nouveau ou modifié, je rappelle le fournisseur au numéro que je connais.
- **À la porte** : « Je vous accompagne à l'accueil. »
- **En cas de doute ou d'erreur** : je signale tout de suite, même si j'ai cliqué.

---
