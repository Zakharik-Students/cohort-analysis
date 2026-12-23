CREATE TABLE IF NOT EXISTS orders (
	order_id     INT,
	customer_id  INT NOT NULL,
	order_date   DATE NOT NULL,
	PRIMARY KEY (order_id)
);

