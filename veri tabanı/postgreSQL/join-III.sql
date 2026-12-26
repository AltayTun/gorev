/*
SELECT employee.name, department.name
FROM department
RIGHT JOIN employee ON employee.department_id = department.id;
*/
/*
SELECT employee.name, department.name
FROM employee
LEFT JOIN department ON employee.department_id = department.id;
*/
/*
SELECT employee.name, department.name
FROM department
RIGHT JOIN employee ON employee.department_id = department.id
WHERE department.id IS NULL;
*/
/*
SELECT employee.name, department.name
FROM department
FULL JOIN employee ON employee.department_id = department.id
*/
SELECT employee.name, department.name
FROM department
CROSS JOIN employee;