/*
4 - En çok filme sahip olan film kategorisi içerisinde, en yüksek film_id si bilgisini 
getiriniz. (dvd_rental, film_category tablosu)
İpucu: 2 ayrı sorgu yaılacak
*/
SELECT category_id,COUNT(*)
from film_category
GROUP BY category_id
ORDER BY COUNT(*) DESC
LIMIT 1;

SELECT film_id
FROM film_category
WHERE category_id =15
ORDER BY film_id DESC
LIMIT 1;