---
title: 'Chapitre 38 — Cas complet : compromission de compte M365 avec BEC'
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - Partie VIII — Études de cas et synthèse
  - index.md
---

**Le signalement.** Une personne du service financier d'un client de CyberShield remarque, dans ses messages envoyés, des e-mails qu'elle n'a pas écrits. C'est elle qui donne l'alerte, aucun outil ne l'a fait.

**La connexion.** Les journaux Entra ID montrent une session ouverte depuis un hébergeur néerlandais, avec une MFA marquée comme réussie. La victime a en réalité saisi ses identifiants, quelques minutes plus tôt, sur un faux portail relais : la MFA a été « passée » par interception du jeton de session, comme expliqué au § 19.2.

**Les actions de l'attaquant.** Le journal d'audit de Microsoft 365 permet de reconstituer ce qu'il a fait, minute par minute :

| Heure | Action |
|---|---|
| J 09:12 | Session depuis l'adresse inconnue |
| J 09:20 | Règle : les réponses du prestataire vont dans « Flux RSS » |
| J 09:35 | 45 fichiers téléchargés dans l'espace Finance |
| J+1 08:05 | Trois e-mails : nouveau RIB, virement de 180 000 € |

L'ordre est révélateur. Il ne demande pas d'argent tout de suite. Il commence par cacher les futures réponses, puis lit les dossiers pour comprendre qui paie qui, et n'écrit que le lendemain, avec un vocabulaire et un contexte parfaitement crédibles. C'est ce qui rend ces fraudes si efficaces.

**L'étendue.** Le domaine du faux portail est cherché dans les journaux du proxy. Deux autres personnes ont cliqué, sans qu'aucun envoi de formulaire n'apparaisse. Leurs connexions sont vérifiées malgré tout, parce que le proxy ne voit pas ce qui a été ouvert sur un téléphone.

**Le confinement.** L'ordre des gestes tient compte d'une urgence qui n'est pas technique : le virement.

1. bloquer la connexion du compte, révoquer les sessions ;
2. **appeler** le prestataire et la banque, par un numéro connu ;
3. supprimer la règle, après en avoir gardé une copie ;
4. vérifier les moyens MFA, les applications autorisées, les transferts ;
5. changer le mot de passe, rouvrir le compte ;
6. bloquer le domaine.

L'appel au prestataire et à la banque vient en deuxième position, avant le nettoyage du compte. Une règle de messagerie peut attendre dix minutes, un virement parti ne revient pas toujours.

**Résultat.** Le virement est arrêté à temps. Les 45 fichiers contiennent des données personnelles : la question de la **notification à la CNIL** se pose dans les 72 heures.

**À retenir.** Aucun poste n'a été infecté. L'EDR n'a rien vu, et il n'avait rien à voir.

C'est tout l'intérêt de ce cas : une enquête entièrement menée dans le cloud, sans aucun poste à examiner. Un SOC qui ne surveille que ses machines l'aurait découverte par la banque.

---
