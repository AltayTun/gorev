--SELECT first_name,last_name FROM actor;

--SELECT first_name || ' ' || last_name AS full_name FROM actor;
--SELECT CONCAT(first_name,'',last_name) AS full_name FROM actor;

--SELECT UPPER(first_name) AS upper_name FROM actor;
--SELECT LOWER(first_name) AS lower_name FROM actor;

SELECT title from film;
--SELECT UPPER(SUBSTRING(title,1,5)) AS short_title FROM film;

SELECT LENGTH(title) AS title_len FROM film;