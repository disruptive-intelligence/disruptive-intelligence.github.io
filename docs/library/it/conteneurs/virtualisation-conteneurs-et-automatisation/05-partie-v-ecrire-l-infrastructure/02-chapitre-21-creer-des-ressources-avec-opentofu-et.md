---
title: Chapitre 21 — Créer des ressources avec OpenTofu et Terraform
source: IT/08 Conteneurs & automatisation/Virtualisation/Virtualisation, conteneurs et automatisation.md
note: Virtualisation, conteneurs et automatisation
up:
- - Virtualisation, conteneurs et automatisation
  - ../index.md
- - Partie V — Écrire l'infrastructure
  - index.md
---

## 21.1 Deux outils presque jumeaux

**Terraform**, de la société HashiCorp, a popularisé cette approche. En 2023, sa licence a changé et n'est plus libre au sens strict. Une partie de la communauté a poursuivi une version libre, **OpenTofu**, sous l'égide de la Linux Foundation. Le langage est le même pour l'essentiel, et les deux outils divergent lentement. OpenTofu sait par exemple chiffrer lui-même son fichier d'état[^c21-tofu].

## 21.2 Lire une configuration

Voici la description d'une machine virtuelle sur une plateforme Proxmox. Le détail des options dépend du module employé ; ce qui compte est la structure.

```hcl
terraform {
  required_providers {
    proxmox = {
      source  = "bpg/proxmox"
      version = "~> 0.80"
    }
  }
}

variable "nombre_web" {
  type    = number
  default = 2
}

resource "proxmox_virtual_environment_vm" "web" {
  count     = var.nombre_web
  name      = "web-${count.index + 1}"
  node_name = "hote-1"
  tags      = ["web", "production"]

  clone {
    vm_id = 9000
  }

  cpu {
    cores = 2
  }

  memory {
    dedicated = 4096
  }
}
```


Le premier bloc déclare un **fournisseur**, c'est-à-dire le connecteur qui sait parler à la plateforme. Il en existe pour presque tout : hyperviseurs, clouds, pare-feu, DNS. Le deuxième déclare une **variable**. Le troisième déclare une **ressource**, ici deux machines clonées du modèle 9000. Pour en avoir cinq, on change un chiffre.

Cet extrait illustre la syntaxe et n'a pas été exécuté sur une plateforme réelle. La version du module est à vérifier avant tout usage.

## 21.3 Le plan avant l'action

Le travail suit toujours le même cycle :

1. `tofu init` télécharge les fournisseurs nécessaires.
2. `tofu plan` compare la description à la réalité et *annonce* ce qui va changer.
3. Quelqu'un lit ce plan.
4. `tofu apply` exécute.

La troisième étape est la seule qui demande un humain, et c'est la plus importante. Le plan distingue ce qui sera ajouté, modifié et *détruit*. Une ligne « must be replaced » signifie que la ressource sera supprimée puis recréée. Sur un serveur web, ce n'est rien. Sur une base de données, c'est un désastre. On apprend donc à chercher ce mot avant tout autre.

## 21.4 Le fichier d'état, trésor et danger

Pour savoir quelle machine correspond à quelle ligne, l'outil tient un registre : l'**état**, ou *state*. Sans lui, il ne reconnaît plus rien et veut tout recréer.

Ce fichier contient aussi, bien souvent, des *secrets en clair* : le mot de passe d'une base, une clé générée. La documentation de Terraform le dit nettement : marquer une valeur comme sensible la masque à l'écran, mais elle reste enregistrée dans l'état[^c21-sensible]. On le traite donc comme un coffre :

- on le range dans un stockage distant, chiffré et sauvegardé, jamais dans Git ;
- on verrouille son accès, afin que deux personnes ne le modifient pas ensemble ;
- on limite le nombre de ceux qui peuvent le lire ;
- on emploie, quand c'est possible, des valeurs *éphémères* qui n'y sont pas écrites.

## 21.5 Séparer les environnements

Un même code doit créer un environnement de test et un environnement de production, sans que l'un mette l'autre en danger. On rassemble les parties communes dans un **module**, une sorte de recette réutilisable, puis on l'appelle avec des paramètres différents : deux petites machines d'un côté, six grandes de l'autre.

Chaque environnement garde son *propre* état et ses *propres* droits. Un état unique pour toute l'entreprise paraît simple au début. Il devient vite lent, dangereux et impossible à partager : une erreur sur un serveur de test peut alors toucher la production. On découpe donc par environnement, puis par domaine, avec un état pour le réseau, un autre pour les bases, un autre pour chaque application.

## 21.6 La dérive

Un administrateur ouvre un port à la main, un soir d'incident. Le code ne le sait pas. L'écart entre la description et la réalité s'appelle la **dérive**. Au prochain `apply`, l'outil refermera ce port, et le service tombera sans que personne ne comprenne.

On la détecte en lançant chaque nuit un `plan` qui ne modifie rien et signale les différences. Une dérive a toujours une explication : une urgence, une habitude, ou un intrus. Les trois méritent d'être connues.

> **À retenir.** Lire le plan, protéger l'état, surveiller la dérive. Ces trois réflexes évitent la plupart des catastrophes.

[^c21-tofu]: OpenTofu, *State and Plan Encryption*. https://opentofu.org/docs/language/state/encryption/
[^c21-sensible]: HashiCorp, *Manage sensitive data in your configuration*. https://developer.hashicorp.com/terraform/language/manage-sensitive-data
