SELECT
    a.actor_id,
    s.movie_id,
    c.character_name
FROM
    listefilmcredit AS c
JOIN
    listefilms AS s ON s.id = c.movie_id
JOIN
    listeacteur AS a ON a.id = c.actor_id
WHERE
    c.character IS NOT NULL