SELECT
    movie_id,
    initCap(title) as english_title,
    budget as movie_budget,
    original_language as movie_language,
    original_title as original_title,
    popularity as popularity_score,
    release_date as release_date,
    revenue as movie_revenue,
    status as movie_status,
    runtime as movie_runtime,
    vote_average as average_vote,
    vote_count as number_votes
FROM
    listeFilms
WHERE
    vote_count > 0