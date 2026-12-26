/*
SELECT *
FROM film
WHERE rental_rate IN (0.99,2.99) AND "length"(100,130) AND rating='PG'
*/

/*
SELECT *
FROM film
WHERE NOT rental_rate IN (0.99,2.99) AND "length"(100,130) AND rating='PG'
*/
/*
SELECT *
FROM film
WHERE rental_duration=7 OR "length" =50;
*/

--rating G veya R ve rental_duration 3 
/*
SELECT *
FROM film
WHERE (rating='G' OR rating='R') AND rental_duration=3;
*/

SELECT *
FROM actor
WHERE (first_name="Penelope" AND last_name="Guiness") OR (first_name="Nick" AND last_name="Stallone")											;