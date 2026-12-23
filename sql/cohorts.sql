WITH second_table AS (
	SELECT
	order_id,
	customer_id,
	order_date,
	LEAD(order_date, 1)
	OVER (PARTITION BY customer_id
		ORDER BY order_date, order_id)
	AS second_date
	FROM orders
)
SELECT 
DISTINCT ON (customer_id)
customer_id,
order_date,
second_date
FROM second_table ORDER BY customer_id, order_date, order_id;
