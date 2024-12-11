SELECT
    id as movie_id,
    INITCAP(title) AS english_title,
    budget AS movie_budget,
    original_language AS movie_language,
    original_title AS original_title,
    popularity AS popularity_score,
    release_date AS release_date,
    revenue AS movie_revenue,
    status AS movie_status,
    runtime AS movie_runtime,
    vote_average AS average_vote,
    vote_count AS number_votes
FROM
    `disco-skyline-436514-j2.TMDB.movie`
WHERE
    vote_count > 0
