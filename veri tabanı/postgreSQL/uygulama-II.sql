-- 1)lONDON ŞEHRİNDE BULUNAN KAÇ ÇALIŞAN VARDIR?
/*
SELECT COUNT(*)
FROM employees
WHERE city='London';
*/

-- 2)bRAZİL ÜLKE BİLGİSİ İÇİN EN YÜKSEK İKİNCİ "FREIGHT" bilgisine sahip
-- sipariş detaylarını getiriniz
/*
SELECT *
FROM orders
WHERE ship_country='Brazil'
ORDER BY freight DESC
OFFSET 1
LIMIT 1;
*/

-- 3) Customers tablosunda kaç farklı country bilgisi vardır?
/*
SELECT COUNT(DISTINCT(country))
FROM customers;
*/
-- 4)Herhangi bir indirim yapılmamış, en düşük toplam fiyata sahip olan siparişin toplam fiyat 
-- bilgisini getiriniz. (order_details tablosu)
SELECT unit_price * quantity AS total_price
FROM order_details 
ORDER BY total_price ASC
LIMIT 1;