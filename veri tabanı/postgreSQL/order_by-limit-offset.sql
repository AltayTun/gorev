--ASC artan sırada dizer (sayıda küçükten büyüğe, metinde A-Z)
--Yön yazılmazsa varsayılan olarak ASC çalışır
--DESC azalan sırada dizer (sayıda büyükten küçüğe, metinde Z-A)
/*
SELECT *
FROM film
ORDER BY "length" ASC ;
*/
/*
SELECT *
FROM film
ORDER BY title
LIMIT 10;
*/
/*
SELECT *
FROM film
ORDER BY "length" DESC
LIMIT 8;
*/

--OFFSET PAS GEÇ
/*
SELECT *
FROM film
ORDER BY "length" DESC
LIMIT 10
OFFSET 5;
*/

SELECT *
FROM film
WHERE title LIKE 'K%'
ORDER BY "length" DESC
LIMIT 1
OFFSET 2;

