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