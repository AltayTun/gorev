#cache:sık erişilen verileri bellekte tutarak veritabanları veya harici API’ler üzerindeki yükü azaltır.

import redis
import requests
import json
r=redis.Redis(
    host="localhost",
    port=6379,
    db=0
)
def get_user_data(user_id):
    '''
    Redis’te user_data:{user_id} olup olmadığını kontrol ediyoruz. Varsa, bu bir önbellek isabetidir ve API çağrısını atlarız. Yoksa, uzak API’dan getirir ve 60 saniyelik süreyle setex kullanarak saklarız. 
    Bu süre içinde yapılacak sonraki çağrılar önbellekten dönecek ve gecikmeyi azaltacaktır.
    '''
    cache_key = f"user_data:{user_id}"
    cached_data = r.get(cache_key)
    if cached_data:
        print("Cache hit!")
        return json.loads(cached_data)

    print("Cache miss. Fetching from API...")
    response = requests.get(f"https://api.example.com/users/{user_id}")
    user_info = response.json()

   
    r.setex(cache_key, 60, json.dumps(user_info))
    return user_info

# Usage
user = get_user_data(42)  
user_again = get_user_data(42)  