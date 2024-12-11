SELECT 
    english_title, 
    popularity_score 
FROM {{ref('series_clean')}} 
WHERE end_date == 'None'
ORDER BY popularity_score DESC 
LIMIT 10
