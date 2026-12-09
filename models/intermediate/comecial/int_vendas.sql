{{
    config(
        tags=['comercial']
    )
}}

WITH orders AS (
    SELECT
     EXTRACT(YEAR FROM ORDER_DATE) AS YEAR
    ,EXTRACT(MONTH FROM ORDER_DATE) AS MONTH
    ,freight AS total_frete
    FROM {{ ref('stg_orders') }}
),
vendas AS (
    SELECT
     month
    ,year
    ,SUM(total_frete) AS total_frete
    FROM orders
    GROUP BY
     month
    ,year
)
SELECT *
FROM vendas