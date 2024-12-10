SELECT 
    extract(year from release_date)::INT AS year, 
    COUNT(id) AS total_movies 
FROM {{ref('movie_clean_pg')}} 
WHERE release_date IS NOT NULL 
GROUP BY year 
ORDER BY year DESC
