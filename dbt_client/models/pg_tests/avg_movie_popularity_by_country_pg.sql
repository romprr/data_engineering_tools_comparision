SELECT 
    p.company_country AS country, 
    AVG(m.popularity_score) AS avg_popularity 
FROM {{ref('movie_clean_pg')}} AS m
JOIN {{ref('movie_production_linked_clean_pg')}} AS pc ON pc.movie_id = m.id
JOIN {{ref('production_clean_pg')}} as p ON p.company_id = pc.company_id
GROUP BY country 
ORDER BY avg_popularity DESC
