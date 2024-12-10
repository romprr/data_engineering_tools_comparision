SELECT 
    AVG(number_of_season) AS avg_season 
FROM {{ref('series_clean_pg')}}
