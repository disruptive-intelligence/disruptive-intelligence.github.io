---
title: Chapitre 4 — Sécurité du Wi-Fi et des accès distants
source: IT/06 Infrastructure & architecture/Infrastructure & SI/Infrastructure IT.md
note: Infrastructure IT
up:
- - Infrastructure IT
  - ../index.md
- - Partie I — Réseau, protocoles et services fondamentaux
  - index.md
---

**Wi-Fi :** WPA2-Personal (clé partagée — acceptable pour le domicile, pas pour l'entreprise), WPA2-Enterprise (802.1X/RADIUS — chaque utilisateur s'authentifie avec ses credentials AD, le seul mode acceptable en entreprise), WPA3 (SAE — résistant au brute force offline, adoption en cours). Les attaques (rogue AP — faux point d'accès, evil twin — copie du SSID légitime pour capturer les credentials). La segmentation du Wi-Fi guest (réseau isolé sans accès au LAN, uniquement Internet).

**Accès distants :** le VPN (split tunneling — seul le trafic vers l'entreprise passe par le VPN vs full tunneling — tout le trafic passe par le VPN, plus sécurisé ; MFA obligatoire sur le VPN ; le VPN comme surface d'attaque APT majeure — Ivanti, Fortinet, Pulse Secure exploités systématiquement — cf. cours APT Ch.3). Le RDP (Remote Desktop Protocol — port 3389, risques : BlueKeep CVE-2019-0708, brute force, exposition directe sur Internet = compromission quasi certaine ; bonnes pratiques : NLA — Network Level Authentication, restriction des sources, accès via bastion uniquement, jamais directement exposé). Le SSH (clés vs mots de passe — les clés sont plus sécurisées, PasswordAuthentication no dans sshd_config ; port non standard pour réduire le bruit ; fail2ban pour bloquer le brute force).

## Le Wi-Fi d'entreprise, au-delà du mot de passe

Avec une clé partagée, tout le monde possède le même secret. Quand une personne quitte l'entreprise, il faudrait changer la clé partout, donc personne ne le fait. L'authentification individuelle règle ce problème, mais un détail décide de sa solidité. Si le poste envoie un identifiant et un mot de passe sans vérifier le certificat du serveur, un faux point d'accès placé sur le parking peut récupérer de quoi attaquer ce mot de passe.

La forme la plus solide, EAP-TLS, donne un certificat à chaque appareil. Il n'y a plus de mot de passe à voler, et un appareil perdu se révoque seul. Elle demande une PKI bien tenue et un moyen de distribuer les certificats, ce qui explique qu'on la rencontre moins souvent. À défaut, on impose au moins, par la configuration des postes, la vérification du nom et de l'autorité du serveur, sans laisser l'utilisateur accepter une exception.

WPA3 apporte de vrais progrès, surtout pour les réseaux à clé partagée. Son déploiement passe souvent par un mode de transition où les anciens appareils continuent en WPA2. Dans un entrepôt, ce sont les lecteurs de codes-barres et les imprimantes d'étiquettes qui décident du calendrier, bien plus que les ordinateurs portables.

## L'équipement d'accès distant est lui-même exposé

Le VPN protège l'accès des employés, mais il est par nature visible de tout Internet. Quand une faille touche ce boîtier, l'attaquant n'a pas besoin de mot de passe, et la double authentification ne l'arrête pas, puisqu'il passe avant elle. Il arrive ensuite directement à l'intérieur, sur une machine où l'on n'installe généralement aucun outil de détection.

Cela change la façon de s'en occuper. L'équipement passe en tête des mises à jour, avec une procédure qui permet d'agir le jour même. Son interface d'administration n'est jamais ouverte sur Internet. Ses journaux partent vers l'extérieur, car ceux qui restent sur le boîtier peuvent être effacés. Enfin, après une faille déjà exploitée, la mise à jour ne suffit pas : elle ferme la porte sans dire si quelqu'un est entré. Il faut chercher des traces, renouveler les secrets stockés et couper les sessions ouvertes.

## Donner accès à une application plutôt qu'au réseau

Les 150 transporteurs de CargoPlex ont besoin d'une seule chose : déclarer leurs livraisons. Leur donner un VPN revient à leur ouvrir le bâtiment entier pour qu'ils déposent un pli à l'accueil. Un portail web, publié derrière une authentification forte, répond au besoin sans leur donner de place sur le réseau. Si l'un d'eux est piraté, l'attaquant obtient un compte sur un portail et non un point de départ vers l'ERP.

---
