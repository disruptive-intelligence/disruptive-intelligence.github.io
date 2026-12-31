---
title: Chapitre 2 — Anatomie d'une attaque, jour par jour
source: Cyber/08 Gouvernance & résilience/Résilience/Résilience au rançongiciel.md
note: Résilience au rançongiciel
up:
- - Résilience au rançongiciel
  - ../index.md
- - Partie I — Comprendre ce qui arrive
  - index.md
---

Le chiffrement est la dernière scène. Tout ce qui permet ou interdit la reprise s'est joué avant, pendant une période où l'entreprise travaillait normalement. Comprendre cette période sert à savoir ce qu'il faut protéger, et à quel moment on peut encore agir.

## 2.1 L'entrée

Les portes changent un peu d'une année à l'autre, sans se renouveler vraiment : un équipement exposé sur Internet et non corrigé, un compte volé, un message piégé, un appel téléphonique au support. En 2025, dans les cas où Mandiant a pu déterminer l'origine, 21 % des attaques par rançongiciel commençaient par des identifiants légitimes, le plus souvent sur un VPN ou un accès Bureau à distance.[^gtig2]

Celui qui entre n'est pas toujours celui qui chiffre. Un premier groupe ouvre l'accès et le vend, un second l'exploite. Le passage de l'un à l'autre se comptait autrefois en jours. Mandiant relève une médiane de vingt-deux secondes dans ses enquêtes de 2025 : le vendeur livre l'accès directement à l'acheteur.[^mtrends] Une alerte banale sur un poste de travail, traitée le lendemain, peut donc déjà concerner une équipe de rançonneurs.

## 2.2 La montée

L'intrus cherche ensuite à devenir administrateur. Il lit la mémoire des machines, demande des tickets à l'annuaire, fouille les partages. Les documents qu'il préfère sont les nôtres : procédures d'installation, schémas réseau, listes de serveurs, fichiers de mots de passe. La documentation que l'on a soigneusement rédigée pour les collègues lui sert de guide de visite.

Il se déplace avec des outils ordinaires. Dans environ 85 % des intrusions étudiées, il utilise le Bureau à distance avec un compte volé ou créé pour l'occasion.[^gtig2] Rien de tout cela ne ressemble à un virus.

## 2.3 Le vol

Les données partent avant le chiffrement, par des outils de synchronisation courants, vers un stockage en ligne. L'opération peut être très rapide. L'avis conjoint du FBI, de la CISA et de leurs partenaires européens sur le groupe Akira mentionne des exfiltrations achevées un peu plus de deux heures après l'entrée.[^akira] À la British Library, 440 Go sont sortis en une nuit, à 1 h 30 du matin.

## 2.4 Le sabotage

Vient alors l'étape qui intéresse directement ce cours. L'attaquant détruit ce qui permettrait de se passer de lui. Il supprime les copies instantanées de Windows, se connecte à la console de sauvegarde, efface les travaux et les dépôts, change les mots de passe des hyperviseurs. Il le fait calmement, avec les droits qu'il a acquis, quelques heures ou quelques jours avant de se montrer.

## 2.5 Le déclenchement

Le chiffrement part de nuit, un vendredi ou la veille d'un jour férié. Il vise de préférence les hyperviseurs : une dizaine de connexions suffit alors pour éteindre et chiffrer trois cents serveurs. Au matin, le premier signe est souvent un employé qui n'arrive pas à ouvrir sa session.

```mermaid
flowchart TB
    A["Entrée<br/>VPN, compte volé, faille, appel"] --> B["Montée en droits<br/>de l'utilisateur à l'administrateur"]
    B --> C["Repérage<br/>annuaire, sauvegardes, hyperviseurs"]
    C --> D["Vol des données"]
    D --> E["Sabotage de la reprise<br/>sauvegardes, copies, consoles"]
    E --> F["Chiffrement<br/>de nuit, par l'hyperviseur"]
    C -.->|"fenêtre où l'on peut<br/>encore tout sauver"| E
```


Entre l'entrée et le chiffrement s'écoulent des heures, des jours, parfois deux mois. Au service de santé irlandais, la première machine a été infectée le 18 mars 2021 et le chiffrement lancé le 14 mai. Deux jours avant, un hôpital du réseau avait donné l'alerte. La veille, l'éditeur de l'antivirus avait écrit à l'équipe de sécurité.[^hse] La fenêtre existait. Personne n'était en position de s'en servir.

> **Fil rouge, épisode 1**
>
> Soline commence par reprendre l'histoire de la coopérative voisine avec son homologue, autour d'un café et sans enregistrement. L'intrus est entré par le compte VPN d'un installateur de chambres froides. Il est resté douze jours. Le onzième, il a ouvert la console de sauvegarde avec le compte d'administration du domaine et supprimé quatorze mois d'historique en vingt minutes.
>
> Elle note une phrase de son collègue : « On avait des sauvegardes. On en avait même deux. Elles étaient au même endroit que nous. »

[^gtig2]: Google Threat Intelligence Group, [étude citée au chapitre 1](https://cloud.google.com/blog/topics/threat-intelligence/ransomware-ttps-shifting-threat-landscape).
[^mtrends]: Mandiant, [*M-Trends 2026*](https://cloud.google.com/blog/topics/threat-intelligence/m-trends-2026), mars 2026.
[^akira]: CISA, FBI et partenaires, [*#StopRansomware: Akira Ransomware*](https://www.cisa.gov/news-events/cybersecurity-advisories/aa24-109a), avis AA24-109A mis à jour en novembre 2025.
[^hse]: Comptroller and Auditor General (Irlande), [*Financial impact of cyber security attack*](https://www.audit.gov.ie/en/find-report/publications/2022/12-financial-impact-of-cyber-security-attack.pdf), 2022.

---
