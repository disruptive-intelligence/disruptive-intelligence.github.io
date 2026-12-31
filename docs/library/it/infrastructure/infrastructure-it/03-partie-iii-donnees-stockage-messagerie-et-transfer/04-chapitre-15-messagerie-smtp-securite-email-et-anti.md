---
title: 'Chapitre 15 — Messagerie : SMTP, sécurité email et anti-phishing'
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Infrastructure IT.md
note: Infrastructure IT
up:
- - Infrastructure IT
  - ../index.md
- - Partie III — Données, stockage, messagerie et transferts
  - index.md
---

L'architecture email : **MTA** (Mail Transfer Agent — le serveur qui envoie et relaye les mails : Postfix, Exchange, Sendmail), **MDA** (Mail Delivery Agent — stocke le mail dans la boîte), **MUA** (Mail User Agent — le client : Outlook, Thunderbird, webmail). Le flux : envoi SMTP 25/587/465, réception IMAP 143/993 ou POP3 110/995.

SMTP en détail : le protocole est conversationnel (HELO/EHLO, MAIL FROM, RCPT TO, DATA). Les commandes de reconnaissance (VRFY — vérifier si un utilisateur existe, EXPN — lister les membres d'une liste — à désactiver). L'**open relay** (un serveur SMTP qui relaye les mails de n'importe qui vers n'importe qui → vecteur de spam massif — à ne jamais configurer).

La sécurité email : **SPF** (Sender Policy Framework — enregistrement TXT DNS qui liste les serveurs autorisés à envoyer des mails pour le domaine — un mail provenant d'un serveur non listé échoue la vérification SPF), **DKIM** (DomainKeys Identified Mail — signature cryptographique du mail par le serveur d'envoi — le destinataire vérifie la signature avec la clé publique dans le DNS), **DMARC** (Domain-based Message Authentication, Reporting and Conformance — politique qui dit quoi faire d'un message qui n'a réussi ni SPF ni DKIM **pour le domaine affiché dans le champ From** : none, quarantine ou reject ; un seul des deux suffit donc, à condition que son domaine corresponde[^dmarc]). Les trois sont complémentaires et indispensables : SPF seul ne suffit pas (contournable), DKIM seul ne suffit pas (pas de politique de rejet), DMARC orchestre les deux et fournit du reporting.

L'anti-phishing du point de vue infrastructure : **email gateway** (filtrage entrant — analyse des URLs, sandboxing des pièces jointes, réécriture des liens), les **headers email** comme artefacts d'investigation (Received — trace le chemin du mail serveur par serveur, X-Originating-IP, Authentication-Results — résultat SPF/DKIM/DMARC, Return-Path vs From — la différence trahit le spoofing).

## Pourquoi SPF et DKIM ne suffisent pas

Un courriel possède deux expéditeurs. Le premier sert aux serveurs, un peu comme l'adresse au dos de l'enveloppe. Le second est celui que vous lisez à l'écran. SPF vérifie le premier. Un fraudeur peut donc utiliser son propre domaine, parfaitement en règle avec SPF, sur l'enveloppe, et afficher le nom de votre directeur dans le message.

DMARC ferme cet écart en exigeant que le domaine vérifié corresponde à celui que le lecteur voit. Le message est accepté si SPF **ou** DKIM réussit avec cette correspondance.[^dmarc] Ce « ou » a une raison pratique : un message transféré automatiquement change de serveur, donc SPF échoue, mais la signature DKIM survit en général. Certaines listes de diffusion modifient le message et cassent aussi la signature, ce qui explique une partie des échecs légitimes.

La norme a été réécrite en mai 2026 dans la RFC 9989, qui remplace celle de 2015.[^dmarc] Les principes restent les mêmes et les enregistrements existants continuent de servir.

## Passer au refus sans perdre de courrier

Publier directement une politique de refus bloquerait des messages légitimes que tout le monde a oubliés : l'outil de paie, la plateforme d'enquêtes, l'imprimante qui envoie ses numérisations. On commence donc par observer, avec une politique `none` et une adresse qui reçoit les rapports :

```text
_dmarc.exemple.fr.  TXT  "v=DMARC1; p=none; rua=mailto:rapports-dmarc@exemple.fr"
```


Ces rapports montrent qui envoie du courrier au nom du domaine. On règle chaque service légitime, on passe en `quarantine`, puis en `reject`. Beaucoup d'organisations restent bloquées à la première étape pendant des années : elles ont publié un enregistrement, coché une case, et n'empêchent rien. Pensez aussi aux domaines que vous possédez sans envoyer de courrier. Ils peuvent passer au refus dès aujourd'hui.

## Ce que ces contrôles ne voient pas

Un message envoyé depuis la vraie boîte piratée d'un fournisseur réussit tous les contrôles, puisqu'il est authentique. Un domaine qui ressemble au vôtre à une lettre près peut lui aussi avoir un DMARC impeccable. L'authentification dit d'où vient le message, pas s'il est honnête.

Pour une demande de changement de RIB, la bonne protection se trouve donc hors de la messagerie : un appel à un numéro déjà connu, et deux personnes pour valider. La technique réduit le nombre de faux messages ; la procédure arrête celui qui passe.

[^dmarc]: IETF, [RFC 9989, DMARC](https://www.rfc-editor.org/rfc/rfc9989.html), mai 2026.

---
