/*
SELECT col1,col2,...
FROM table_name
WHERE col_name BETWEEN value1 AND value2
*/

/*
SELECT *
FROM film
WHERE "length" BETWEEN 50 AND 100;

SELECT *
FROM film
WHERE "title" BETWEEN "Ali Forever" AND "Blood Argonauts";
*/

/*
SELECT *
FROM film
WHERE "length" NOT BETWEEN 50 AND 100;
*//*
SELECT *
FROM film
WHERE "rental_rate" NOT IN (4.99,0.99);

SELECT *
FROM film
WHERE "rental_rate" IN (4.99,0.99);
*/

SELECT *
FROM film
WHERE NOT "rental_rate" =4.99;


