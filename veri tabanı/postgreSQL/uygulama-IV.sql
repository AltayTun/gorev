/*
user ve user_settings tablosu arasındaki ilişkiyi tanımlayınız
tablo sütunları
user => id, email
user_setting => id, theme, logged
*/
/*
CREATE TABLE "user"(
	"id" SERIAL PRIMARY KEY,
	email VARCHAR(100)
);
*/
/*
CREATE TABLE user_setting (
	"id" SERIAL PRIMARY KEY,
	theme VARCHAR(10),
	"logged" BOOLEAN,
	user_id INT UNIQUE REFERENCES "user"(id)
);
*/
/*
INSERT INTO "user"(email)
VALUES
('emre@gmail.com'),
('cagatay@gmail.com');
*/
INSERT INTO user_setting(theme,"logged",user_id)
VALUES
	('dark',true,1),
	('light',false,2)