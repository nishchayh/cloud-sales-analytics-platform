
CREATE OR REPLACE VIEW `regal-fortress-518520-i1.sales_analytics.vw_category_performance` AS SELECT
    p.category,
    COUNT(*) AS total_order_lines,
    SUM(f.sales) AS total_sales,
    SUM(f.profit) AS total_profit,
    SUM(f.quantity) AS total_quantity,
    ROUND(
        SAFE_DIVIDE(SUM(f.profit), SUM(f.sales)) * 100,
        2
    ) AS profit_margin_percentage

FROM
    `regal-fortress-518520-i1.sales_analytics.fact_sales` f

JOIN
    `regal-fortress-518520-i1.sales_analytics.dim_product` p
ON
    f.product_key = p.product_key
GROUP BY
    p.category;



CREATE OR REPLACE VIEW
`regal-fortress-518520-i1.sales_analytics.vw_monthly_sales`
AS

SELECT
    d.year,
    d.month,
    d.month_name,

    COUNT(*) AS total_order_lines,

    SUM(f.sales) AS total_sales,
    SUM(f.profit) AS total_profit,
    SUM(f.quantity) AS total_quantity,

    ROUND(
        SAFE_DIVIDE(SUM(f.profit), SUM(f.sales)) * 100,
        2
    ) AS profit_margin_percentage

FROM
    `regal-fortress-518520-i1.sales_analytics.fact_sales` f

JOIN
    `regal-fortress-518520-i1.sales_analytics.dim_date` d

ON
    f.order_date_key = d.date_key

GROUP BY
    d.year,
    d.month,
    d.month_name;




CREATE OR REPLACE VIEW
`regal-fortress-518520-i1.sales_analytics.vw_customer_performance`
AS

SELECT
    c.customer_id,
    c.customer_name,
    c.segment,

    COUNT(DISTINCT f.order_id) AS total_orders,
    COUNT(*) AS total_order_lines,

    SUM(f.sales) AS total_sales,
    SUM(f.profit) AS total_profit,
    SUM(f.quantity) AS total_quantity,

    ROUND(
        SAFE_DIVIDE(SUM(f.profit), SUM(f.sales)) * 100,
        2
    ) AS profit_margin_percentage

FROM
    `regal-fortress-518520-i1.sales_analytics.fact_sales` f

JOIN
    `regal-fortress-518520-i1.sales_analytics.dim_customer` c

ON
    f.customer_key = c.customer_key

GROUP BY
    c.customer_id,
    c.customer_name,
    c.segment;




CREATE OR REPLACE VIEW
`regal-fortress-518520-i1.sales_analytics.vw_regional_performance`
AS

SELECT
    g.country,
    g.market,
    g.region,

    COUNT(*) AS total_order_lines,

    SUM(f.sales) AS total_sales,
    SUM(f.profit) AS total_profit,
    SUM(f.quantity) AS total_quantity,

    ROUND(
        SAFE_DIVIDE(SUM(f.profit), SUM(f.sales)) * 100,
        2
    ) AS profit_margin_percentage
FROM
    `regal-fortress-518520-i1.sales_analytics.fact_sales` f

JOIN
    `regal-fortress-518520-i1.sales_analytics.dim_geography` g

ON
    f.geography_key = g.geography_key

GROUP BY
    g.country,
    g.market,
    g.region;



CREATE OR REPLACE VIEW
`regal-fortress-518520-i1.sales_analytics.vw_discount_loss_analysis`
AS
SELECT
    discount,
    ROUND(discount * 100, 0) AS discount_percentage,
    COUNT(*) AS total_order_lines,
    SUM(sales) AS total_sales,
    SUM(profit) AS total_profit,
    COUNTIF(profit < 0) AS loss_order_lines,
    ROUND(
        SAFE_DIVIDE(COUNTIF(profit < 0), COUNT(*)) * 100,
        2
    ) AS loss_rate_percentage,
    ROUND(AVG(profit), 2) AS average_profit_per_line
FROM
    `regal-fortress-518520-i1.sales_analytics.fact_sales`
GROUP BY
    discount
ORDER BY
    discount;


CREATE OR REPLACE VIEW
`regal-fortress-518520-i1.sales_analytics.vw_shipping_performance`
AS
SELECT
    s.ship_mode,
    
    COUNT(*) AS total_order_lines,
    COUNT(DISTINCT f.order_id) AS total_orders,

    SUM(f.sales) AS total_sales,
    SUM(f.profit) AS total_profit,
    SUM(f.shipping_cost) AS total_shipping_cost,

    ROUND(AVG(DATE_DIFF(
        sd.full_date,
        od.full_date,
        DAY
    )), 2) AS average_shipping_days,

    ROUND(AVG(f.profit_margin) * 100, 2)
        AS profit_margin_percentage,

    COUNTIF(
        DATE_DIFF(sd.full_date, od.full_date, DAY) <= 3
    ) AS lines_shipped_within_3_days,

    ROUND(
        SAFE_DIVIDE(
            COUNTIF(
                DATE_DIFF(sd.full_date, od.full_date, DAY) <= 3
            ),
            COUNT(*)
        ) * 100,
        2
    ) AS shipped_within_3_days_percentage

FROM
    `regal-fortress-518520-i1.sales_analytics.fact_sales` f

JOIN
    `regal-fortress-518520-i1.sales_analytics.dim_ship_mode` s
ON
    f.ship_mode_key = s.ship_mode_key

JOIN
    `regal-fortress-518520-i1.sales_analytics.dim_date` od
ON
    f.order_date_key = od.date_key

JOIN
    `regal-fortress-518520-i1.sales_analytics.dim_date` sd
ON
    f.ship_date_key = sd.date_key

GROUP BY
    s.ship_mode;


