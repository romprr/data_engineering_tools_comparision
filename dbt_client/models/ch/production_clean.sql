SELECT
    id as company_id,
    name as comapny_name,
    CASE
        WHEN description = '' THEN NULL
        ELSE description
    END AS company_description,
    CASE
        WHEN headquarters = '' THEN NULL
        ELSE headquarters
    END AS company_headquarters,
    origin_country as company_country
FROM
    listeProdCompany
