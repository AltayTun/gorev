/*
SELECT customer_id,SUM(amount),MAX(amount)
FROM payment
GROUP BY customer_id;
*/
/*
SELECT customer_id,SUM(amount)
FROM payment
WHERE customer_id > 400
GROUP BY customer_id
ORDER BY customers_id;
*/
/*
SELECT customer_id,SUM(amount)
FROM payment
WHERE customer_id > 400
GROUP BY customer_id
ORDER BY SUM(amount)
LIMIT 5;
*/
-- AGGREGATE fonksiyonlarla işlem yapabilme
/*
SELECT customer_id,SUM(amount)
FROM payment
GROUP BY customer_id
HAVING SUM(amount) > 150
ORDER BY SUM(amount) DESC;
*/