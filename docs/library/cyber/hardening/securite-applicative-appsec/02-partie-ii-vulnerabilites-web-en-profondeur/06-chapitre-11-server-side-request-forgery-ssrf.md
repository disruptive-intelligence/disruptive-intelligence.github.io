---
title: Chapitre 11 — Server-Side Request Forgery (SSRF)
source: Cyber/05 Hardening/Applications/Sécurité applicative (AppSec).md
note: Sécurité applicative (AppSec)
up:
- - Sécurité applicative (AppSec)
  - ../index.md
- - Partie II — Vulnérabilités web en profondeur
  - index.md
---

Le mécanisme : l'attaquant fait envoyer des requêtes par le serveur vers des destinations non prévues — réseau interne, cloud metadata, services internes. L'**impact cloud** : accès au metadata endpoint AWS `169.254.169.254` → credentials IAM temporaires → compromission du compte cloud (le scénario Capital One 2019). Les techniques de bypass : encodage IP (décimal `2130706433` = 127.0.0.1, hexadécimal `0x7f000001`, IPv6 `::1`), DNS rebinding (le domaine résout vers l'IP interne après la validation), redirections (l'URL passe la validation mais redirige vers une cible interne).

Les défenses : allowlist de destinations autorisées (la seule protection fiable — si l'application doit accéder à un service externe, lister explicitement les URLs autorisées), blocage des IP internes et metadata (169.254.0.0/16, 10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16), résolution DNS contrôlée (vérifier toutes les adresses obtenues, puis se connecter exactement à l'adresse vérifiée ; une seconde résolution au moment de la connexion laisserait passer le DNS rebinding), segmentation réseau (le service qui fait des requêtes sortantes n'a pas accès au réseau interne), et IMDSv2 sur AWS (nécessite un token pour accéder au metadata endpoint — bloque les SSRF simples).

## Une vérification utile, avec sa limite

Cette fonction refuse les adresses locales ou réservées. Elle vérifie **toutes** les réponses du DNS, car un nom peut donner plusieurs adresses :

```python
import ipaddress
import socket
from urllib.parse import urlsplit

def adresses_publiques(url, resoudre=socket.getaddrinfo):
    p = urlsplit(url)
    if p.scheme != "https" or not p.hostname or p.username:
        raise ValueError("URL refusée")
    infos = resoudre(p.hostname, p.port or 443, type=socket.SOCK_STREAM)
    adresses = {ipaddress.ip_address(info[4][0]) for info in infos}
    if not adresses or any(not a.is_global or a.is_multicast for a in adresses):
        raise ValueError("Adresse refusée")
    return adresses
```


La fonction seule ne bloque pas toute SSRF. Si une bibliothèque HTTP refait ensuite la recherche DNS, elle peut obtenir une autre réponse. Le programme doit se connecter à l'adresse vérifiée, contrôler chaque redirection et garder le nom correct pour TLS. C'est délicat à écrire. Pour un service important, un proxy de sortie géré à part est souvent plus sûr.

## Se demander d'abord si l'URL est nécessaire

SecureHealth voulait choisir un modèle de rapport. Elle a laissé l'utilisateur fournir une adresse complète, alors que trois modèles suffisaient. La meilleure correction remplace l'URL par `ordonnance`, `resume` ou `facture`. Il ne reste plus d'adresse à filtrer.

Quand une fonction doit réellement aller sur Internet, limitez aussi la taille, la durée et le type de réponse. Donnez au serveur un compte cloud qui ne peut presque rien faire. Dans le cas où la première barrière échoue, l'attaquant récupère alors une clé très limitée au lieu du compte entier.

> **🎯 SecureHealth — SSRF :** un nouveau microservice de génération de rapports PDF accepte une URL template. L'attaquant envoie `http://169.254.169.254/latest/meta-data/iam/security-credentials/` → récupère les credentials IAM. Correction : allowlist de templates internes + blocage des IP privées + migration vers IMDSv2.

---
