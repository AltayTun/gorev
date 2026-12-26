/*
SELECT * 
FROM employee
INNER JOIN department ON employee.department_id=department.id;
*/
/*
INSERT INTO department (name, city) VALUES
('Customer Support','İstanbul');
*/
/*
SELECT employee.name AS employee_name , department.name AS department_name ,city
FROM employee
INNER JOIN department ON employee.department_id=department.id;
*//*
SELECT department.name,SUM(employee.salary)
FROM department
INNER JOIN employee ON employee.department_id=department.id
GROUP BY department.name;*/

