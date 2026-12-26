/*
SELECT *
FROM urunler
WHERE aktif=true AND fiyat BETWEEN 200 and 1000;
*/

/*
SELECT *
FROM siparisler
WHERE (durum=false) OR (tutar=0)
*/
/*
SELECT *
FROM urunler
WHERE ad ILIKE '%pro%'*/
/*
SELECT *
FROM musteriler
WHERE sehir LIKE 'A%'AND soyad LIKE '-----'
*/

SELECT *
FROM siparisler
WHERE tarih IS NOT NULL AND tutar=0