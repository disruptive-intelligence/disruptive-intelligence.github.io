---
title: Cas D — Particulier face à un ex-conjoint abusif
source: Cyber/01 CTI & renseignement/OPSEC/OPSEC & privacy.md
note: OPSEC & privacy
up:
- - OPSEC & privacy
  - index.md
---

## D.1 Contexte

Catherine, 39 ans, se sépare de son conjoint Marc après 8 ans de relation marquée par violences psychologiques et économiques croissantes. Marc, ingénieur informatique de formation, a eu accès à tous les comptes et appareils du couple pendant la relation. Il a installé des outils de tracking sur ses appareils (Catherine suspecte mais ne l’a pas vérifié), connaît les mots de passe de la plupart des comptes, est ajouté comme contact de récupération sur plusieurs services, a accès au compte iCloud familial. Catherine quitte le domicile conjugal pour s’installer dans un studio. Elle craint :

- Que Marc accède à ses communications et localisation.
- Que Marc utilise leurs comptes joint contre elle dans la procédure judiciaire en cours.
- Que Marc l’agresse physiquement (un incident a déjà eu lieu, plainte déposée).
- Que Marc fasse pression sur leurs enfants (garde partagée en cours d’attribution).

Adversaires plausibles :

- **Marc lui-même** : capacité technique réelle, motivation très forte, accès historique considérable.
- **Cercle social et familial de Marc** : capacité variable, motivation modérée.
- **Plateformes et services** : non hostiles mais procédures de récupération exploitables par Marc.

Hors périmètre :

- Disparition complète (Catherine doit rester atteignable juridiquement, dans l’intérêt des enfants).
- Anonymat sur les comptes nominatifs (bancaires, administratifs).

**Particularité éditoriale** : ce profil est sous-traité dans la majorité des cours cyber, qui se focalisent sur l’étatique. Pour une fraction non négligeable de la population — femmes essentiellement — c’est *le* threat model réel.

> 🟥 **Avant toute mesure technique, la sécurité physique.** Le moment de la séparation est le plus dangereux. Retirer un logiciel espion, changer un mot de passe ou couper un partage de position **prévient** l’agresseur. On ne fait rien de cela avant d’être en lieu sûr, avec un plan préparé avec une association.
>
> - **3919** : écoute, anonyme et gratuite, jour et nuit. L’appel n’apparaît pas sur les factures, mais il **reste dans l’historique du téléphone** : appeler depuis un autre appareil.
> - **17** ou **112** en urgence ; **114** par SMS si parler est dangereux.
> - Se renseigner depuis un appareil que l’autre n’a jamais eu entre les mains (amie, travail, bibliothèque).

## D.2 Procédure d’urgence (J0-J7)

**Jour 0 (jour de la séparation effective)** :

- Catherine a préparé son départ avec une association, **depuis le téléphone d’une amie** : papiers, ordonnances, un peu d’argent sur un compte à son seul nom dans une **autre** banque.
- **L’ancien téléphone ne va pas au nouveau logement.** Suivi ou non, il en donnerait l’adresse. Éteint après le départ, il est confié à son avocate, avec son chargeur.
- **La voiture non plus**, avant d’avoir été contrôlée : traqueur caché, application du constructeur encore reliée au compte de Marc. Elle se gare ailleurs les premiers jours.
- Téléphone **neuf**, ouvert à son nom chez un autre opérateur, avec un **nouveau** compte Apple ou Google. **Aucune restauration** de l’ancienne sauvegarde. Seule l’association, l’avocate et une amie ont le numéro.

**Jour 1** :

- Examen de l’ancien téléphone, éteint et hors du logement. Pas par un proche bricoleur, qui pourrait abîmer la preuve : par une association spécialisée (Echap, Centre Hubertine Auclert orientent), un commissaire de justice ou les enquêteurs. Résultat : une application d’espionnage déguisée en « Calculatrice » et un profil de gestion installé par Marc.
- **Rien n’est effacé ni désinstallé** : c’est une preuve. Photos de l’écran, date, constat.
- Plainte complémentaire. Textes utiles : atteinte à la vie privée, y compris la **géolocalisation sans accord** (art. 226-1), secret des correspondances (art. 226-15), accès frauduleux à un système (art. 323-1). Les deux premiers sont punis plus sévèrement quand l’auteur est le conjoint ou l’ex-conjoint.
- Avec l’avocate : demande d’**ordonnance de protection** au juge aux affaires familiales, avec autorisation de dissimuler sa nouvelle adresse. Le procureur peut aussi attribuer un Téléphone Grave Danger.

