SELECT 
    p.actor_full_name, 
    COUNT(cr.actor_id) as total_appearance
FROM {{ref('person_clean_pg')}} as p
JOIN {{ref('movie_credits_clean_pg')}} as cr ON cr.actor_id = p.person_id
GROUP BY p.actor_full_name
ORDER BY total_appearance DESC 
LIMIT 10
