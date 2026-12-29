---
title: Chapitre 13 — Les règles avant de toucher à un objet suspect
source: Cyber/06 Détection & réponse/Détection & SOC/Traiter les alertes de sécurité au quotidien.md
note: Traiter les alertes de sécurité au quotidien
up:
- - Traiter les alertes de sécurité au quotidien
  - ../index.md
- - Partie III — Analyser sans sandbox ni rétro-ingénierie
  - index.md
---

## Règles de sécurité

1. **Ne jamais ouvrir l'objet sur son poste de travail**, ni sur celui de la victime.
2. **Observer avant d'ouvrir** : nom, taille, hash, type réel, origine.
3. **Transporter dans une archive chiffrée** : le mot de passe d'usage est `infected`. Il évite un double-clic et un nettoyage par l'antivirus, il ne protège pas un secret.
4. **Renommer** l'extension : `facture.exe` devient `facture.exe.suspect`.
5. **Désamorcer les liens** écrits dans un ticket ou un mail : `hxxps://site[.]example`.
6. **Ne pas visiter l'URL** depuis le réseau de l'entreprise : l'attaquant voit l'adresse, et parfois l'identité de la victime dans le lien.

## Règles de confidentialité

Les services en ligne sont utiles, mais **ce qu'on y dépose n'est plus à nous**.

| Service | Ce qui se passe | Réflexe |
|---|---|---|
| **VirusTotal**, dépôt d'un fichier | Le contenu peut être partagé avec les clients premium[^c13-vt] | Chercher le **hash** ; ne jamais déposer un document interne |
| **urlscan.io** | Analyse **publique par défaut** ; « Unlisted » reste visible par des chercheurs et abonnés ; seul « Private » est limité[^c13-urlscan] | Choisir Private, retirer les identifiants du lien |
| **Sandbox en ligne gratuite** | Rapports et fichiers souvent publics | Même règle que VirusTotal |
| **Outil de décodage en ligne** | Le texte peut partir vers le serveur | CyberChef s'exécute dans le navigateur et se télécharge[^c13-cyberchef] |

!!! warning "Un lien de phishing contient souvent la victime"
    `hxxps://site[.]example/login?u=amVhbkBlbnRyZXByaXNlLmV4YW1wbGU=` : la fin est l'adresse mail de la cible, encodée en Base64. La retirer avant toute recherche en ligne.

## L'atelier minimal

| Besoin | Outil | Remarque |
|---|---|---|
| Hash, signature, origine | PowerShell | Déjà là |
| Signature de nombreux fichiers | **Sigcheck** (Sysinternals)[^c13-sigcheck] | Sans `-v`, rien n'est envoyé à VirusTotal |
| Persistance | **Autoruns** | Masque les entrées Microsoft |
| Décodage | **CyberChef** | Version hors ligne |
| Macros Office | **oletools** (`olevba`, `oleid`)[^c13-oletools] | Dans une machine d'analyse |
| PDF | **pdfid**, **pdf-parser**[^c13-didier] | Dans une machine d'analyse |
| Machine d'analyse jetable | **Bac à sable Windows** ou machine virtuelle isolée | Voir ci-dessous |

## Le bac à sable Windows : gratuit, mais limité

Windows Pro, Entreprise et Éducation incluent *Windows Sandbox* : un Windows neuf qui disparaît à la fermeture. L'édition Famille ne l'a pas. Microsoft le propose pour ouvrir une pièce jointe douteuse, **réseau désactivé** et dossier monté en **lecture seule**.[^c13-wsb]

Le réseau est **activé par défaut**. Il faut donc le lancer avec un fichier `analyse.wsb` :

```xml
<Configuration>
  <Networking>Disable</Networking>
  <vGPU>Disable</vGPU>
  <ClipboardRedirection>Disable</ClipboardRedirection>
  <MappedFolders>
    <MappedFolder>
      <HostFolder>C:\Analyse\entree</HostFolder>
      <ReadOnly>true</ReadOnly>
    </MappedFolder>
  </MappedFolders>
</Configuration>
```


- **Bon usage** : lire un document, lister une archive, faire tourner un petit outil d'analyse.
- **Mauvais usage** : lancer un malware pour « voir ce qu'il fait ». Sans réseau, il ne montre presque rien. Beaucoup détectent la virtualisation et restent muets.
- **Conclusion interdite** : « il ne s'est rien passé, donc c'est sain ».
- **Accord préalable** : l'activation et l'usage doivent être validés par l'organisation.

[^c13-vt]: VirusTotal, [How it works](https://docs.virustotal.com/docs/how-it-works)
[^c13-urlscan]: urlscan.io, [FAQ](https://urlscan.io/docs/faq/)
[^c13-cyberchef]: GCHQ, [CyberChef](https://gchq.github.io/CyberChef/)
[^c13-sigcheck]: Microsoft Sysinternals, [Sigcheck](https://learn.microsoft.com/en-us/sysinternals/downloads/sigcheck)
[^c13-oletools]: Philippe Lagadec, [oletools](https://github.com/decalage2/oletools)
[^c13-didier]: Didier Stevens, [PDF Tools](https://blog.didierstevens.com/programs/pdf-tools/)
[^c13-wsb]: Microsoft, [Windows Sandbox](https://learn.microsoft.com/en-us/windows/security/application-security/application-isolation/windows-sandbox/)
