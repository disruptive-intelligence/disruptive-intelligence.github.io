---
title: 'Annexe D — Architecture de référence : assistant RAG sécurisé'
source: Cyber/09 IA & sécurité/IA et sécurité.md
note: IA et sécurité
up:
- - IA et sécurité
  - ../index.md
- - Annexes
  - index.md
---

```mermaid
flowchart TD
    U["Utilisateur<br/>authentifié par SSO"] -->|"HTTPS, mTLS"| P["Reverse proxy Nginx<br/>TLS 1.3, débit,<br/>JWT, WAF"]
    P --> I["Contrôle d'entrée<br/>données, secrets,<br/>injections"]
    I --> O["Orchestrateur RAG<br/>recherche, prompt,<br/>sources"]
    O <--> V["Base pgvector<br/>droits filtrés,<br/>chiffrement"]
    O <--> L["Serveur LLM<br/>GPU dédié,<br/>aucun accès sortant"]
    O --> S["Contrôle de sortie<br/>fuites, cohérence,<br/>liens externes"]
    S --> R["Réponse avec ses sources"]
    O -.-> J["Journaux SIEM<br/>sources, filtres,<br/>latence, coût"]
```


**Alimentation de la base**

```mermaid
flowchart LR
    D["Sources<br/>SharePoint, Confluence<br/>écriture restreinte"] --> T["Extraction<br/>Apache Tika"]
    T --> N["Nettoyage<br/>recherche d'injections"]
    N --> A["Validation<br/>référent documentaire"]
    A --> C["Découpage et embeddings<br/>métadonnées de droits"]
    C --> B["Base vectorielle"]
```


Le **backend est le seul point de passage** : ni la base vectorielle ni le serveur LLM ne sont joignables par les utilisateurs. L’orchestrateur est une application FastAPI ; le modèle tourne sous Ollama ou vLLM. Les **droits** sont filtrés dans la requête elle-même, puis revérifiés par la Row-Level Security.

Les **journaux** gardent l’identité, les sources utilisées et le résultat des filtres. Le texte des échanges, qui contient des données de santé, y est tronqué ou pseudonymisé.

-----
