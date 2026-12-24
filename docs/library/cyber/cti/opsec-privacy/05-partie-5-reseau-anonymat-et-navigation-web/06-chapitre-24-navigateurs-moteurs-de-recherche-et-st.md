---
title: Chapitre 24 — Navigateurs, moteurs de recherche et stratégies anti-fingerprint
source: Cyber/01 CTI & renseignement/OPSEC/OPSEC & privacy.md
note: OPSEC & privacy
up:
- - OPSEC & privacy
  - ../index.md
- - Partie 5 — Réseau, anonymat et navigation web
  - index.md
---

## 24.1 Le navigateur : ton plus gros vecteur

Le navigateur exécute du code (JavaScript) reçu de tiers, dispose d’accès à ton réseau, à ton stockage local, à ton fingerprint. C’est *l’application la plus dangereuse* sur ton appareil, et celle que tu utilises le plus. Son choix et sa configuration sont disproportionnellement importants.

## 24.2 Tor Browser

**Modèle** : Firefox modifié pour anonymat maximal, intégré à Tor. Configuration standard : pas de plugins, JavaScript désactivable par niveau de sécurité (Normal, Plus sûr, Le plus sûr), taille de fenêtre arrondie, empreinte uniformisée.

**Règle absolue** : **ne pas modifier Tor Browser**. Chaque modification te rend unique parmi les utilisateurs Tor, donc identifiable. Pas d’extensions ajoutées, pas de redimensionnement de fenêtre (Tor Browser ajoute des marges, le *letterboxing*), pas de changement de fuseau.

- **Seule exception** : le niveau de sécurité, prévu pour être changé. Le changer, puis **redémarrer** le navigateur pour qu’il s’applique partout.
- **« Nouvelle identité »** ferme les onglets, efface la session et change de circuits. **« Nouveau circuit pour ce site »** ne change que le chemin : le site te reconnaît toujours.

![Alerte de Tor Browser : un site tente de lire une image canvas pour identifier l’ordinateur](../../../../assets/opsec-privacy-tor-browser-canvas.webp)

*Tor Browser (ancienne version) bloque une prise d’empreinte : le site voulait identifier l’ordinateur par une image *canvas*. Image : Anne Onimous, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Typical_Tor_Browser_notification_of_a_canvas_read_attempt.png), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr).*

**Usage** : navigation anonyme ponctuelle, accès aux services onion, accès à des sites depuis des comptes anonymes.

## 24.3 Mullvad Browser

Lancé en 2023 par Mullvad et Tor Project en partenariat. **C’est Tor Browser, sans Tor**. Même hardening anti-fingerprint, mais le trafic passe par où tu veux (VPN, ou rien).

**Pour qui** : utilisateurs qui veulent l’anti-fingerprinting du Tor Browser sans la latence Tor, et qui l’utilisent **avec un VPN**. Sans VPN, ton adresse IP te désigne aussi bien qu’une empreinte.

**Recommandation forte** : Mullvad Browser pour navigation privée quotidienne, Tor Browser pour anonymat.

## 24.4 Brave

Brave est un fork Chromium avec protections natives : bloqueur de trackers, anti-fingerprinting, mode Tor intégré (limité, à ne pas confondre avec Tor Browser).

**Avantages** : compatibilité Chromium (sites qui marchent partout), protections par défaut décentes, alternative Chrome pour qui ne peut pas Firefox.

**Limites** :

- Brave Rewards / Brave Search / Brave Ads : Brave a un modèle économique qui inclut sa propre régie publicitaire. Désactivable, mais à savoir.
- Modifications opaques par moments (en 2020, ajout discret de codes d’affiliation dans des adresses de plateformes crypto, retiré après la polémique).
- Mode Tor intégré : utilise le réseau Tor mais sans le hardening de Tor Browser. À ne pas utiliser comme substitut.

## 24.5 Firefox + arkenfox / LibreWolf

**Firefox** standard : bon, surtout en activant Enhanced Tracking Protection (Strict), bloquant les cookies tiers, désactivant la télémétrie.

**arkenfox/user.js** : ensemble de configurations Firefox durcies, maintenu par la communauté. Pour profils techniques. À chaque version de Firefox, le fichier doit être mis à jour.

**LibreWolf** : fork Firefox avec hardening arkenfox par défaut, télémétrie supprimée. Plus simple si tu veux du Firefox durci sans toucher à user.js, mais les correctifs de sécurité arrivent avec un léger décalage.

**Limite** : Firefox + arkenfox ne donne pas le même « blend in » que Mullvad Browser ; tu restes individuellement identifiable. Bon pour bloquer, pas pour anonymiser.

## 24.6 Safari, Vanadium

- **Safari** (sur iPhone, dans l’UE comme ailleurs, presque tous les navigateurs utilisent son moteur) : intégration Apple, antitracking ITP correct, fingerprint relativement uniforme (du fait du peu de variation hardware iOS). Pas le plus configurable, mais pas le pire.
- **Vanadium** : navigateur intégré à GrapheneOS, basé sur Chromium avec hardening additionnel. Le meilleur choix de sécurité sur Android. Il ne cherche pas à te fondre dans une masse.

## 24.6 bis Navigateurs « avec IA »

Des navigateurs à assistant intégré (ChatGPT Atlas, Comet, Gemini dans Chrome, Copilot dans Edge) lisent la page affichée et peuvent agir à ta place. Deux risques nouveaux :

- **Le contenu de la page part chez le fournisseur**, y compris celui d’une messagerie web, d’un intranet ou d’un document privé.
- **Injection de consignes** : une page piégée contient des instructions que l’assistant exécute avec **tes** sessions ouvertes. Aucun éditeur ne sait l’empêcher totalement.

