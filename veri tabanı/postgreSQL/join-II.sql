/*
SELECT *
FROM employee
LEFT JOIN department ON employee.department_id = department.id; --LEFT OUTER İLE LEFT ARASIDNA FARK YOK
*/
/*
SELECT *
FROM department
LEFT JOIN employee ON employee.department_id = department.id
*/
/*
SELECT *
FROM employee
LEFT JOIN department ON employee.department_id = department.id
WHERE department.id IS NULL;