SELECT 
    CAST(SUBSTR(release_date, 1, 4) AS INT64) AS year, 
    COUNT(movie_id) AS total_movies 
FROM {{ref('movie_clean_bq')}} 
WHERE release_date != '' 
GROUP BY year 
ORDER BY year DESC
