---
title: 'Chapitre 315 — Cas 2 : Suspicion de Kerberoasting'
source: Cyber/11 Concepts/Cartes & familles/Taxonomie de la cybersécurité.md
note: Taxonomie de la cybersécurité
up:
- - Taxonomie de la cybersécurité
  - ../index.md
- - Partie 14 — Cas filés d'investigation SOC/IR (V2)
  - index.md
---

*Jeudi, 14 h 05.* Un poste de la comptabilité demande des billets d'accès pour vingt-trois services en quarante secondes. Le contrôleur de domaine les remet tous, puisque la demande est régulière. Aucun mot de passe n'a échoué, aucun programme n'a été bloqué. Une seule règle, écrite six mois plus tôt par un analyste, remarque qu'une comptable n'a pas besoin de vingt-trois services à la fois.

À partir de cet instant, une course invisible commence. L'attaquant essaie de deviner les mots de passe sur son propre ordinateur, où personne ne peut l'observer. L'équipe ignore s'il lui faudra dix minutes ou dix ans. Elle ne peut agir que sur une chose : rendre ces mots de passe inutiles avant qu'il ne les découvre. C'est pourquoi la liste des comptes concernés, avec leurs droits et l'âge de leur mot de passe, est le premier document à réunir.

Une précision s'impose sur le signal. Pendant des années, la demande d'un chiffrement ancien, le RC4, a trahi cette attaque. Microsoft le retire progressivement des réglages par défaut depuis 2026.[^rc4-2] Une détection fondée uniquement sur ce critère perdra donc de sa valeur. Le nombre de services demandés par une même personne et l'emploi d'un compte leurre restent de meilleurs indices.

**Contexte.** Domaine Active Directory on-premise. Un poste utilisateur a déjà été compromis (accès initial obtenu).

**Signal initial.** Le SIEM remonte un **volume anormal de demandes de tickets de service** (TGS-REQ) émanant d'un seul poste, ciblant plusieurs comptes de service dotés d'un SPN, avec demande d'un chiffrement faible.

**Classement taxonomique.** Surface : Active Directory / identité (ch. 43). Vulnérabilité-racine : comptes de service à mot de passe faible + SPN exposés (ch. 160). Attaque : Kerberoasting (ch. 163). Tactique ATT&CK : *Credential Access (T1558.003)*.

**Hypothèse.** « Un attaquant déjà présent récolte des tickets de comptes de service pour casser leurs mots de passe hors ligne et élever ses privilèges. »

**Sources de logs utiles.**

- Journaux Kerberos des contrôleurs de domaine : **demandes de tickets de service** (Event ID 4769), en filtrant sur les chiffrements faibles et le volume par compte source.
- EDR du poste source : processus à l'origine des demandes, comportement de collecte.
- Inventaire AD : comptes de service avec SPN, leurs privilèges et l'ancienneté de leurs mots de passe.

**Investigation / pivots.**

1. Identifier le poste/compte à l'origine des demandes (le « qui »).
2. Lister les comptes de service ciblés et **évaluer leur danger** : sont-ils privilégiés ? mots de passe faibles/anciens ?
3. Vérifier si un cassage a déjà abouti : connexions réussies récentes de ces comptes de service depuis des emplacements anormaux (signal d'élévation réussie).
4. Rechercher la suite logique : mouvement latéral (ch. 182), tentative vers le Tier 0 (ch. 162).

**Confinement.** Isoler le poste source (EDR), désactiver/forcer le changement des comptes de service à risque, surveiller le Tier 0.

**Éradication.** Réinitialiser les mots de passe des comptes de service compromis (idéalement migrer vers **gMSA** à rotation automatique — ch. 163), retirer les SPN inutiles, vérifier l'absence de persistance (tickets forgés — ch. 171/172, shadow credentials — ch. 179).

**Rétablissement.** Remettre le poste en service après reconstruction, durcir les comptes de service, renforcer la surveillance Kerberos.

**REX.** Imposer gMSA / mots de passe longs aléatoires aux comptes de service, appliquer le tiering (ch. 162), créer/affiner la détection « TGS-REQ en volume + chiffrement faible », auditer régulièrement les SPN et privilèges.

⚠️ **Erreurs à éviter.** Traiter l'alerte comme un simple « bruit Kerberos » sans vérifier le cassage réussi ; réinitialiser les comptes de service sans corriger leur faiblesse de fond (gMSA) ; ignorer la progression possible vers le Tier 0.

🎯 **À retenir.** Le Kerberoasting est silencieux et hors-ligne : la détection se fait sur le *comportement de demande* (volume TGS-REQ, chiffrement faible), et la correction de fond est gMSA + tiering.

[^rc4-2]: Microsoft, [gestion de l'usage de RC4 par le KDC](https://support.microsoft.com/kb/5073381), KB5073381.

---
