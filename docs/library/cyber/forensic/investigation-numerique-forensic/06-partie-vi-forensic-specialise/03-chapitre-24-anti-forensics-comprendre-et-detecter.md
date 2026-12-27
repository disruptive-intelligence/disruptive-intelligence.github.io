---
title: 'Chapitre 24 — Anti-forensics : comprendre et détecter'
source: Cyber/04 Forensic/Investigation numérique (forensic).md
note: Investigation numérique (forensic)
up:
- - Investigation numérique (forensic)
  - ../index.md
- - Partie VI — Forensic spécialisé
  - index.md
---

L'anti-forensics regroupe les techniques de l'attaquant pour empêcher, ralentir ou tromper l'investigation. C'est un jeu du chat et de la souris : chaque technique anti-forensic a des contremesures, et les traces de l'anti-forensics elle-même sont souvent révélatrices.

**Destruction de données :** wiping sécurisé (SDelete, shred, DBAN), TRIM automatique sur SSD, destruction physique. Contremesure : le $UsnJrnl conserve la trace des fichiers supprimés, les traces de SDelete sont visibles dans la MFT et le $UsnJrnl (série de renommages caractéristique : `AAAA`, `BBBB`… jusqu'à `ZZZZ`).

**Dissimulation :** chiffrement (volumes VeraCrypt), stéganographie, ADS NTFS, rootkits. Contremesure : les ADS sont détectables avec `dir /r` ou les outils forensic, les rootkits sont détectables par l'analyse mémoire (Volatility malfind, modscan).

**Falsification :** timestomping (modification des timestamps $SI — souvent détectable par comparaison avec $FN, voir les limites en 9.5)[^timestomp-2], falsification de logs (modification ou suppression sélective — détectable par les lacunes dans la suite des numéros d'enregistrement et par les logs centralisés dans le SIEM), planted evidence (fausses preuves — détectable par les incohérences dans la timeline).

**Évasion :** fileless malware (invisible au disk forensics — détectable uniquement par memory forensics), LOLBins (utilisation de binaires légitimes — certutil, PowerShell, bitsadmin — détectable par les Event Logs PowerShell et Sysmon), script-based attacks (détectables uniquement si le script block logging est activé).

**Détection de l'anti-forensics :** l'anti-forensics parfait est rare. L'Event ID 1102 (Security Log cleared) et l'événement 104 (autres journaux) trahissent le nettoyage de logs. Les incohérences de timestamps ($SI vs $FN) trahissent le timestomping. Le pagefile.sys et le hiberfil.sys conservent des fragments de mémoire anciens. Et les logs centralisés dans un SIEM préservent les événements même quand l'attaquant efface les logs locaux.

**De la trace effacée à la trace laissée :**

| Geste de l'attaquant | Ce qui le trahit |
|---|---|
| Efface le journal Security | Événement 1102, trou dans le SIEM à partir de cette heure |
| Supprime le journal USN (`fsutil usn deletejournal`) | Journal recréé récemment, 4688 ou EDR |
| Vide le Prefetch | Dossier presque vide sur un poste ancien ; le SRUM et le BAM restent |
| Supprime les copies de volume (VSS) | `vssadmin` ou `wmic` dans les lignes de commande |
| Coupe l'EDR ou change ses règles | Silence de l'agent, événements 5001 et 5007 de Defender |
| Arrête CloudTrail (`StopLogging`) | L'appel lui-même est journalisé |
| Efface l'historique bash | Fichier vide ou lié à `/dev/null`, auditd, mémoire |

> **Le silence est une donnée.** Un poste qui parle toute la journée puis se tait 40 minutes mérite une question. Une alerte « cette machine n'envoie plus rien » coûte peu et détecte ce que les règles classiques manquent.

Dans ATT&CK, cette famille a été réorganisée en 2026 : couper les défenses et effacer les journaux Windows relèvent de `T1685` (dont `T1685.005`), et non plus de `T1562` et `T1070.001`. Le timestomping garde `T1070.006`.

## 24.1 Fil rouge — MUSIC BOX : l'anti-forensics détecté

> **🔬 MUSIC BOX — Épisode 20**
>
> L'attaquant a tenté de couvrir ses traces. **Timestomping détecté :** sur WKS-RD-047 (volume NTFS), 47 fichiers de recherche copiés localement affichent des dates de création $SI en 2022, mais les timestamps $FN correspondent à la période de l'intrusion en 2026 (détecté via MFTECmd). Une simple copie conservant les dates aurait donné le même écart ; c'est la **répétition** d'une date identique à la seconde, et l'événement 2 de Sysmon, qui prouvent la modification. **Log clearing :** Event ID 1102 détecté sur DC01 à J-1, 03h42 — le Security Log a été effacé. Mais les événements antérieurs étaient centralisés dans le SIEM Splunk — l'anti-forensics a échoué. **Suppression de fichiers :** ces 47 copies ont ensuite été supprimées de WKS-RD-047 — mais le $UsnJrnl conserve les noms et les dates des suppressions.

[^timestomp-2]: MITRE ATT&CK, [T1070.006 *Timestomp*](https://attack.mitre.org/techniques/T1070/006/).

---
