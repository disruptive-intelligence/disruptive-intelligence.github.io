---
title: Chapitre 12 — File Upload, désérialisation et race conditions techniques
source: Cyber/05 Hardening/Applications/Sécurité applicative (AppSec).md
note: Sécurité applicative (AppSec)
up:
- - Sécurité applicative (AppSec)
  - ../index.md
- - Partie II — Vulnérabilités web en profondeur
  - index.md
---

## 12.1 File Upload

Les attaques : webshell upload (un fichier PHP/ASPX uploadé et exécuté par le serveur web), path traversal dans le filename (`../../etc/cron.d/backdoor`), bypass de validation (extension double `shell.php.jpg`, magic bytes manipulés, Content-Type forgé). Les défenses : validation côté serveur (type MIME vérifié par le contenu, pas par l'extension ou le Content-Type), renommage aléatoire (UUID — le nom original n'est jamais utilisé), stockage hors du webroot (ou mieux : S3 avec des URLs pré-signées), scan antimalware, Content-Disposition: attachment (force le téléchargement, pas l'exécution).

## 12.2 Désérialisation

Les objets sérialisés exécutent du code au moment de la désérialisation — Java (`ObjectInputStream`), PHP (`unserialize()`), Python (`pickle.loads()`). Si les données sérialisées proviennent de l'utilisateur, l'attaquant peut injecter un objet qui exécute du code à la désérialisation. La règle : ne JAMAIS désérialiser des données non fiables. Alternatives : JSON (pas d'exécution de code), Protocol Buffers, MessagePack.

## 12.3 Race conditions techniques

*Ce chapitre traite les race conditions au niveau technique — les problèmes de concurrence dans le code et le système. Le Ch.7 traite les abus de concurrence au niveau logique métier (coupon stacking, double-spend fonctionnel).*

Le **TOCTOU** (Time of Check to Time of Use — le système vérifie une condition, puis agit sur cette condition, mais entre les deux un autre processus a modifié l'état. Exemple : vérifier qu'un fichier existe, puis le lire — entre la vérification et la lecture, le fichier a été remplacé par un lien symbolique vers /etc/shadow). Le **file write race** (deux processus écrivent le même fichier simultanément — corruption de données ou écrasement). Les **transactions non atomiques** (une opération en base de données qui devrait être atomique est implémentée en plusieurs requêtes séparées — entre les requêtes, un autre processus modifie les données).

Les défenses : **verrous** (mutexes, file locking — sérialiser les accès concurrents), **transactions atomiques** (BEGIN TRANSACTION / COMMIT — la base de données garantit l'atomicité), **isolation levels** (SERIALIZABLE pour les opérations critiques — empêche les lectures fantômes), **idempotency keys** (une clé unique par opération — si la même requête est envoyée deux fois, elle n'est exécutée qu'une fois), et **compare-and-swap** (vérifier que la valeur n'a pas changé entre la lecture et l'écriture).

## Recevoir un document sans lui faire confiance

Une ordonnance arrive sous le nom `examen.pdf`. L'application crée un nouveau nom, limite la taille et la place dans une zone d'attente privée. Un service séparé vérifie le format et le danger possible. Le document devient visible seulement après cette étape. Si le contrôle tombe en panne, le fichier reste en attente ; il n'est pas publié « pour ne pas bloquer ».

Contrôler les premiers octets ne garantit pas que le fichier est inoffensif. Un même fichier peut être compris de deux façons, et un PDF valide peut contenir un piège. Pour une image, la réécrire dans un nouveau fichier retire une partie des données cachées. Pour les formats complexes, isolez le programme qui les ouvre et tenez-le à jour.

## Éviter le double paiement

Deux demandes lisent un crédit de 100 euros au même moment. Chacune croit pouvoir acheter un service à 80 euros. Il faut vérifier et retirer le crédit dans une même opération :

```python
def debiter(db, compte_id, montant):
    """La base décide : une ligne modifiée si le solde suffit, zéro sinon."""
    if montant <= 0:
        raise ValueError("Montant invalide")
    with db:
        resultat = db.execute(
            "UPDATE comptes SET solde = solde - ? "
            "WHERE id = ? AND solde >= ?", (montant, compte_id, montant))
    return resultat.rowcount == 1
```


Ce modèle fonctionne parce que la condition et la modification appartiennent à la même commande. Une clé d'idempotence règle un autre cas : le client renvoie la **même** demande après une coupure. On garde donc les deux protections. L'une empêche de dépenser un crédit absent ; l'autre empêche de répéter une opération déjà acceptée.

---
