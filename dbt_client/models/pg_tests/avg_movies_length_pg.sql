SELECT 
    ROUND(AVG(movie_runtime), 0) AS avg_runtime, 
    COUNT(id) AS movie_count 
FROM {{ref('movie_clean_pg')}}
WHERE extract(year from release_date)::INT >= 1980 
  AND average_vote > 5 
  AND movie_budget > 1000000