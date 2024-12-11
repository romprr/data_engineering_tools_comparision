SELECT
    id AS person_id,
    name AS actor_full_name,
    birthday AS actor_birthday,
    deathday AS actor_deathday,
    CASE gender
        WHEN 1 THEN 'female'
        WHEN 2 THEN 'male'
        ELSE 'unknown'
    END AS person_gender,
    known_for_department AS specialization,
    place_of_birth AS birth_place
FROM
    `disco-skyline-436514-j2.TMDB.person`