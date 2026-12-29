---
title: Annexe F — Playbooks de référence
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - Annexes
  - index.md
---

Ces deux procédures sont des aide-mémoire, à garder sous la main une fois les chapitres 19 et 23 compris. Elles donnent l'ordre des gestes, pas leur explication.

## Playbook Phishing

1. Trouver tous les destinataires dans la passerelle de messagerie.
2. Chercher les clics dans le proxy : adresse visitée, formulaire envoyé ?
3. Retirer le message des boîtes, bloquer domaine et adresse.
4. Si un mot de passe a été saisi : bloquer la connexion, révoquer les sessions, changer le mot de passe.
5. Contrôler les moyens MFA, les règles de messagerie, les applications autorisées.
6. Lire les connexions **après** le clic, y compris non interactives.
7. Vérifier les fichiers consultés ou téléchargés.
8. Si une pièce jointe a été ouverte : traiter aussi le **poste**.
9. Répondre à la personne qui a signalé, documenter, clore.

## Playbook Ransomware (pré-déploiement détecté)

1. **Isoler** les machines touchées par l'EDR.
2. **Appeler** l'astreinte et le responsable de la réponse, tout de suite.
3. Mettre les sauvegardes hors d'atteinte.
4. Chercher l'étendue : destination, compte, programme, commande.
5. Couper le segment si plusieurs machines sont touchées.
6. Bloquer comptes et destinations.
7. Garder les preuves : ne pas nettoyer, ne pas redémarrer.
8. Chercher la porte d'entrée, pour éviter un retour.
9. Ne rien communiquer à l'extérieur sans la direction.

Les procédures complètes sont dans [Traiter les alertes de sécurité au quotidien](../../traiter-les-alertes-de-securite-au-quotidien/index.md) et [Réponse à incident](../../reponse-a-incident/index.md).

---
