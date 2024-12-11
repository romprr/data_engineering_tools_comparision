SELECT
    a.actor_id,
    s.id AS serie_id,
    c.character AS character
FROM
    listeSerieCredit AS c
JOIN
    listeSeries AS s ON s.id = c.serie_id
JOIN
    listeActeur AS a ON a.actor_id = c.actor_id
WHERE
    c.character IS NOT NULL
