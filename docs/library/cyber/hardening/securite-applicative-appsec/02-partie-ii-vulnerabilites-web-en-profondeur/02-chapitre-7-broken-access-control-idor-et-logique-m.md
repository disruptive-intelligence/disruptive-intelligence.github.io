---
title: Chapitre 7 — Broken Access Control, IDOR et logique métier
source: Cyber/05 Hardening/Applications/Sécurité applicative (AppSec).md
note: Sécurité applicative (AppSec)
up:
- - Sécurité applicative (AppSec)
  - ../index.md
- - Partie II — Vulnérabilités web en profondeur
  - index.md
---

## 7.1 Le problème n°1 du OWASP Top 10

Le Broken Access Control est en première position depuis 2021. Le problème fondamental : l'application ne vérifie pas si l'utilisateur a le DROIT de faire ce qu'il demande. Le développeur implémente l'authentification (qui est l'utilisateur ?) mais oublie l'autorisation (a-t-il le droit d'accéder à CETTE ressource ?). Le frontend masque les boutons — mais rien n'empêche l'attaquant d'appeler directement l'endpoint API.

## 7.2 IDOR (Insecure Direct Object Reference)

L'attaquant change l'ID dans l'URL/API pour accéder aux données d'un autre utilisateur. `GET /api/patients/1234` → `GET /api/patients/1235`. Si l'API renvoie le dossier du patient 1235 sans vérifier que l'utilisateur connecté a le droit d'y accéder, c'est un IDOR. Horizontal privilege escalation (accéder aux données d'un autre utilisateur du même rôle) vs vertical (accéder à des fonctionnalités réservées à un rôle supérieur).

## 7.3 Abus de logique métier et race conditions de niveau métier

*Ce chapitre traite les race conditions au niveau métier — les abus de concurrence qui exploitent la logique fonctionnelle de l'application. Le Ch.12 traite les race conditions au niveau technique (TOCTOU, atomicité, verrouillage).*

Le **price manipulation** (modifier le prix dans la requête API avant envoi — le frontend affiche 99 €, l'attaquant envoie `"price": 1` dans le body). Le **workflow bypass** (sauter une étape de validation — l'attaquant appelle directement l'endpoint de confirmation sans passer par la vérification). Le **coupon stacking** (appliquer un coupon de réduction plusieurs fois en envoyant des requêtes concurrentes — la vérification « coupon déjà utilisé ? » est faite AVANT l'application, et 2 requêtes simultanées passent toutes les deux). Le **double-spend métier** (utiliser le même crédit/solde deux fois en exploitant le timing — 2 requêtes d'achat simultanées avec le même solde, les deux sont validées avant que le solde ne soit décrémenté). Le **negative quantity** (commander -1 article pour créditer son compte au lieu de le débiter).

## 7.4 Défense et détection

Le middleware d'autorisation systématique (ne JAMAIS faire confiance au frontend — vérifier l'ownership à chaque requête côté serveur : `if patient.owner != request.user: return 403`). Les tests d'autorisation automatisés (une suite de tests qui vérifie que chaque endpoint refuse l'accès à un utilisateur non autorisé). Pour la logique métier : la validation côté serveur de tous les paramètres critiques (prix, quantité, montant — le frontend est un affichage, le serveur est la vérité), les idempotency keys pour les opérations critiques, et la sérialisation des opérations financières (transactions DB avec isolation level approprié). Détection : alertes sur les accès à des ressources hors scope de l'utilisateur (logs d'autorisation).

## Pourquoi un test avec un seul compte ne suffit pas

Le développeur se connecte, ouvre son dossier et tout fonctionne. Il ne remarque pas que l'application a oublié de vérifier le propriétaire. Pour voir la faille, il faut deux comptes : Alice crée un document, Bruno essaie de l'ouvrir. Répétez ensuite l'essai pour la modification, l'export, la suppression et les fichiers joints.

Une fonction de règle claire peut être testée sans lancer toute l'application :

```python
def peut_lire(dossier, utilisateur):
    return (
        dossier["patient_id"] == utilisateur["id"]
        or utilisateur["id"] in dossier["medecins_autorises"]
    )

def test_un_autre_patient_est_refuse():
    dossier = {"patient_id": 10, "medecins_autorises": {42}}
    assert not peut_lire(dossier, {"id": 11})

def test_un_medecin_autorise_peut_lire():
    dossier = {"patient_id": 10, "medecins_autorises": {42}}
    assert peut_lire(dossier, {"id": 42})
```


Dans l'application réelle, utilisez si possible une requête qui cherche directement **le dossier 1235 parmi ceux que cet utilisateur peut lire**. Aucun objet interdit n'est alors chargé. Répondre `404` évite aussi d'indiquer que le dossier existe, tandis que `403` peut aider dans un outil interne. Le choix doit rester le même partout.

## L'identifiant aléatoire ne remplace pas le droit

Remplacer `1235` par une longue suite aléatoire rend la recherche plus difficile. Mais une adresse peut être copiée dans un e-mail, un historique ou un journal. Si elle arrive entre de mauvaises mains, le serveur doit encore refuser. L'identifiant aide à limiter la découverte ; la règle d'accès décide de la lecture.

Les règles métier demandent la même attention. Pour un code promo, l'essai utile envoie deux demandes au même moment. Pour un remboursement, il teste une somme négative et un montant plus élevé que l'achat. Ces cas paraissent étranges à une personne honnête. Ils sont précisément intéressants parce que l'application ne les avait pas imaginés.

> **🎯 SecureHealth — IDOR :** `GET /api/patients/1234` renvoie le dossier du patient 1234 sans vérifier que l'utilisateur connecté est le médecin traitant ou le patient lui-même. Un patient peut accéder au dossier de n'importe quel autre patient. Correction : middleware vérifiant `patient.treating_doctor == request.user OR patient.user == request.user`.

---
