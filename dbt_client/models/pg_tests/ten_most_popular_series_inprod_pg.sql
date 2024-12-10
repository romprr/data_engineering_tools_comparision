SELECT 
    english_title, 
    popularity_score 
FROM {{ref('series_clean_pg')}} 
WHERE end_date IS NULL
ORDER BY popularity_score DESC 
LIMIT 10
