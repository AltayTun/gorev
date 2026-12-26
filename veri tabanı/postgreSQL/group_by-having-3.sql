--Aggregate fonksiyonları gruplama yarar
/*
SELECT rating, COUNT(*)
FROM film
GROUP BY rating;
*//*
SELECT rental_rate COUNT(*)
FROM film
GROUP BY rental_rate;*/

SELECT rating,AVG("length")
FROM film
GROUP BY rating
HAVING AVG("length") > 115;
