#Redis, time-to-live (TTL) desteğine sahiptir. Bu, oturumlar veya kısa ömürlü önbellekler gibi geçici veriler için gereklidir.
import redis
r=redis.Redis(
    host="localhost",
    port=6379,
    db=0
)

# 30 saniyelik bir TTL ayarlar. 30 saniye sonra temp_key otomatik olarak silinir. 
r.set("temp_key", "some value")
r.expire("temp_key", 30)
#anahtar ve son kullanımı aynı anda ayarlayan kısayoldur.
r.setex("temp_key2", 60, "another value")