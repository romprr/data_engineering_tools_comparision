SELECT
    id AS serie_id,
    name AS english_title,
    (SELECT creator.name FROM UNNEST(created_by) AS creator LIMIT 1) AS original_creator,
    first_air_date AS start_date,
    last_air_date AS end_date,
    number_of_seasons AS number_of_season,
    original_language,
    original_name AS original_title,
    popularity AS popularity_score,
    vote_average AS average_vote,
    vote_count AS number_of_votes
FROM
    `disco-skyline-436514-j2.TMDB.tv_series`
WHERE
    number_of_seasons > 0