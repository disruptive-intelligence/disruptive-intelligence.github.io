---
title: 'Chapitre 15 — Email, SMS et messageries : reconnaître les pièges'
source: Cyber/11 Concepts/Au quotidien/Cybersécurité du quotidien.md
note: Cybersécurité du quotidien
up:
- - Cybersécurité du quotidien
  - ../index.md
- - Partie IV — Communications, arnaques et ingénierie sociale
  - index.md
---

La plupart des arnaques commencent par un message. Il peut être grossier ou parfaitement imité, mais il cherche toujours la même chose : vous faire cliquer, répondre ou appeler avant d'avoir réfléchi. Ce chapitre explique où il arrive, à quoi on le reconnaît, et quoi faire quand on a cliqué.

## 15.1 Les canaux

Les vecteurs : **phishing par email** (faux email d'un service légitime — banque, impôts, La Poste, Netflix, PayPal, Amazon), **smishing par SMS** (faux SMS de livraison — « votre colis est en attente de confirmation de livraison », faux Ameli — « votre carte Vitale arrive à expiration », faux CPF — « votre solde CPF expire le 31/12 », faux contravention — « vous avez un PV non payé », ou encore le faux péage), et **phishing par messagerie** (WhatsApp, Telegram, Instagram — « ton compte va être supprimé, vérifie-toi ici », ou le classique « maman, j'ai changé de numéro »).

Le nom change avec le support, mais la mécanique reste identique. Trois autres canaux sont traités ailleurs dans ce cours : le **téléphone** (*vishing*, Ch.16), le **QR code** (*quishing*, Ch.12) et le **faux CAPTCHA** (Ch.6.3). Les escrocs les enchaînent volontiers. Un SMS de colis récupère votre numéro et votre banque, et un appel suit quelques jours plus tard.

![Mémo officiel sur l'hameçonnage : but, méthode et réactions conseillées](../../../../assets/cybersecurite-du-quotidien-memo-hameconnage.webp)

*Mémo « L'hameçonnage », à imprimer ou à transmettre. Source : [Cybermalveillance.gouv.fr](https://www.cybermalveillance.gouv.fr/tous-nos-contenus/kit-de-sensibilisation), [Licence ouverte 2.0](https://www.etalab.gouv.fr/licence-ouverte-open-licence/).*

## 15.2 Les signaux d'alerte

Aucun signe ne suffit à lui seul, mais ils arrivent rarement seuls. Le premier est l'**urgence** ou la menace : « action requise immédiatement », « votre compte sera fermé ».

Le deuxième est l'**adresse de l'expéditeur**. Il faut regarder l'adresse complète, pas seulement le nom affiché, que chacun choisit librement : `service-client@banque-securite.com` n'est pas la banque, même si l'écran affiche « Service client ».

Le troisième est le **lien** qui ne mène pas au domaine officiel. Sur ordinateur, survoler le lien sans cliquer affiche sa destination ; sur mobile, c'est un appui long. On lit ensuite le domaine à partir de la première barre oblique, comme expliqué au Ch.8.3.

Vient enfin la **demande** elle-même. Aucune banque, aucune administration, aucun service légitime ne demande un code, un mot de passe ou un numéro de carte par message. Une **pièce jointe inattendue** (PDF, ZIP, HTML, fichier Office) mérite la même prudence : ne pas l'ouvrir sans avoir vérifié auprès de l'expéditeur.

Un cas trompe beaucoup de monde, celui de la **petite somme à payer**, 1,99 € pour un colis. On paie sans réfléchir, parce que le risque semble minuscule. Mais le but n'est pas la somme : c'est votre numéro de carte, puis l'appel du faux conseiller quelques jours plus tard.

## 15.3 Ce qui n'est plus une preuve

Plusieurs repères que l'on enseignait il y a dix ans sont devenus trompeurs, et il est important de les abandonner.

L'**orthographe** ne prouve plus rien : l'IA écrit et traduit proprement. Un message sans faute n'est pas un message honnête.

Des **informations exactes sur vous** ne prouvent rien non plus. Votre nom, votre adresse, votre banque ou votre dernière commande viennent souvent d'une fuite de données. L'escroc les cite justement pour vous rassurer.

Le **fil de conversation** est le piège le plus déroutant. Un faux SMS peut s'afficher **dans la même conversation** que les vrais SMS de votre banque, car le nom d'expéditeur se falsifie et le téléphone range les messages par nom. Le **numéro affiché** lors d'un appel se falsifie aussi (cf. Ch.16).

Quant au **HTTPS**, les faux sites l'ont également. Le canal, en somme, n'est jamais une preuve de légitimité.

## 15.4 Les bons réflexes

Les réflexes tiennent en une idée : ne jamais utiliser le chemin que le message vous propose, et en choisir un autre soi-même.

1. Ne pas cliquer. Aller sur le site par un favori, l'application ou l'adresse tapée.
2. Ne pas appeler le numéro indiqué. Utiliser celui du site officiel ou du dos de la carte.
3. Ne pas répondre, même « STOP » à un message frauduleux : cela confirme que le numéro est actif.
4. **Signaler** :
    - email : signal-spam.fr ;
    - SMS et appels : transférer au **33700** ou passer par 33700.fr ;[^q15-33700]
    - site d'hameçonnage : phishing-initiative.fr.
5. Supprimer.

Signaler prend moins d'une minute et sert réellement. Les adresses et les numéros remontés sont bloqués pour les autres, parfois en quelques heures.

## 15.5 J'ai cliqué : est-ce grave ?

Cliquer sur un lien n'est pas forcément grave, et la panique fait souvent plus de dégâts que le clic. Tout dépend de ce que l'on a fait **ensuite** :

| Situation | Que faire |
|---|---|
| Cliqué, rien saisi, rien installé | Fermer la page, mettre à jour l'appareil, rester attentif |
| Saisi un mot de passe | Le changer partout où il sert, fermer les sessions, activer le MFA (Ch.41) |
| Saisi une carte bancaire | Opposition immédiate, puis surveiller le compte |
| Donné un code reçu | Appeler la banque ou le service **tout de suite** |
| Installé une application | Couper le réseau, la supprimer, changer les mots de passe depuis un autre appareil (Ch.42) |
| Collé une commande | Traiter l'ordinateur comme compromis (Ch.6.3) |

**Limite :** le phishing est de plus en plus soigné — copies parfaites, domaines visuellement presque identiques (paypa1.com), messages personnalisés. Aucun réflexe ne garantit 100 % de protection. C'est pourquoi les passkeys, le MFA et les alertes bancaires sont des filets de sécurité complémentaires : ils rattrapent l'erreur que tout le monde finit par commettre un jour.

[^q15-33700]: [33700](https://www.33700.fr/), plateforme de signalement des SMS et appels indésirables.

---

<a id="chapitre-16"></a>
