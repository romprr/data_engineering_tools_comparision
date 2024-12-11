SELECT
    a.actor_id,
    s.id AS serie_id,
    c.character AS character_name
FROM
    listeseriecredit AS c
JOIN
    listeseries AS s ON s.id = c.serie_id
JOIN
    listeacteur AS a ON a.actor_id = c.actor_id
WHERE
    c.character IS NOT NULL
