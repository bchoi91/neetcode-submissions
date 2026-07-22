SELECT name FROM customers c
LEFT JOIN orders o on o.customer_id = c.id
where o.customer_id IS NULL;