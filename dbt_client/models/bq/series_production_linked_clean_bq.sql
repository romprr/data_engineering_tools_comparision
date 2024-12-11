SELECT
    s.id AS serie_id,
    c.id AS company_id
FROM
    `disco-skyline-436514-j2.TMDB.tv_series` s,
    UNNEST(s.production_companies) AS c
WHERE
    c.id IS NOT NULL