SELECT 
    g.genre_name AS genre_name, 
    COUNT(m.id) AS movie_count 
FROM {{ref('movie_clean_pg')}} AS m
JOIN {{ref('movie_genres_linked_clean_pg')}} AS gl ON gl.movie_id = m.id 
JOIN {{ref('movie_genres_clean_pg')}} as g ON g.id = gl.genre_id
GROUP BY genre_name 
ORDER BY movie_count DESC
