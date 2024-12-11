SELECT 
    g.genre_name AS genre_name, 
    COUNT(m.movie_id) AS movie_count 
FROM {{ref('movie_clean_bq')}} AS m
JOIN {{ref('movie_genres_linked_clean_bq')}} AS gl ON gl.movie_id = m.movie_id 
JOIN {{ref('movie_genres_clean_bq')}} as g ON g.id = gl.genre_id
GROUP BY genre_name 
ORDER BY movie_count DESC
