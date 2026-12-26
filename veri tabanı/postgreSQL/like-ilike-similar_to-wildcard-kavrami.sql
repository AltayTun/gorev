-- "%": 0 veya daha fazla karakteri temsil ediyor.

--LIKE "A%"=> Ahmet,A,A2,(olmaz)a

--"_": Yalnızca 1 karakteri temsil eder.
--LIKE "A_"=> Ah,AX,A2,(Olmaz)A,Atc
/*
SELECT col1,col2
FROM table_name
WHERE col_name LIKE pattern
*/

/*
SELECT *
FROM film
WHERE title LIKE 'B%M%' ;
*/
/*
SELECT *
FROM country
WHERE country LIKE 'C_%o%';
*/
-- I LIKE harflere duyarsızdır LIKE duyarlıdır
/*
SELECT *
FROM country
WHERE country ILIKE 'c_%o%';
*/
/*
SELECT *
FROM country
WHERE country NOT ILIKE 'c_%o%';
*/
/*
SELECT *
FROM country
WHERE country SIMILAR TO 'A%|D%';
*/
/*
SELECT *
FROM country
WHERE country SIMILAR TO '[A-Z,a-z]{5}';
*/
/*
SELECT *
FROM country
WHERE country SIMILAR TO '[A-Z,a-z]{5,}'; --Virgül 5 veya daha büyük demek
*/


