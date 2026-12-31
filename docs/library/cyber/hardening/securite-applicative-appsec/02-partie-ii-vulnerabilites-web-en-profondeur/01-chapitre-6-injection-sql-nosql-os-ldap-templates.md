---
title: Chapitre 6 — Injection (SQL, NoSQL, OS, LDAP, templates)
source: Cyber/05 Hardening/Applications/Sécurité applicative (AppSec).md
note: Sécurité applicative (AppSec)
up:
- - Sécurité applicative (AppSec)
  - ../index.md
- - Partie II — Vulnérabilités web en profondeur
  - index.md
---

## 6.1 Le mécanisme fondamental

L'injection se produit quand des données fournies par l'utilisateur sont interprétées comme du code par le système cible. La cause est toujours la même : le mélange entre données et instructions dans une même chaîne. Quand un développeur écrit `query = "SELECT * FROM users WHERE name = '" + user_input + "'"`, le contenu de user_input est inséré directement dans la requête SQL. Si l'utilisateur entre `' OR 1=1 --`, le OR 1=1 est toujours vrai, le `--` commente la suite. Le principe est identique pour toutes les injections : SQL, NoSQL, OS, LDAP, templates.

## 6.2 Injection SQL : les techniques

L'injection UNION-based (UNION SELECT pour extraire d'autres tables), error-based (les messages d'erreur contiennent les données), blind boolean-based (la page s'affiche différemment selon la condition — oui/non), blind time-based (SLEEP pour extraire bit par bit — si la réponse prend 5 secondes, le bit est 1), et stacked queries (INSERT, UPDATE, DELETE — les plus dangereuses).

## 6.3 Code vulnérable vs corrigé

La solution fondamentale : le **prepared statement** (requête paramétrée) — séparer la structure de la requête des données. En Django : l'ORM (`Patient.objects.filter(name=user_input)`) plutôt que les raw queries. En Java/JDBC : PreparedStatement avec `?`. En Node/Sequelize : méthodes de l'ORM. En PHP/PDO : prepared statements avec bindParam. La requête paramétrée garantit que l'input est TOUJOURS traité comme une donnée, jamais comme du code SQL.

Les pièges ORM : les raw queries (`cursor.execute("SELECT..." + input)`), les méthodes `extra()` et `RawSQL()` de Django, les tris dynamiques écrits à la main (`?sort=...` recopié dans `ORDER BY`, car un nom de colonne ne peut pas être passé comme une valeur), et les filtres construits dynamiquement à partir d'entrées non validées. La règle : utiliser l'ORM partout, et quand une raw query est inévitable, utiliser des paramètres nommés.

## 6.4 Injection NoSQL, OS et SSTI

**Injection NoSQL** (MongoDB — opérateurs JSON : `{"password": {"$ne": ""}}` rend la condition toujours vraie ; protection : valider le type des entrées). **Injection de commandes OS** (`os.system("ping " + user_ip)` → injection de `; cat /etc/passwd` ; protection : valider l'adresse avec le module `ipaddress`, puis appeler `subprocess.run(["ping", "-c", "1", adresse_validee])` — sans shell, et sans laisser l'utilisateur ajouter une option). **SSTI** (Server-Side Template Injection — Jinja2, Twig — `{{7*7}}` renvoie 49 = SSTI confirmé ; les payloads élaborés permettent l'exécution de commandes ; protection : ne jamais construire le texte du template avec une entrée utilisateur ; passer cette entrée comme simple variable à un template fixe, puis conserver l'échappement automatique).

## 6.5 Défense en profondeur et détection

Couche fondamentale : prepared statements. Couche supplémentaire : validation d'entrée (allowlist). Moindre privilège DB (le compte de l'application n'a pas les droits DROP ou GRANT). WAF (filet — bloque les patterns évidents mais contournable → ne doit JAMAIS être la protection principale). Détection : logs DB (requêtes anormalement longues, UNION SELECT, SLEEP), erreurs SQL dans les logs applicatifs (pic d'erreurs 500), alertes WAF, corrélation SIEM.

## Voir la différence en dix lignes

L'exemple suivant utilise SQLite, inclus avec Python. Le premier appel colle le texte dans la commande. Le second envoie la commande et la valeur séparément :

```python
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE patients (nom TEXT)")
db.executemany("INSERT INTO patients VALUES (?)", [("Alice",), ("Bruno",)])

recherche = "x' OR 1=1 --"

vulnerable = db.execute(
    "SELECT nom FROM patients WHERE nom = '" + recherche + "'").fetchall()
corrige = db.execute(
    "SELECT nom FROM patients WHERE nom = ?", (recherche,)).fetchall()

print(vulnerable)  # [('Alice',), ('Bruno',)]
print(corrige)     # []
```


Dans le premier cas, l'apostrophe ferme la valeur et transforme la suite en condition SQL. Dans le second, la base cherche quelqu'un dont le nom serait réellement `x' OR 1=1 --`. Elle ne trouve personne. On n'a pas essayé de deviner tous les caractères dangereux : on a séparé l'ordre et la donnée.

## Le cas du tri

Un nom de colonne ne peut pas être envoyé comme une valeur ordinaire. Pour un tri, le serveur fait correspondre un petit choix à une colonne prévue :

```python
def colonne_de_tri(choix):
    colonnes = {"nom": "nom", "date": "date_creation"}
    try:
        return colonnes[choix]
    except KeyError:
        raise ValueError("Tri non autorisé") from None
```


Tout autre choix est refusé. Cette règle est plus claire qu'un filtre qui tenterait de supprimer les points-virgules ou certains mots SQL. Elle laisse aussi une trace propre si quelqu'un essaie une valeur inattendue.

> **🎯 SecureHealth — injection SQL :** la recherche de patients utilise une raw query Django. L'attaquant extrait tous les comptes via UNION SELECT. Correction : migration vers l'ORM + compte DB read-only pour la recherche. Détection : alerte Splunk sur les erreurs 500 + règle WAF.

---