**Jour 2-3** :

- **Comptes repris depuis le nouveau téléphone**, l’e-mail d’abord, puis tout ce qui en dépend. Quand un compte est trop mêlé à Marc, en créer un neuf :
    - Apple ID Catherine : sortie du Partage familial. L’outil **Contrôle de sécurité** (Réglages > Confidentialité et sécurité) coupe en une fois les partages, les appareils et les accès d’applications.
    - Compte Google.
    - Compte Microsoft.
    - Comptes bancaires (et procédure spécifique avec la banque pour bloquer Marc de l’accès en ligne sur comptes joints).
    - Messageries : Signal, WhatsApp réinstallés sur nouveau téléphone, anciennes sessions et **ordinateurs reliés** supprimés.
    - Réseaux sociaux : changement de mots de passe, retrait de Marc des contacts (Facebook, Instagram, LinkedIn).
    - Impôts, Ameli, CAF, Doctolib, école des enfants, énergie, livraison : tous peuvent afficher la nouvelle adresse ou un rendez-vous.
    - Email principal (Gmail Catherine) : mot de passe, MFA, contacts de récupération vérifiés (retrait de Marc s’il était listé), questions de récupération mises à jour.
- **Contacts de récupération audités** : Apple Account Recovery Contacts (retrait de Marc s’il l’avait été), Google (idem).
- **Numéro de récupération** : remplacement par le nouveau numéro.
- **Comptes joints non clos immédiatement** (procédure légale en cours pour le partage), mais surveillés activement et logs préservés.

**Jour 4-5** :

- **Réseau social** : Facebook → profil verrouillé, audit des amis (suppression du cercle de Marc), publications passées masquées. Avant de bloquer Marc ou d’effacer : **copie des messages et publications** qui le mettent en cause.
- **Localisation** : audit Find My iPhone et services Google (retrait du partage de localisation avec Marc s’il existait). Catherine a constaté qu’elle partageait sa localisation avec Marc sur Google Maps : retiré.
- **Traqueurs** : elle fait chercher dans la voiture, les sacs, la poussette, les affaires et les **jouets** des enfants. Le téléphone neuf signale les AirTags et traqueurs compatibles qui se déplacent avec elle, parfois après plusieurs heures ; un traqueur GPS à carte SIM, lui, ne sera pas détecté. Un AirTag est trouvé dans la voiture. Elle le photographie en place, note le numéro de série et le fait constater : la police peut demander à Apple à quel compte il est rattaché.
- **Appareils des enfants** : tablette, montre, console et comptes familiaux donnent l’adresse et parfois le son. Les vérifier à chaque retour de garde.

**Jour 6-7** :

- Achat d’un PC neuf si ressources le permettent (laptop d’entrée de gamme, chiffrement activé immédiatement, comptes neufs).
- Configuration d’un gestionnaire de mots de passe (Bitwarden gratuit) avec mots de passe nouveaux et uniques pour tous les comptes.
- Configuration de MFA matériel ou TOTP partout où possible (YubiKey si Catherine peut investir, sinon une application de codes sur le téléphone neuf). Les questions secrètes reçoivent des réponses **fausses** : Marc connaît les vraies.

## D.3 Mois 1-3 : stabilisation

**Audit physique du studio** :

- Vérification absence de caméras cachées : inspection visuelle des objets branchés, des détecteurs de fumée et des multiprises, puis liste des appareils du Wi-Fi. Les détecteurs bon marché rassurent à tort. Aucune trouvée.
- Vérification absence d’écoute (microphones discrets) : tout objet offert par Marc ou venu de l’ancien logement est écarté.
- Serrure changée (responsabilité du bailleur, demandée explicitement).

**Audit numérique continu** :

- Connexions inhabituelles sur comptes ? Catherine surveille hebdomadaire les sessions actives.
- Alertes de tentative de connexion ? Activées sur tous les comptes principaux.
- Recherche régulière de son nom, de son numéro et de son adresse ; opposition à la publication sur les listes électorales consultables et les annuaires.

**Communications avec les enfants** :

