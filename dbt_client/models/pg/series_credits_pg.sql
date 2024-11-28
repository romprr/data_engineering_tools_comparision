SELECT
    a.actor_id,
    s.serie_id,
    c.character_name
FROM
    listeseriecredit AS c
JOIN
    listeserie AS s ON s.id = c.serie_id
JOIN
    listeacteur AS a ON a.id = c.actor_id
WHERE
    c.character IS NOT NULL
