SELECT
    a.actor_id,
    s.serie_id,
    c.character_name
FROM
    listeSerieCredit AS c
JOIN
    listeSerie AS s ON s.id = c.serie_id
JOIN
    listeActeur AS a ON a.id = c.actor_id
WHERE
    c.character IS NOT NULL
