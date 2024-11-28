SELECT
    a.actor_id AS actor_id,
    s.movie_id AS movie_id,
    c.character AS character_name
FROM
    listeFilmCredit c
JOIN
    listeFilms s ON s.movie_id = c.movie_id
JOIN
    listeActeur a ON a.actor_id = c.actor_id
WHERE
    c.character IS NOT NULL