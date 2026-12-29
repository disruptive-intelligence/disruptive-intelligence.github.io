---
title: Chapitre 41 — Réagir à une compromission de compte
source: Cyber/11 Concepts/Au quotidien/Cybersécurité du quotidien.md
note: Cybersécurité du quotidien
up:
- - Cybersécurité du quotidien
  - ../index.md
- - 'Partie VIII — Quand ça tourne mal : réagir et se reconstruire'
  - index.md
---

Découvrir que quelqu'un d'autre utilise son compte provoque une vraie panique, et la panique fait faire les choses dans le désordre. Ce chapitre donne un ordre. Il a été pensé pour être suivi au moment où l'on n'a plus les idées claires.

## 41.1 L'ordre des actions

*Depuis un appareil sain. Si l'ordinateur est peut-être infecté, commencer par en changer : sinon, l'attaquant voit les nouveaux mots de passe.*

**1. Changer immédiatement le mot de passe** du compte compromis, si l'accès est encore possible. Si l'attaquant l'a déjà changé, utiliser la procédure de récupération officielle du service.

**2. Sécuriser l'email maître.** C'est lui qui contrôle la réinitialisation de tous les autres comptes. S'il partageait le même mot de passe, le considérer comme compromis aussi.

**3. Fermer toutes les sessions.** La plupart des services permettent de « déconnecter tous les appareils » dans les paramètres de sécurité. Cette étape est indispensable : celui qui a volé un cookie de session reste connecté, même après le changement de mot de passe, tant qu'on ne l'a pas mis dehors.

**4. Activer le MFA**, ou le refaire s'il existait déjà. L'attaquant a pu ajouter **son** application de codes ou **sa** passkey, et il reviendrait par ce chemin.

**5. Fouiller les réglages du compte.** C'est là que l'attaquant prépare son retour. Chercher et supprimer :

- une adresse email ou un numéro de récupération ajoutés ;
- des règles de **transfert** et des **filtres** qui cachent les alertes de sécurité ;
- des applications tierces autorisées ;
- des appareils liés, des délégués, des mots de passe d'application.

**6. Changer le mot de passe partout** où il était réutilisé. C'est l'étape la plus longue, et la meilleure publicité pour un gestionnaire.

**7. Documenter** ce qui s'est passé : captures d'écran, emails reçus, dates, actions effectuées. La plainte ou le signalement s'appuieront dessus.

**8. Prévenir les contacts** si le compte a pu leur écrire, en passant par un autre canal. Un message « ignore ce que je t'ai envoyé » venant du compte piraté n'a aucune valeur.

## 41.2 Quand l'email maître est touché

C'est le pire scénario, parce que l'email contrôle la réinitialisation de mot de passe de tous les autres comptes. Si l'attaquant a accès à votre Gmail, il peut demander la réinitialisation de votre banque, de votre cloud, de vos réseaux sociaux. Reprendre l'email d'abord, puis tous les comptes liés.

Si vous n'y avez plus accès du tout, lancer immédiatement la récupération du fournisseur. La faire depuis un appareil et un lieu **habituels** augmente les chances, car le service compare la demande à vos connexions passées. Cela peut prendre plusieurs jours.

Ces jours d'attente ne sont pas perdus. Prévenir la banque, et changer l'adresse de contact des comptes encore accessibles, pour que l'attaquant ne reçoive plus leurs messages de réinitialisation.

## 41.3 Les erreurs à ne pas faire

**Tout changer en même temps, sans ordre.** On risque de perdre l'accès à tout, et de se déconnecter du seul appareil qui a encore une session valide.

**Supprimer le compte compromis.** Le geste soulage, mais on perd l'historique, les données et les preuves. Sur certains services, l'attaquant peut même recréer un compte au même nom.

**Attendre**, en espérant qu'il n'y aura pas de conséquences. Un accès qui fonctionne est exploité, ou revendu à quelqu'un qui l'exploitera.

**Payer un « hacker éthique »** trouvé sur les réseaux sociaux, qui promet de récupérer un compte Instagram ou Snapchat. C'est une seconde arnaque, et elle vise précisément ceux qui viennent de demander de l'aide en public.

**Donner un code** à un prétendu support qui vous contacte. Le vrai support ne vient jamais vers vous.

---

<a id="chapitre-42"></a>
