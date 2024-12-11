SELECT
    m.id AS movie_id,
    genre.id AS genre_id
FROM
    `disco-skyline-436514-j2.TMDB.movie` AS m,
    UNNEST(m.genres) AS genre