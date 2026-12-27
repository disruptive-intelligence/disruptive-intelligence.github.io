---
title: Chapitre 31 — Documents sensibles et usurpation d'identité
source: Cyber/11 Concepts/Au quotidien/Cybersécurité du quotidien.md
note: Cybersécurité du quotidien
up:
- - Cybersécurité du quotidien
  - ../index.md
- - Partie VI — VIE privée, images, documents et surexposition
  - index.md
---

*Une pièce d'identité dans de mauvaises mains, c'est une usurpation qui peut durer des années.*

## 31.1 Les documents à haut risque

- **Carte d'identité, passeport, permis** : une image nette peut suffire à ouvrir un compte, prendre un crédit ou une ligne téléphonique, quand le contrôle en ligne est léger.
- **Carte Vitale** : numéro de sécurité sociale, unique et permanent.
- **Justificatif de domicile, avis d'imposition** : avec une pièce d'identité, le kit est complet.
- **RIB / IBAN** : risque limité seul, réel s'il est croisé avec votre identité (prélèvement frauduleux, faux conseiller crédible).
- **Bulletin de salaire** : revenus, employeur, numéro de sécurité sociale.
- **Contrat, ordonnance, attestation** : contexte idéal pour une arnaque sur mesure.

## 31.2 Partager moins, partager mieux

- **Quand** : seulement si c'est nécessaire (location, embauche, démarche), au bon destinataire, par un canal sûr (cf. Ch.25).
- **Le justificatif d'identité à usage unique** remplace la photocopie de la carte d'identité.
    - Il se crée gratuitement dans l'application **France Identité** (carte au format carte bancaire).
    - Il porte le **destinataire**, le **motif** et une **date de fin** : inutilisable ailleurs, vérifiable en ligne.[^q31-justif]
- **Le filigrane** : « Document remis à [destinataire] le [date] pour [motif] », en travers et sur toute l'image.
    - Service public gratuit : filigrane.beta.gouv.fr. **DossierFacile** l'ajoute aux dossiers de location.
- **Le masquage** : cacher ce qui n'est pas demandé (cf. Ch.30 pour le faire correctement).
- **Le minimum** : ne donner que la liste demandée, et refuser l'excès. Pour un logement, elle est fixée par la loi (cf. Ch.19.3).
- **Après usage** : demander la suppression, et supprimer le message envoyé.

## 31.3 Mes données ont fuité : que faire ?

*La question n'est plus de savoir si cela arrivera. En 2026, des accès frauduleux au fichier des comptes bancaires (FICOBA) ont touché environ 1,2 million de comptes, et l'incident du portail France Titres (ex-ANTS) jusqu'à 11,7 millions.*[^q31-ants]

**Le bon ordre** :

1. **Vérifier que l'alerte est vraie**, sans cliquer : site officiel de l'organisme, communiqué, presse. Les fausses alertes de fuite sont elles-mêmes des arnaques.
2. **Lister ce qui a fuité** : le risque et la réaction en dépendent (tableau ci-dessous).
3. **Se méfier pendant des mois** : les données se revendent et se croisent longtemps après.
4. **Ne pas aller « vérifier » sur un site inconnu** qui affirme détenir le fichier. La CNIL déconseille ces services.[^q31-cnil]
5. **Se méfier des offres d'aide** : des courriels proposent d'effacer vos données, en citant vos vraies informations.
6. **Garder le message** de l'organisme : il servira de preuve si une fraude survient.

**Selon la donnée exposée** :

| Donnée exposée | Le risque | L'action |
|---|---|---|
| Email, téléphone, adresse | Messages et appels très crédibles | Vigilance durable ; aucune réponse à un appel « suite à la fuite » |
| Mot de passe | Accès aux comptes | Le changer partout où il sert, activer le MFA |
| IBAN | Prélèvement frauduleux, faux conseiller | Surveiller le compte, contrôler les créanciers autorisés, liste blanche |
| Carte bancaire complète | Achats | Opposition |
| Pièce d'identité (copie) | Crédit ou compte à votre nom | Surveiller, demander conseil sur le renouvellement, garder la preuve de la fuite |
| Numéro de sécurité sociale, santé | Hameçonnage ciblé, usurpation | Contrôler les remboursements sur ameli.fr |

## 31.4 L'usurpation d'identité est avérée

1. **Déposer plainte**, avec les références de chaque fraude. L'usurpation d'identité est un délit : 1 an de prison et 15 000 € d'amende (art. 226-4-1 du Code pénal).
2. **Prévenir toutes ses banques**, et son employeur si des bulletins de salaire ont circulé.
3. **Chercher les comptes ouverts à votre nom** : fichier **FICOBA**, consultable depuis l'espace particulier d'impots.gouv.fr, rubrique « Autres services ».
4. **Chercher les incidents** à la **Banque de France** : fichiers **FCC** (chèques) et **FICP** (incidents de remboursement de crédits).[^q31-bdf]
    - Le FICP ne liste que les **incidents**, pas les crédits en cours. Un crédit frauduleux récent n'y figure donc pas encore : refaire la vérification périodiquement.
    - Si vous y êtes à tort, la Banque de France ouvre un dossier d'usurpation et contacte les banques.
5. **Contester par écrit** auprès de chaque créancier, avec la copie de la plainte.
6. **Faire renouveler la pièce compromise** : une nouvelle carte porte un nouveau numéro.
7. **Tout conserver** : chaque organisme redemandera les justificatifs.

[^q31-justif]: France Identité, [Justificatif d'identité à usage unique](https://france-identite.gouv.fr/justificatif/).
[^q31-ants]: Gouvernement, [France Titres : le point sur l'incident de sécurité](https://www.info.gouv.fr/actualite/france-titres-le-point-sur-l-incident-de-securite), 2026 ; Les clés de la banque, [Fuite de données, piratage, vol d'IBAN : que faire ?](https://www.lesclesdelabanque.com/particulier/fuite-de-donnees-vol-iban/), août 2026.
[^q31-cnil]: CNIL, [Fuite ou vol de données : que pouvez-vous faire ?](https://cnil.fr/fr/conseils-fuite-vol-donnees)
[^q31-bdf]: Banque de France, [Agir face à l'usurpation d'identité](https://www.banque-france.fr/fr/a-votre-service/particuliers/agir-usurpation-identite).

---

<a id="chapitre-32"></a>
