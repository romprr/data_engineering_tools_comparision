SELECT 
    ROUND(AVG(movie_runtime), 0) AS avg_runtime, 
    COUNT(movie_id) AS movie_count 
FROM {{ref('movie_clean')}}
WHERE substr(release_date, 1, 4)::Nullable(Int32) >= 1980 
  AND average_vote > 5 
  AND movie_budget > 1000000