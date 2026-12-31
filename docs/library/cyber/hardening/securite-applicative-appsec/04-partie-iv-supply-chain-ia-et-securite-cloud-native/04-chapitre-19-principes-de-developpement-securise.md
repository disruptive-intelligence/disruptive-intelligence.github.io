---
title: Chapitre 19 — Principes de développement sécurisé
source: Cyber/05 Hardening/Applications/Sécurité applicative (AppSec).md
note: Sécurité applicative (AppSec)
up:
- - Sécurité applicative (AppSec)
  - ../index.md
- - Partie IV — Supply chain, IA et sécurité cloud-native
  - index.md
---

Les principes universels : **validation d'entrée** (allowlist > blocklist, validation côté serveur TOUJOURS — le frontend est contournable), **encodage de sortie** (contextuel — HTML, JS, URL, SQL), **moindre privilège** (l'application n'a que les droits nécessaires — DB read-only pour les requêtes de lecture, IAM minimal pour les Lambda), **défense en profondeur** (plusieurs couches — code + tests + WAF + monitoring), **secure by default** (la configuration par défaut est sécurisée — pas de debug, pas de directory listing, pas de credentials par défaut), **fail securely** (en cas d'erreur, l'application refuse l'accès plutôt que de le permettre — un catch qui renvoie toutes les données est pire qu'un crash), et **ne pas réinventer la cryptographie** (utiliser les bibliothèques éprouvées — pas d'algorithme maison, pas de « j'ai inventé un hash plus rapide »).

Les secure coding guidelines par langage/framework : **Python/Django** (ORM plutôt que raw queries, template auto-escaping activé, CSRF middleware activé, settings.py séparé par environnement), **JavaScript/Node/Express** (helmet pour les headers de sécurité, express-validator pour la validation, pas de eval/Function, protection contre le prototype pollution), **Java/Spring** (Spring Security pour l'auth, prepared statements, CSRF protection activée, Content Security Policy). Pour chaque : les patterns sécurisés et les anti-patterns.

## L'erreur est aussi un parcours à concevoir

L'API de contrôle des droits ne répond plus. Un développeur ajoute un bloc `except` et laisse passer les demandes pour éviter une panne visible. L'application semble robuste, mais elle vient d'ouvrir les dossiers à tout le monde. Pour un accès sensible, l'absence de réponse doit donner un refus clair.

```python
def acces_autorise(service, utilisateur, dossier):
    try:
        return service.verifier(utilisateur, dossier) is True
    except TimeoutError:
        return False
```


Le code appelant journalise ensuite la panne et explique au médecin que l'accès ne peut pas être vérifié. Un message trop vague ferait croire à une interdiction. Pour un service médical, une procédure d'urgence contrôlée peut être nécessaire. Elle doit être prévue, enregistrée et relue ; elle ne doit pas naître dans un `except` oublié.

## Rendre le bon choix facile

Une règle de quarante pages ne protège pas si le modèle de projet active tout par défaut. SecureHealth fournit une base où la connexion, les tests, les journaux et les en-têtes sont déjà prêts. Le développeur ajoute son besoin au lieu de reconstruire ces protections chaque fois.

L'exception reste possible, mais elle demande une raison visible. C'est plus efficace que de rappeler à quarante personnes de ne jamais oublier quinze réglages. On ne demande pas aux gens d'être parfaits ; on construit un chemin où l'erreur devient plus difficile.

---
