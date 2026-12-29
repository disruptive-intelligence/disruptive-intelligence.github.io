---
title: Chapitre 19 — Savoir s'arrêter
source: Cyber/06 Détection & réponse/Détection & SOC/Traiter les alertes de sécurité au quotidien.md
note: Traiter les alertes de sécurité au quotidien
up:
- - Traiter les alertes de sécurité au quotidien
  - ../index.md
- - Partie III — Analyser sans sandbox ni rétro-ingénierie
  - index.md
---

## Ce qu'on peut conclure sans expertise

| Conclusion possible | Conclusion à éviter |
|---|---|
| « Fichier malveillant connu, famille X selon plusieurs éditeurs » | « Ce malware vole les données bancaires », sans preuve |
| « Aucune trace d'exécution dans l'EDR et le Prefetch » | « Il n'a pas été exécuté » |
| « Le script contacte ce domaine » | « Rien n'est sorti » |
| « Origine probable : ce mail » | « Attaque de tel groupe » |

## Les signaux d'arrêt

- Le fichier est **inconnu partout** et a été **exécuté**.
- Le script reste illisible après deux couches de décodage.
- Un serveur, un contrôleur de domaine ou une machine sensible est concerné.
- Une suite judiciaire ou disciplinaire est possible : la preuve doit être collectée selon les règles.

## À qui demander

| Interlocuteur | Pour quoi |
|---|---|
| **Support de l'éditeur** EDR ou antivirus | Analyse d'un échantillon, faux positif, nettoyage |
| **Équipe de réponse interne** ou prestataire sous contrat | Exécution confirmée, plusieurs machines |
| **Prestataire qualifié PRIS** par l'ANSSI | Incident majeur |
| **CERT sectoriel ou CSIRT régional** | Orientation, premiers conseils |
| **CERT-FR**[^c19-certfr] | Organisations suivies par l'ANSSI, incidents notables |
| **17Cyber** et Cybermalveillance.gouv.fr[^c19-cyberm] | Particuliers, petites structures |

Un dossier de demande utile contient : l'échantillon dans une archive chiffrée, son hash, l'arbre de processus, les journaux, l'heure du T0, et **une question précise** (« ce fichier vole-t-il des identifiants ? »).

[^c19-certfr]: CERT-FR, [Contact](https://www.cert.ssi.gouv.fr/contact/)
[^c19-cyberm]: [Cybermalveillance.gouv.fr](https://www.cybermalveillance.gouv.fr/)

---
