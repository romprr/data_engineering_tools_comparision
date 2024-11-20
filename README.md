# SAE S5 - ClickHouse

## Auteurs
- Gwendal Rodrigues
- Justin Pingard
- Gabriel Forgeois
- Romain Poirrier

## Installation
### 1. Mise en place
**⚠️Attention, le loader de l'api ne fonctionne que sur linux⚠️**
- Ajouter une clef d'api [TMDB](https://developer.themoviedb.org/reference/intro/authentication) ``API_KEY`` du fichier [env](/.env.make)
- Renommer le fichier env en ``.env``
- Installer python
- Créer un environnement python
    ```
    python -m venv env
    ```
- Se connecter à l'environnement
    ```
    source env/bin/activate
    ```
- Installer les paquets nécessaires 
    ```
    pip install -r requirements.txt
    ```
- Charger le project avec la commande
    ```
    python api-loader-v2/main.py
    ```
    **Ne pas oublier de rennomer .env.make en .env et d'ajouter votre clef d'API**  
    **⚠️Le fichier [main.py](/api-loader-v2/main.py) est composé de commentaire afin d'expliquer les paramètres, également il faudras rajouter plusieurs lignes selon les informations à charger, de base seules les séries seront chargées depuis l'API⚠️**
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

#### Étape 2 : Téléverser sur Google Cloud Storage

Afin de gagner du temps d'exécution, nous utilisons Google Cloud Storage. Il faut d'abord créer un bucket:

Étapes pour créer un bucket :
- Accédez à la [Google Cloud Console](https://console.cloud.google.com/storage).
- Cliquez sur Créer un bucket.
- Donnez un nom unique à votre 
bucket (il doit être globalement unique).
- Choisissez une région de stockage (par exemple europe-west3).
- Sélectionnez les options de contrôle de l'accès et de la gestion du cycle de vie si nécessaire (vous pouvez commencer avec les options par défaut).
- Cliquez sur Créer.

#### Étape 3 : Authentification (facultatif)

Cette étape est nécessaire seulement si vous voulez importer des données de façon automatisé ou par ligne de commande.

Installez [Google Cloud CLI](https://cloud.google.com/sdk/docs/install?hl=fr) et assurez-vous que vous êtes connecté avec les bonnes autorisations :

```
gcloud auth login
gcloud auth application-default login
```

##### Compte de service
Vous devrez également configurer un compte de service pour BigQuery si vous exécutez des scripts automatisés :

- Allez dans IAM & Admin > Comptes de service sur Google Cloud Console.
- Créez un compte de service avec le rôle BigQuery Admin et Storage Admin.
- Téléchargez la clé JSON du compte de service.
- Exportez cette clé pour l'utiliser dans vos scripts :


### Etape 4 : Créer un Dataset et une Table dans BigQuery
Vous pouvez créer un dataset et une table dans BigQuery via l'interface Google Cloud ou en utilisant la commande suivante :
```
# Créer un dataset
bq mk --dataset your_project:your_dataset

# Créer une table
bq mk --table your_project:your_dataset.your_table
```

Une fois le bucket crée, vous pouvez importer les fichiers au format CSV obtenu par le scrapper API dans le fichier [data](/data).

Ceci est aussi possible en ligne de commande ou via [ici](/bigquery/save_gsc.py) mais vous devez activer les APIs