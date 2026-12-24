---
title: Annexe 5 — Architectures de référence par profil
source: Cyber/01 CTI & renseignement/OPSEC/OPSEC & privacy.md
note: OPSEC & privacy
up:
- - OPSEC & privacy
  - ../index.md
- - Annexes
  - index.md
---

*(récapitulatif synthétique)*

> Renvoi détaillé : Chapitre 38. Cette annexe en propose la forme synthétique tabulaire.

|Profil                            |Mobile                                 |Laptop                              |Stack messageries         |Email                            |VPN                     |OS sensible             |MFA                            |Spécificités                               |
|----------------------------------|---------------------------------------|------------------------------------|--------------------------|---------------------------------|------------------------|------------------------|-------------------------------|-------------------------------------------|
|**Particulier grand public durci**|iPhone + ADP, ou Android + Protection avancée|macOS ou Win11 Pro + FDE            |Signal + WhatsApp E2EE    |Proton Mail + alias              |Mullvad ponctuel        |–                       |YubiKey                        |Routines mensuelles                        |
|**Journaliste freelance**         |Pixel + GrapheneOS dédié + iPhone perso|MacBook Pro + PC enquête (Tails, Qubes)|SimpleX (sources) + Signal|Proton + alias + PGP             |Mullvad permanent       |Tails + Qubes possible  |YubiKey x2                     |Page contact confidentiel publique         |
|**Activiste manifestation**       |Pixel dédié, à jour, GrapheneOS        |Laptop classique perso (non emporté)|Signal + Briar            |Standard                         |Mullvad mobile          |–                       |TOTP                           |Appareil éteint, papier d’urgence, pièce d’identité|
|**Dirigeant PME tech**            |iPhone Lockdown + GrapheneOS voyage    |MacBook + burner voyage             |Signal + iMessage CKV     |Pro corporate + perso Proton     |Mullvad                 |–                       |YubiKey x2 + 1Password Business|Procédure anti-BEC, formation équipe       |
|**Opposant politique exil**       |GrapheneOS strict                      |Qubes OS                            |Signal + SimpleX          |Proton via Tor                   |Mullvad + Tor           |Qubes + Whonix          |YubiKey                        |Contact ONG déjà établi, documentation publique|
|**RSSI ONG terrain**              |iPhone ou Pixel selon contexte         |Qubes OS sur laptops équipe         |Signal + Wire             |Proton Drive Business ou Tresorit|Mullvad ou IVPN business|Qubes standardisé       |Clés matérielles équipe        |Formation continue, audits annuels         |
|**Victime ex-partenaire abusif**  |Téléphone neuf, nouveau compte, sans restauration|Laptop neuf si possible             |Signal                    |Email neuf E2EE                  |Mullvad                 |–                       |YubiKey                        |Plan de sécurité d’abord (3919), preuves conservées|
|**HVT extrême**                   |GrapheneOS + reboot 2x/jour            |Qubes OS + air-gap                  |SimpleX + Signal          |Proton via Tor permanent         |Tor + VPN obfusqué      |Qubes + Whonix + air-gap|YubiKey                        |Relevés analysés par un tiers, équipe juridique|

-----
