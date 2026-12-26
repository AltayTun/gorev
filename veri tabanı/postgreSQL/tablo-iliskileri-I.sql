--Department - Employee

/*
CREATE TABLE department(
	"id" SERIAL PRIMARY KEY,
	"name" VARCHAR(100) NOT NULL
);*/
/*
CREATE TABLE employee(
	"id" SERIAL PRIMARY KEY,
	"name" VARCHAR(100) NOT NULL,
	department_id INT REFERENCES department(id)
);*/
/*
INSERT INTO department ("name")
VALUES
	('Finance'),
	('Software Development'),
	('Marketing');
	*/

INSERT INTO employee ("name",department_id)
VALUES
	('John Doe',1),
	('Jane Doe',3);