- Les enfants utilisent leurs propres téléphones. Catherine part du principe que Marc peut lire leurs messages. Elle n’y parle ni de la procédure, ni de l’adresse, ni de l’emploi du temps.
- **Avec Marc : un seul canal, écrit**, limité aux enfants, sans effacement automatique. Tout est conservé pour l’avocate, y compris les messages glissés dans le libellé de virements.
- En garde partagée, Catherine n’écrit pas aux enfants sur des sujets sensibles via canaux que Marc pourrait surveiller.

**Soutien externe** :

- Association locale (CIDFF, réseau Solidarité Femmes, France Victimes au 116 006) pour soutien juridique et psychologique.
- Avocate spécialisée violences conjugales.
- Psychologue spécialisée trauma post-séparation.
- Réseau de soutien (deux amies, une sœur) — un seul cercle de confiance restreint, choisi soigneusement (les autres « amis » communs avec Marc ne sont pas mis dans le secret).
- Ressources : Coalition Against Stalkerware (international), Echap et Centre Hubertine Auclert (en français).

## D.4 Incident à M+4 — tentative d’accès au compte Gmail

Catherine reçoit une notification : « Une tentative de connexion à votre compte Google a été refusée. Emplacement : [ville de Marc]. Heure : 22h17 ». Plus tard, deuxième notification similaire. Marc tente d’accéder. La MFA matérielle (YubiKey configurée) bloque.

Réponse :

- Catherine vérifie qu’aucune session n’est active.
- Changement préventif du mot de passe.
- Documentation de l’incident : capture des notifications, ajout au dossier juridique.
- Signalement à l’avocate qui transmet à l’instruction.

## D.5 Incident à M+8 — tentative de doxxing

Marc, dans le contexte de la procédure de divorce conflictuel et de garde, publie sur un blog familial accessible au cercle élargi des informations privées de Catherine : sa nouvelle adresse, son nom d’employeur, des éléments de sa vie privée. Tentative manifeste d’intimidation.

Réponse :

- Capture immédiate (preuve), avec l’adresse de la page et la date ; constat par commissaire de justice si possible.
- Signalement à la plateforme.
- Dépôt de plainte additionnelle (divulgation d’informations exposant à un risque, art. 223-1-1 ; harcèlement par ex-conjoint, art. 222-33-2-1). Si une ordonnance de protection interdit le contact ou protège l’adresse, sa violation est un délit à part.
- Demande de retrait à l’hébergeur, puis référé s’il ne répond pas. L’adresse étant connue, **réévaluation immédiate de la sécurité physique** avec l’association et l’avocate.
- Communication contrôlée avec l’employeur (Catherine prévient son N+1 de la situation pour qu’il sache à quoi s’attendre, sans détails).

Effet : le blog est retiré sous 72h après signalement à l’hébergeur. La plainte avance, le dossier de violences conjugales se renforce.

## D.6 Mois 12+ : nouvelle normalité

Un an après la séparation, Catherine a :

- Une stack cyber complètement renouvelée, indépendante de Marc.
- Une procédure judiciaire qui avance (Marc condamné pour les violences initiales, garde partagée modifiée en sa défaveur).
- Une posture de monitoring qui devient routine sans plus être anxiogène.
- Un soutien externe pérenne.

Elle peut commencer à relâcher progressivement la vigilance (sans baisser la garde sur l’hygiène cyber de base), à reconstruire sa vie sociale et professionnelle.

## D.7 Leçons

1. **L’adversaire de proximité est sous-évalué**. Marc avait des capacités modérées techniquement mais une connaissance préalable totale qui compensait largement.
1. **La rupture cyber doit accompagner la rupture sentimentale**. Sans cela, l’ex-conjoint conserve un accès massif. Mais dans le bon ordre : d’abord être en sécurité, ensuite couper les accès.
1. **La détection de stalkerware** doit être une étape précoce, faite sans alerter ni effacer. Coalition Against Stalkerware fournit ressources et outils.
1. **Les preuves comptent** : ne pas effacer trop vite les éléments compromis qui constituent des preuves utiles à la procédure pénale.
1. **Le soutien collectif** : associations, avocate, psychologue, réseau de proches choisis. Ne pas s’isoler. La défense individuelle pure ne suffit pas.
1. **Patience et durée** : la stabilisation prend des mois, pas des semaines. La posture doit être soutenable sur la durée.

-----
