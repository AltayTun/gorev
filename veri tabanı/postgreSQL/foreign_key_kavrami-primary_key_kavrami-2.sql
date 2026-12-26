/*
CREATE TABLE author(
	"id" SERIAL PRIMARY KEY,
	"name" VARCHAR(100) NOT NULL,
	birthdate DATE
);
*/
CREATE TABLE book2 (
	"id" SERIAL PRIMARY KEY,
	title VARCHAR(200) NOT NULL,
	author_id INT REFERENCES author(id),
	page_number INT
);