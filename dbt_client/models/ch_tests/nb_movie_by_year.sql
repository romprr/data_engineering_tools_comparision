SELECT 
    substr(release_date, 1, 4)::Int32 AS year, 
    COUNT(movie_id) AS total_movies 
FROM {{ref('movie_clean')}} 
WHERE release_date != '' 
GROUP BY year 
ORDER BY year DESC
