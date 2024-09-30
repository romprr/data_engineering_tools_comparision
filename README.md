# SAE S5 - ClickHouse

## Auteurs
- Gwendal Rodrigues
- Justin Pingard
- Gabriel Forgeois
- Romain Poirrier

## Installation
### 1. Mise en place
**Attention, le loader de l'api ne fonctionne que sur linux**
- Ajouter une clef d'api [TMDB](https://developer.themoviedb.org/reference/intro/authentication) ``API_KEY`` du fichier [env](/.env.make)
- Renommer le fichier env en ``.env``
- Installer python
- Installer les paquets nécessaires 
    ```
    pip install -r requirements.txt
    ```
- Charger le project avec
    ```
    python api-scrapper/main.py
    ```
    **Ne pas oublier de rennomer .env.make en .env et d'ajouter votre clef d'API**
- Le project vas charger sa structure, télécharger les données nécessaires et commencer à ajouter les données des films.
- Pour charger tous les films, il suffit de suivre les instructions dans [main.py](/api-scrapper/main.py)
- Quand vous relancez le fichier main, il vous sera demandé si vous voulez tout relancer, répondez "y" si vous souhaitez re télécharger le fichier des ids de TMDB, sinon répondez n'importe quoi et seules les données de l'api seront récupérées.

## Configuration de BigQuery


### 1. Prérequis
Avant de commencer, assurez-vous d'avoir :
- Un compte Google Cloud.
- Un projet Google Cloud avec BigQuery et Cloud Storage activés.
- Le SDK Google Cloud installé (`gcloud`) et configuré.
- Un environnement Python avec le module `google-cloud-bigquery` installé.

### 2. Création et Configuration du Projet Google Cloud

#### Étape 1 : Créer un projet Google Cloud
1. Accédez à [Google Cloud Console](https://console.cloud.google.com/).
2. Créez un nouveau projet ou sélectionnez un projet existant.

#### Étape 2 : Activer les APIs
Dans Google Cloud Console, activez les API suivantes :
- **BigQuery API**
- **Cloud Storage API**

Vous pouvez les activer via la ligne de commande :
```bash
gcloud services enable bigquery.googleapis.com
gcloud services enable storage.googleapis.com
```