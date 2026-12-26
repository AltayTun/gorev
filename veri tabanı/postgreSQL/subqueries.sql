/*
SELECT AVG(unit_price)
FROM products;
*/

/*
SELECT product_name,unit_price
FROM products
WHERE unit_price > (     		
	SELECT AVG(unit_price)
	FROM products
);
*/
/*
SELECT customer_id
FROM customers;

SELECT customers_id
FROM orders;
*/
/*
SELECT customer_id
FROM customers
WHERE customer_id NOT IN (
SELECT customer_id 
FROM orders);
*/

--1 Temmuz 1997 ile 30 Ağustos 1997 arasıdna verilen sipariş detaylarını getiriniz
/*
SELECT * FROM orders
WHERE order_date BETWEEN '1997-07-01' AND '1997-08-30';
*/
--Bu tarihler arasında verilen ürün isimlerini getiriniz
SELECT product_name
FROM products
WHERE product_id IN
		(
		SELECT DISTINCT(product_id)
		FROM order_details
		WHERE order_id IN (
		SELECT order_id FROM orders
		WHERE order_date BETWEEN '1997-07-01' AND '1997-08-30')
		);