# SAE S5 - ClickHouse

## Auteurs
- Gwendal Rodrigues
- Justin Pingard
- Gabriel Forgeois
- Romain Poirrier

## Installation
### 1. Mise en place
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

## TODO
- Enregistrement des données dans les fichiers json du project
- Chargement automatique de tous les films