---
title: 'Chapitre 47 — Procédure : rançongiciel'
source: Cyber/06 Détection & réponse/Réponse à incident/Réponse à incident.md
note: Réponse à incident
up:
- - Réponse à incident
  - ../index.md
- - 'Partie IX — Passer à l''action : procédures et manipulations'
  - index.md
---

*L'ordre suit les priorités de la fiche réflexe du CERT-FR, complétées par la suite de l'incident.*[^c47-rfx]

## 47.1 Reconnaître

- fichiers renommés avec une même extension, illisibles ;
- note de rançon dans chaque dossier ou en fond d'écran ;
- alertes en rafale, serveurs lents, partages inaccessibles ;
- commandes qui suppriment les copies de volume (`vssadmin`, `wmic shadowcopy`) ;
- machines virtuelles arrêtées et fichiers `.vmdk` renommés sur l'hyperviseur.

## 47.2 Priorité absolue : dans l'heure

1. **Couper Internet**, entrant et sortant, VPN compris. Décider pour les liens entre sites.
2. **Mettre les sauvegardes hors d'atteinte** : débrancher le serveur ou le stockage, retirer les supports, suspendre les tâches de sauvegarde (elles écraseraient les bonnes copies avec des fichiers chiffrés).
3. **Protéger les serveurs de fichiers non sauvegardés** : les débrancher, même s'ils semblent intacts.
4. **Isoler les machines qui chiffrent** : pause pour une machine virtuelle, veille prolongée pour un Windows physique, sinon débrancher.
5. **Éteindre en dernier recours** une machine en cours de chiffrement que rien d'autre n'arrête.

## 47.3 Ensuite : préserver un contrôleur de domaine

- Choisir un contrôleur sain en apparence. Un **seul** suffit.
- Physique : l'éteindre et le mettre de côté. Virtuel : exporter la machine.
- Sans lui, il faut recréer l'annuaire entier : comptes, droits, postes.

## 47.4 Arrêter la propagation

Si le chiffrement continue après l'isolation, un outil central travaille pour l'attaquant :

| Où chercher | Quoi |
|---|---|
| **Stratégies de groupe** | Créées ou modifiées ces derniers jours |
| **SYSVOL** | Scripts et exécutables récents |
| **Télédéploiement** | Paquet inconnu, tâche lancée la nuit |
| **Tâches planifiées, services** | Même nom sur de nombreuses machines |
| **Console EDR ou antivirus** | Exclusion ajoutée, politique modifiée |
| **Hyperviseur** | Connexions d'administration, SSH activé, groupe Active Directory « ESX Admins » créé |

```powershell
# Stratégies modifiées dans les 15 derniers jours
Get-GPO -All | Where-Object ModificationTime -gt (Get-Date).AddDays(-15) |
  Sort-Object ModificationTime -Descending |
  Select-Object DisplayName, Id, CreationTime, ModificationTime, Owner

# Fichiers récents dans SYSVOL
Get-ChildItem "\\$env:USERDNSDOMAIN\SYSVOL" -Recurse -File -ErrorAction SilentlyContinue |
  Where-Object LastWriteTime -gt (Get-Date).AddDays(-15) |
  Sort-Object LastWriteTime -Descending |
  Select-Object LastWriteTime, Length, FullName
```


Si aucun compte précis n'est identifié : créer un compte d'administration **neuf**, réservé à l'urgence, puis changer les mots de passe des comptes à privilèges.

## 47.5 Garder ce qui servira

- [ ] la note de rançon ;
- [ ] un petit et un gros fichier chiffrés, avec leur version d'origine si elle existe ;
- [ ] le programme de chiffrement, dans une archive avec mot de passe ;
- [ ] la mémoire d'une machine en cours de chiffrement ;
- [ ] les journaux du pare-feu, du VPN, de l'EDR, des contrôleurs ;
- [ ] les fichiers chiffrés eux-mêmes : un outil gratuit peut sortir plus tard.

Chercher la famille sur [No More Ransom](https://www.nomoreransom.org/fr/index.html), qui propose des outils de déchiffrement gratuits. Un outil inadapté abîme les fichiers : essayer sur des **copies**.

## 47.6 Répondre aux quatre questions de la direction

| Question | Comment y répondre |
|---|---|
| **Peut-on restaurer ?** | Tester une sauvegarde hors réseau, mesurer la durée |
| **Des données sont-elles sorties ?** | Volumes sortants, `rclone`, archives récentes (chapitre 51) |
| **L'annuaire est-il pris ?** | Vérifications du chapitre 49 |
| **Par où sont-ils entrés ?** | VPN, équipement de bordure, compte volé, prestataire |

## 47.7 Rouvrir

- Rien ne redémarre tant que la porte d'entrée n'est pas connue et fermée.
- Vérifier d'abord la passerelle Internet : version, comptes d'administration, configuration.
- Rouvrir en **liste blanche**. Un flux entrant demande un second facteur.
- Restaurer sur des systèmes réinstallés (chapitre 28).

[^c47-rfx]: CERT-FR, [Chiffrement ou effacement en cours — Endiguement](https://cert.cyber.gouv.fr/fiche/CERTFR-2024-RFX-002/), version 2, août 2025.

---
