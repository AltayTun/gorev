/*
CREATE TABLE table_name(
	col1 datatype [constraints ],
	col2 datatype [constraints ],
)
*/
-- TEXT:Geniş karakter yazımında 
-- VARCHAR:Karakter uzunluğu
-- CHAR:Tüm satır uzunluğu
/*
CREATE TABLE book(
	"id" SERIAL PRIMARY KEY ,
	title VARCHAR(255) NOT NULL,
	author_name VARCHAR(100) NOT NULL,
	page_number INTEGER

);
*/
DROP TABLE book;