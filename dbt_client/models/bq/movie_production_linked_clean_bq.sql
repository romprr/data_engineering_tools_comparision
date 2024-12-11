SELECT
    m.id AS movie_id,
    pc.id AS company_id
FROM
    `disco-skyline-436514-j2.TMDB.movie` m,
    UNNEST(m.production_companies) AS pc
WHERE
    pc.id IS NOT NULL