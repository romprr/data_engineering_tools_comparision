SELECT
    id as serie_id,
    name as english_title,
    created_by[1] AS original_creator,
    first_air_date as start_date,
    last_air_date as end_date,
    number_of_season,
    original_language,
    original_name as original_title,
    popularity as popularity_score,
    vote_average as average_vote,
    vote_count as number_of_votes
FROM
    listeSeries
WHERE
    number_of_season > 0
