/*
CREATE TABLE student (
	"id" SERIAL PRIMARY KEY,
	"name" VARCHAR(100) UNIQUE
);
*/
/*
CREATE TABLE course(
	"id" SERIAL PRIMARY KEY,
	"name" VARCHAR(100) UNIQUE
);*/
/*
CREATE TABLE student_course(
	student_id INT REFERENCES student("id"),
	course_id INT REFERENCES course("id"),
	PRIMARY KEY(student_id,course_id)
);*/
/*
INSERT INTO student("name")
VALUES
	('Ahmet'),
	('Arin'),
	('Alis');
	*/
/*
INSERT INTO course("name")
VALUES
	('Matematik'),
	('Fizik'),
	('Kimya');
	*/

/*
INSERT INTO student_course(student_id,course_id)
VALUES
	(1,2),
	(2,2),
	(1,1),
	(3,3);
	*/


SELECT
      student.id,
      student.name,
      course.id,
      course.name
FROM
      student
JOIN
      student_course ON student.id = student_course.student_id
JOIN
      course ON student_course.course_id = course.id;

	