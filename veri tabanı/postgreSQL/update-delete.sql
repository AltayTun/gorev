/*
UPDATE table_name 
SET col1=val1,col2=val2
WHERE condition
*/
/*
UPDATE employee
SET salary= 10000
WHERE name ='Alice'
*/
/*
UPDATE employee
SET salary= 8000
WHERE salary < 8000;
*/
/*
UPDATE employee
SET salary= 0;
*/
/*
UPDATE employee
SET salary= age;
*/
/*
UPDATE employee
SET salary= salary*1000;
*/
/*
UPDATE employee
SET salary= 25000
WHERE salary > 25000
RETURNING *;
*/
/*
UPDATE employee
SET salary= 25000
WHERE salary > 25000
RETURNING "name";
*/
/*
UPDATE employee
SET salary= 20000
WHERE salary > 20000
RETURNING "name";
*/
/*
DELETE FROM table_name
WHERE condition
*/
/*
DELETE FROM employee
WHERE id=2
*/
DELETE FROM employee
WHERE age>25
RETURNING *;