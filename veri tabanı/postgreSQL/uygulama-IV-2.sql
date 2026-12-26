/*
employee ve project tablosu arasındaki ilişkiyi tanımlayınız. tablo sütunları
employee => id, name
project => id, name
*/

/*
CREATE TABLE employee (
	"id" SERIAL PRIMARY KEY,
	name VARCHAR(100)
);
*/
/*
CREATE TABLE project(
	"id" SERIAL PRIMARY KEY,
	name VARCHAR(100)
);
*/
/*
CREATE TABLE employee_project(
	employee_id INT REFERENCES employee("id"),
	project_id INT REFERENCES project("id"),
	PRIMARY KEY (employee_id,project_id)
);
*/
/*
INSERT INTO employee ("name")
VALUES
	('Emre'),
	('Çağatay');
	*/
/*	
INSERT INTO project("name")
VALUES
	('Veri tabanı'),
	('Proje birleştirme');
	*/


INSERT INTO employee_project (employee_id,project_id)
VALUES
	(1,3),
	(1,4);