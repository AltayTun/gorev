/*
CREATE TABLE country(
	"id" SERIAL PRIMARY KEY,
	"name" VARCHAR(100) UNIQUE
);
*/
/*
CREATE TABLE capital(
	"id" SERIAL PRIMARY KEY,
	"name" VARCHAR(100) UNIQUE,
	country_id INT UNIQUE REFERENCES country("id")
	);
*/
/*
INSERT INTO country ("name")
VALUES
	('Türkiye'),
	('France'),
	('Japan');
	*/
/*
INSERT INTO capital("name",country_id)
VALUES
	('Ankara',1),
	('Paris',2),
	('Tokyo',3);

*/

--Silme işlemi foreign keyden başlanmalı
/*
SELECT * FROM country
JOIN capital ON capital.country_id = country.id;
*/

/*
CREATE TABLE country2(
	"id" SERIAL PRIMARY KEY,
	"name" VARCHAR(100) UNIQUE
);
*/
/*
CREATE TABLE capital2(
	"id" INTEGER PRIMARY KEY REFERENCES country2(id),
	"name" VARCHAR(100) UNIQUE
);
*/
/*
INSERT INTO country2 (name)
VALUES
	('Türkiye'),
	('Fransa'),
	('Japonya');
*/
/*
INSERT INTO capital2 ("id","name")
VALUES 
	(1,'Ankara'),
	(2,'Tokyo'),
	(3,'Paris');
	*/
SELECT * FROM country
JOIN capital ON capital.id=country.id;
