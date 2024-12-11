SELECT
    id AS company_id,
    name AS company_name,
    CASE
        WHEN description = '' THEN NULL
        ELSE description
    END AS company_description,
    CASE
        WHEN headquarters = '' THEN NULL
        ELSE headquarters
    END AS company_headquarters,
    origin_country AS company_country
FROM
    `disco-skyline-436514-j2.TMDB.production_company`