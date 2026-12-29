---
title: Chapitre 8 — YARA, Suricata et détection complémentaire
source: Cyber/06 Détection & réponse/Détection & SOC/Analyste SOC.md
note: Analyste SOC
up:
- - Analyste SOC
  - ../index.md
- - 'Partie II — Détection : l''art de voir les menaces'
  - index.md
---

## 8.1 YARA pour le SOC

YARA identifie et classifie les fichiers par pattern matching. L'analyste SOC l'utilise pour scanner des fichiers suspects (soumission à une sandbox avec règles YARA), enrichir les alertes EDR (le hash de l'alerte matche-t-il une règle YARA connue ?), et dans les pipelines d'analyse automatisée. Là où une empreinte ne reconnaît qu'un fichier exact, YARA reconnaît une **famille**, même après une petite modification.

Une règle a trois parties : `meta` pour la documentation, `strings` pour ce que l'on cherche (texte, suite d'octets ou expression régulière), et `condition` pour la logique.

```yara
rule Script_Telechargement_Suspect
{
    meta:
        description = "Script qui combine telechargement et execution masquee"
        author = "SOC CyberShield"
        date = "2026-03-10"
    strings:
        $dl1 = "DownloadString" ascii wide nocase
        $dl2 = "Invoke-WebRequest" ascii wide nocase
        $ex1 = "Invoke-Expression" ascii wide nocase
        $ex2 = "-WindowStyle Hidden" ascii wide nocase
    condition:
        filesize < 1MB and any of ($dl*) and any of ($ex*)
}
```


`ascii wide` cherche le texte simple et sa version Unicode, très courante sous Windows ; l'oublier est la raison la plus fréquente d'une règle qui ne trouve rien. `filesize` évite de parcourir de gros fichiers pour rien. La condition, enfin, exige un élément de **chaque** groupe : télécharger est banal, exécuter aussi, faire les deux dans le même script l'est beaucoup moins.

Au SOC, YARA sert surtout dans trois situations :

- chercher une famille de malware sur un partage ou dans une collecte ;
- trier des fichiers sortis d'un incident ;
- vérifier une hypothèse sur tout le parc, avec l'EDR ou Velociraptor.

Avant de l'utiliser à grande échelle, une règle se teste sur un dossier d'exemples, puis sur un dossier de fichiers **sains**, comme `C:\Program Files`. Une règle qui réagit là réagira partout :

```text
yara -r regle.yar C:\Exemples
```


## 8.2 Suricata pour la détection réseau

Suricata (et Snort) applique des règles sur le trafic réseau en temps réel. Le SOC utilise les jeux de règles **Emerging Threats** (ET Open gratuit, ET Pro commercial) qui couvrent les signatures de malware réseau, les C2 connus, et les exploits. Les règles Suricata complètent Sigma (qui opère sur les logs) et YARA (qui opère sur les fichiers) en couvrant ce qui passe sur le câble.

Une règle se lit de gauche à droite :

```text
alert dns $HOME_NET any -> any any (msg:"Domaine du C2 FALCONWATCH"; dns.query; content:"update-norexia.xyz"; nocase; endswith; sid:1000001; rev:1;)
```


| Morceau | Sens |
|---|---|
| `alert` | Alerter, sans bloquer |
| `dns` | Protocole analysé |
| `$HOME_NET any -> any any` | De l'intérieur vers n'importe où |
| `dns.query; content:…` | Le domaine demandé contient ce texte |
| `sid` | Numéro unique : au-delà de 1 000 000 pour les règles locales |

Elle se teste sur une capture enregistrée, sans toucher au réseau :

```text
suricata -r capture.pcap -S local.rules -l resultat/
```


Les alertes arrivent dans `resultat/fast.log`, et le détail dans `eve.json`.

On retient facilement qui voit quoi : Sigma lit les **journaux**, YARA les **fichiers**, Suricata le **trafic**. Une même attaque peut donc être vue trois fois, et c'est une bonne nouvelle : l'attaquant doit échapper aux trois.

---
