---
title: Chapitre 15 — Une architecture qui tient
source: Cyber/08 Gouvernance & résilience/Résilience/Résilience au rançongiciel.md
note: Résilience au rançongiciel
up:
- - Résilience au rançongiciel
  - ../index.md
- - Partie IV — Des sauvegardes qui survivent
  - index.md
---

Le guide de l'ANSSI sur la sauvegarde tient en neuf pages et trente-deux recommandations.[^bp15] Peu de textes offrent un meilleur rapport entre l'effort de lecture et le bénéfice. Ce chapitre en suit l'esprit.

## 15.1 Un îlot

L'infrastructure de sauvegarde forme un îlot, avec sa propre frontière.

Elle ne fait **pas partie du domaine de production**. Le serveur, les dépôts et la console utilisent des comptes locaux ou un annuaire réservé à l'administration. L'administrateur du domaine n'y est personne.

Elle vit dans son **propre réseau**. Un pare-feu interne ne laisse passer que les flux nécessaires, et c'est le serveur de sauvegarde qui va chercher les données chez ses clients, jamais l'inverse. Un serveur de production compromis n'a donc aucun moyen d'ouvrir une connexion vers l'îlot.

Elle a ses **propres administrateurs**, avec des comptes nominatifs, dédiés, protégés par un second facteur. On sépare l'exploitation quotidienne, qui lance et surveille, de l'administration, qui modifie la conservation et supprime. Une suppression importante demande l'accord d'une deuxième personne, fonction que la plupart des logiciels proposent.

```mermaid
flowchart LR
    subgraph P["Production"]
        V["Machines virtuelles"]
        D["Domaine"]
    end
    subgraph I["Îlot de sauvegarde<br/>comptes et réseau séparés"]
        S["Serveur<br/>de sauvegarde"]
        R["Dépôt local<br/>immuable"]
    end
    subgraph H["Hors d'atteinte"]
        O["Copie distante<br/>immuable"]
        B["Support<br/>débranché"]
    end
    S -->|"va chercher"| V
    S --> R
    R --> O
    R --> B
    D -. "aucun droit" .-x S
```


## 15.2 La règle, lettre par lettre

La règle **3-2-1** demande trois exemplaires des données, sur deux supports différents, dont un hors ligne. L'original compte pour un. On la complète aujourd'hui en **3-2-1-1-0**. Le chiffre ajouté exige une copie immuable ou déconnectée, et le zéro exige zéro erreur à la vérification de restauration.

Elle se comprend mieux par les accidents qu'elle couvre. Une deuxième copie protège d'une panne. Un support d'une autre nature protège d'un défaut commun à tous les disques du même modèle. Un exemplaire éloigné protège de l'incendie. Un exemplaire inaltérable protège de quelqu'un.

## 15.3 Séparer selon la sensibilité

Le guide recommande de dédier une instance de sauvegarde à chaque niveau de sensibilité. L'annuaire, l'autorité de certification et le coffre de mots de passe ne partagent pas le même dépôt que les fichiers bureautiques. La raison est directe : une sauvegarde de contrôleur de domaine contient les secrets de tous les comptes. La voler revient à voler l'annuaire, sans déclencher la moindre alerte sur les contrôleurs.

Une petite structure n'aura pas trois serveurs de sauvegarde. Elle peut au moins créer un travail distinct, chiffré avec un autre mot de passe, vers un autre emplacement, pour cette poignée de machines.

## 15.4 Le chiffrement, et la clé

On chiffre les sauvegardes, puisqu'elles sortent des murs et contiennent tout. Cette sage décision crée une nouvelle façon de tout perdre : égarer la clé. Elle ne doit pas se trouver uniquement dans le serveur qu'elle sert à restaurer, ni dans un coffre logiciel lui-même sauvegardé avec elle.

On l'imprime. Deux exemplaires sous enveloppe scellée, dans deux lieux, avec une vérification annuelle. Le NCSC suggère un code QR en plus du texte.[^ncsc15] C'est l'un des rares cas où le papier reste la technologie la plus avancée.

> **Fil rouge, épisode 7**
>
> Le serveur Veeam des Trois Rives est une machine virtuelle du domaine, hébergée sur la grappe qu'elle sauvegarde. Sa clé de chiffrement est dans le coffre de mots de passe. Le coffre est une autre machine virtuelle, sauvegardée par Veeam.
>
> Soline dessine la boucle au tableau devant le directeur financier, sans commentaire. Il regarde quinze secondes et demande combien coûte un serveur physique.

[^bp15]: ANSSI, [guide BP-100](https://messervices.cyber.gouv.fr/documents-guides/anssi_fondamentaux_sauvegarde_systemes_dinformation_v1.1.pdf), version 1.1. Voir en particulier R1, R5 à R8, R11, R12, R14 à R16.
[^ncsc15]: NCSC, [principes cités au chapitre 14](https://www.ncsc.gov.uk/guidance/principles-for-ransomware-resistant-cloud-backups), principe 4.

---
