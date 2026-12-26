
--employees tablosundan veri çıktısı tek bir sütun olacak şekilde last_name, first_name ve title_of_courtesy bilgilerini getiriniz.

--SELECT CONCAT(title_of_courtesy,' ', first_name, UPPER(last_name)) AS full_name FROM employees

--- customers tablosundan contact_name ve contact_title bilgilerini country "Spain" olacak ve city "Madrid" olmayacak şekilde getiriniz.
/*SELECT contact_name,contact_title
FROM customers
WHERE country='Spain' AND NOT city='Madrid'
*/

-- products tablosundan unit_price 10, 20, 40 ve units in stock bilgisi 20 ile 40 arasında olan veya reorder_level bilgisi olan verileri getiriniz.

SELECT product_name,unit_price,units_in_stock,reorder_level
FROM products
WHERE unit_price IN (10,20,40) AND units_in_stock BETWEEN 20 AND 40 OR reorder_level =0