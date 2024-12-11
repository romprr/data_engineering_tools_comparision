SELECT
    c.id AS movie_id,
    cast_member.id AS actor_id,
    cast_member.character AS character
FROM
    `disco-skyline-436514-j2.TMDB.credits_movie` c,
    UNNEST(c.cast) AS cast_member
WHERE
    cast_member.character IS NOT NULL
