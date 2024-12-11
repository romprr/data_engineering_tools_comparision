SELECT
    s.id AS serie_id,
    g.id AS genre_id
FROM
    `disco-skyline-436514-j2.TMDB.tv_series` s,
    UNNEST(s.genres) AS g
WHERE
    g.id IS NOT NULL
