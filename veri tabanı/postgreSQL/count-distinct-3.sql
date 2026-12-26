--DISTINCT aynı olan verileri siler
/*
SELECT DISTINCT rating,rantal_rate
FROM film;
*/
/*
SELECT DISTINCT rating
FROM film;
*/
SELECT COUNT(*)
FROM (
	SELECT DISTINCT rating,replacement_cost FROM film
) AS subquerry;
