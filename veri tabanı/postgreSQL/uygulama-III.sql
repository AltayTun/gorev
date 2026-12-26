/*
1 - Her ülkeye kaç sipariş gönderilmiştir? (orders table)

SELECT ship_country, COUNT(*)
FROM orders
GROUP BY ship_country;
*/

/*
2 - Ürün sayısı en yüksek kategori ve ürün sayısını 
gösteriniz. (products table)

SELECT category_id,COUNT(*)
FROM products
GROUP BY category_id
ORDER BY COUNT(*) DESC
LIMIT 1;
*/
/*
3 - Hangi supplier en yüksek toplam unit_price
değerine sahiptir. (products table)

SELECT supplier_id , SUM(unit_price)
FROM products
GROUP BY supplier_id
ORDER BY SUM(unit_price) DESC
LIMIT 1;
*/

