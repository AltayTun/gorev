/*
SELECT *
FROM urunler
ORDER BY fiyat DESC;
*/
/*
SELECT *
FROM urunler
ORDER BY fiyat DESC
OFFSET 3
LIMIT 5;*/
/*
SELECT kategori, AVG(kategori), MAX(fiyat
FROM urunler
GROUP BY kategori;
*/
/*
SELECT musteri_id,SUM(tutar)
FROM siparisler
GROUP BY musteri_id
HAVING SUM(tutar)>5000;
*/
SELECT urun_id,COUNT(*)
FROM siparisler
WHERE durum=true 
GROUP BY urun_id
HAVING COUNT(*) >= 2;