Règle : jamais dans le navigateur où tu es connecté à ta messagerie, ta banque ou tes sources. Désactiver l’assistant là où il est imposé, ou réserver un profil sans aucun compte.

## 24.7 Multi-navigateurs par usage

La pratique gagnante : **plusieurs navigateurs pour des usages distincts**.

- **Quotidien (banking, mail, services connectés)** : Brave ou Firefox.
- **Recherche/exploration** : Mullvad Browser, déconnecté.
- **Anonymat** : Tor Browser.
- **Travail sensible** : navigateur dans un environnement isolé (qube Qubes, Tails).

## 24.8 Extensions : minimum utile

La règle est contre-intuitive : **moins tu installes d’extensions, mieux c’est**. Chaque extension :

- Te rend plus identifiable (signature unique).
- Est un vecteur potentiel de compromission (extension vendue, mise à jour malveillante).
- Augmente la surface d’attaque.
- **Peut lire tout ce que tu lis** : la permission « lire et modifier les données de tous les sites » couvre ta messagerie. Des extensions populaires et honnêtes ont été rachetées ou piratées, puis mises à jour avec un code voleur de sessions.

Le minimum viable :

- **uBlock Origin** : bloqueur de trackers et publicités, la référence (version complète sur Firefox et Brave, version *Lite* sur Chrome et Edge). À ne pas remplacer par AdBlock Plus (modèle « acceptable ads »).

Le reste est optionnel : NoScript pour contrôle granulaire JavaScript (mais lourd), HTTPS Everywhere (devenu inutile, HTTPS par défaut), Privacy Badger (utile en complément, parfois redondant avec uBlock).

Une extension de protection peut bloquer certains trackers, mais elle devient elle-même un signal de fingerprinting si elle modifie le comportement du navigateur d’une manière rare. L’objectif n’est donc pas d’empiler les extensions, mais d’utiliser un profil cohérent et commun à d’autres utilisateurs.

## 24.9 Profils, containers, sessions séparées

Firefox supporte des **Multi-Account Containers** : onglets séparés avec cookies isolés. Tu peux avoir un onglet « personnel » et un onglet « travail » qui se croient sur des navigateurs différents. Très utile pour ne pas connecter accidentellement tes comptes.

Sur tous les navigateurs : utiliser plusieurs profils utilisateur (Chrome, Brave, Firefox supportent) pour des compartiments différents.

## 24.10 Moteurs de recherche

- **Google Search** : profil publicitaire massif. À réserver aux recherches non sensibles : même déconnecté, tes requêtes se relient par l’adresse IP et les cookies.
- **DuckDuckGo** : ne tracke pas par défaut. Bing en arrière-plan pour résultats. En 2022, son navigateur mobile laissait passer certains traqueurs de Microsoft pour raison contractuelle ; corrigé depuis.
- **Brave Search** : propre index, modèle publicitaire séparé.
- **Startpage** : résultats de Google sans transmettre ton adresse IP. Société néerlandaise, dont l’américain System1, une entreprise de publicité, détient une part majoritaire.
- **SearXNG** : méta-moteur open source, agrège plusieurs moteurs. À auto-héberger ou utiliser sur instance de confiance.
- **Kagi** : payant, sans publicité. Modèle qui change l’incitatif : Kagi te facture, donc n’a pas besoin de vendre tes données. Recommandé pour qui peut payer.

Aucun moteur n’est parfait. Le choix dépend du compromis confidentialité/qualité/coût.

## 24.11 Comptes connectés : perte d’anonymat instantanée

Tant que tu es connecté à un compte (Google, Facebook, Microsoft) dans un navigateur, *toute l’activité de ce navigateur* est rattachable à ce compte. Pas seulement les actions sur le site du compte. Ses pixels et boutons, présents sur des millions d’autres sites, croisent ta navigation avec ton identité.

**Conséquence** : *ne pas* utiliser le navigateur où tu es connecté à ton Google personnel pour activité sensible. Multi-navigateurs ou containers.

**Le vol de session, l’attaque qui contourne le MFA.** Un logiciel voleur de données (*infostealer*) copie les cookies du navigateur ; l’attaquant est alors connecté **sans mot de passe ni second facteur**. Parades :

- se déconnecter des comptes critiques au lieu de fermer l’onglet, et vérifier les sessions actives ;
- ne pas installer de logiciel craqué ni coller de commande « pour prouver que tu es humain » (*ClickFix*, Ch 33) ;
- après infection : révoquer **toutes** les sessions, puis changer les mots de passe, **depuis un autre appareil** ;
- Chrome lie désormais certaines sessions au TPM de la machine (*DBSC*, sous Windows depuis avril 2026), mais seulement sur les sites qui l’ont adopté.

## 24.12 *Fil rouge* — Léa adopte Mullvad Browser

Léa configure son environnement de navigation :

- **MacBook Pro pro** : Firefox pour usage rédaction, Brave pour navigation rapide, Mullvad Browser pour recherche enquête.
- **Profil enquête sur GrapheneOS** : Vanadium pour mobile, Tor Browser disponible pour cas anonymes.
- **Pour les sessions Tails** : Tor Browser par défaut, jamais modifié.

Test post-config : AmIUnique et browserleaks sur chaque navigateur. Résultats : Mullvad Browser et Tor Browser donnent la même empreinte que les autres utilisateurs du même système, Firefox + uBlock est intermédiaire, Brave change une partie de son empreinte à chaque session. Le verdict « unique » de ces sites est à relativiser : leur public n’est pas représentatif.

-----
