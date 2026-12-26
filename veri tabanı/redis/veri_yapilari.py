import redis

r=redis.Redis(
    host='localhost',
    port=6379,
    db=0
)
#STRİNG
# "mykey" anahtarı altında "hello from Windows" string’ini depolar.
r.set("mykey","hello from windows")

#mykey’de depolanan değeri getirir.Redis bayt döndürür, bu yüzden insan tarafından okunabilir çıktı için kod çözeriz.
value=r.get("mykey")
print(value)

#Byttan stringe dönüştürür 
print(value.decode())
#---------------------------------------------------
#LIST
#task_queue adlı listenin sol tarafına task1 i ekler
r.lpush("task_queue","task1") 

#task_queue adlı listenin sağ tarafına task2 ve 3 ekler
r.rpush("task_queue", "task2") 
r.rpush("task_queue", "task3")

#Listenin sol tarafından ilkini siler
task = r.lpop("task_queue")
print(task)   

#Listenin sağ tarafından ilkini siler
task = r.rpop("task_queue")
print(task) 
#---------------------------------------------------
#HASH
#user:1001 anahtarındaki hash içinde name alanını Alice değerine ayarlar
r.hset("user:1001", "name", "Alice")
r.hset("user:1001", "email", "alice@example.com")

email = r.hget("user:1001", "email") #email alanını getirir
print(email.decode('utf-8')) 

r.hdel("user:1001", "email") #email alanını siler
#---------------------------------------------------
#KUMELER (SADD) -Benzersiz küme
#tags:python adlı bir set oluşturur ve içine redis , windows , backend ekler
r.sadd("tags:python", "redis", "windows", "backend")

#tags:python kümesindeki tüm elemanları Redis'ten çekip Python'da bir set nesnesi olarak tags değişkenine atar.
tags = r.smembers("tags:python")
print(tags)  
#---------------------------------------------------

#SIRALI KUMELER(ZADD) -Derecelendirme işemleri
#Redis'te leaderboard adlı bir Sorted Set oluşturur ve elemanları sayısal puanlarıyla kaydeder.
#Her üye benzersizdir; aynı oyuncuyu farklı puanla tekrar eklersen puanı güncellenir.
r.zadd("leaderboard", {"player1": 10, "player2": 20})


#"leaderboard" kümesindeki elemanları küçükten büyüğe (0 ilk eleman, -1 son eleman = tümü) sıralı olarak çeker.
#withscores=True sayesinde yalnızca oyuncu adlarını değil, (üye, puan) ikililerini içeren bir liste döner.
leaders = r.zrange("leaderboard", 0, -1, withscores=True)
print(leaders)