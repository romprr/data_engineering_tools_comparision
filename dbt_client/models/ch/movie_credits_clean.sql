SELECT
    a.actor_id,
    s.movie_id,
    c.character_name
FROM
    listeFilmCredit AS c
JOIN
    listeFilms AS s ON s.id = c.movie_id
JOIN
    listeActeur AS a ON a.id = c.actor_id
WHERE
    c.character IS NOT NULL