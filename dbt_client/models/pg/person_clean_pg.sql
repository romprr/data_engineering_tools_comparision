SELECT
    actor_id as person_id,
    name as actor_full_name,
    birthday as actor_birthday,
    deathday as actor_deathday,
    CASE gender
        WHEN 0 THEN 'male'
        WHEN 1 THEN 'female'
        ELSE 'unknown'
    END AS person_gender,
    known_for_department as specialization,
    place_of_birth as birth_place
FROM
    listeacteur