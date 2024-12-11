SELECT 
    ROUND(AVG(movie_runtime), 0) AS avg_runtime, 
    COUNT(movie_id) AS movie_count 
FROM {{ref('movie_clean_bq')}}
WHERE SAFE_CAST(SUBSTR(release_date, 1, 4) AS INT64) >= 1980 
  AND average_vote > 5 
  AND movie_budget > 1000000