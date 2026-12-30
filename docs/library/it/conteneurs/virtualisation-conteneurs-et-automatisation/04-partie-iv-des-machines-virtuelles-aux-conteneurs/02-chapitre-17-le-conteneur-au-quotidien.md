---
title: Chapitre 17 — Le conteneur au quotidien
source: IT/08 Conteneurs & automatisation/Virtualisation/Virtualisation, conteneurs et automatisation.md
note: Virtualisation, conteneurs et automatisation
up:
- - Virtualisation, conteneurs et automatisation
  - ../index.md
- - Partie IV — Des machines virtuelles aux conteneurs
  - index.md
---

## 17.1 Image, conteneur, registre

Trois mots suffisent pour lire l'essentiel. Une **image** est un modèle figé : l'application, ses bibliothèques et ses fichiers, empilés en couches. Un **conteneur** est une image en cours d'exécution. Un **registre** est l'entrepôt où l'on range et récupère les images.

L'image se construit à partir d'une recette, le *Dockerfile*. Voici un exemple commenté :

```dockerfile
# Étape 1 : construire, avec tous les outils nécessaires
FROM python:3.13-slim AS construction
WORKDIR /app
COPY requirements.txt .
RUN pip install --prefix=/deps -r requirements.txt

# Étape 2 : l'image livrée, sans les outils de construction
FROM python:3.13-slim
COPY --from=construction /deps /usr/local
COPY app/ /app
RUN useradd --system appli
USER appli
CMD ["python", "/app/main.py"]
```


La première étape contient les outils, la seconde seulement le résultat. L'image livrée est plus petite et offre moins de prise à un attaquant. La ligne `USER appli` évite de tourner en administrateur. Ces deux habitudes suffisent déjà à distinguer une image soignée d'une image bâclée.

## 17.2 Ce qui surprend quand on vient des VM

**On ne répare pas un conteneur, on le remplace.** S'y connecter pour modifier un fichier n'a pas de sens : la modification disparaîtra au prochain démarrage. On corrige la recette, on reconstruit et on redéploie.

**Les données vivent ailleurs.** Un conteneur supprimé emporte ce qu'il contenait. Les données durables se trouvent dans un *volume* ou une base externe, et c'est cela que l'on sauvegarde.

**Les mises à jour changent de forme.** Aucune tâche mensuelle ne corrige un conteneur en marche. Il faut reconstruire l'image à partir d'une base à jour. Une image de 2024 toujours en service contient les failles de 2024, même si l'hôte est irréprochable.

**Le nom ne suffit pas à identifier une image.** Une étiquette comme `latest` ou `3.13` peut désigner aujourd'hui autre chose qu'hier. Seule l'empreinte, ou *digest*, désigne un contenu précis.

## 17.3 Le réseau et les données d'un conteneur

Par défaut, les conteneurs d'une même machine se trouvent sur un petit réseau interne, invisible de l'extérieur. Pour rendre un service accessible, on *publie* un port : on indique que le port 8080 de l'hôte conduit au port 80 du conteneur. Entre eux, les conteneurs d'un même réseau se trouvent par leur nom.

Un piège attend ici les administrateurs Linux. Docker écrit ses propres règles de pare-feu. Un port publié peut donc être joignable depuis l'extérieur alors que l'outil habituel, comme `ufw`, semble l'interdire. On publie sur l'adresse locale de la machine quand le service ne doit servir qu'à un proxy installé à côté.

Pour les données, un **volume** est un espace géré par Docker et conservé après la suppression du conteneur. Un *montage* relie directement un dossier de l'hôte ; il est commode, mais donne au conteneur un accès réel à ce dossier. Monter la racine de l'hôte dans un conteneur revient à annuler l'isolement.

## 17.4 Les erreurs de sécurité classiques

Certaines erreurs reviennent dans presque tous les audits :

- lancer un conteneur en mode `--privileged`, ce qui supprime presque toutes les cloisons ;
- lui donner accès à la prise de commande de Docker, `docker.sock`, ce qui revient à lui confier l'hôte ;
- placer un secret dans l'image, où il demeure dans une couche même après sa suppression ;
- employer une image publique d'origine inconnue ;
- tourner en administrateur sans raison ;
- exposer l'interface de Docker sur le réseau sans authentification ;
- oublier de limiter la mémoire et le processeur.

Le cours [Docker](../../docker/index.md) apprend les commandes, et [Conteneurs — Docker & Kubernetes](../../conteneurs-docker-kubernetes/index.md) approfondit chacun de ces points.
