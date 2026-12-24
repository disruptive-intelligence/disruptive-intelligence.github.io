---
title: Annexe E — Matrice de décision cloud vs on-premise vs hybride
source: Cyber/09 IA & sécurité/IA et sécurité.md
note: IA et sécurité
up:
- - IA et sécurité
  - ../index.md
- - Annexes
  - index.md
---

|Critère                                 |Cloud (API)                                   |On-premise                   |Hybride                                    |
|----------------------------------------|----------------------------------------------|-----------------------------|-------------------------------------------|
|**Données sensibles (santé, financier)**|⚠️ DPA obligatoire, transfert hors UE à évaluer|✅ Données restent dans le SI |✅ Données sensibles on-prem, reste en cloud|
|**Données de santé (HDS)**              |⚠️ Certificat HDS à vérifier pour le service d’IA|✅ Si hébergement de ses propres données ; certification si pour un tiers|✅ Séparation par criticité                 |
|**Coût initial**                        |✅ Faible (pay-per-use)                        |❌ Élevé (GPU, infrastructure)|⚠️ Modéré                                   |
|**Coût récurrent**                      |⚠️ Variable, plafond à fixer (agents et raisonnement)                     |✅ Prévisible (amortissement) |⚠️ Double gestion                           |
|**Performance / qualité**               |✅ Meilleurs modèles disponibles               |⚠️ Dépend du matériel ; les modèles ouverts progressent vite        |✅ Best of both                             |
|**Contrôle**                            |❌ Dépendance fournisseur                      |✅ Contrôle total             |⚠️ Complexité accrue                        |
|**Maintenance**                         |✅ Gérée par le fournisseur                    |❌ Responsabilité interne     |⚠️ Mixte                                    |
|**Latence**                             |⚠️ Variable (réseau)                           |✅ Prévisible (locale)        |⚠️ Variable selon le composant              |
|**Disponibilité**                       |⚠️ Dépendance fournisseur                      |✅ Maîtrisée                  |⚠️ Points de défaillance multiples          |
|**Compétences requises**                |✅ Faibles (API)                               |❌ ML Ops, GPU management     |⚠️ Les deux                                 |

**Recommandation NovaSanté :** interne pour l’assistant RAG (données de santé, maîtrise des journaux) et le module fraude ; cloud possible pour les usages sans donnée sensible (contenu marketing, aide à la rédaction sans données personnelles). Avec un « hybride », interdire le débordement automatique vers le cloud quand le serveur interne est saturé.

-----
