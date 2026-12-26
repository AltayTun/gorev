import redis
r=redis.Redis(
    host="localhost",
    port=6379,
    db=0
)
def store_session_with_expiry(user_id, token, ttl=3600):
    '''
    belirlenmiş bir TTL ile setex kullanarak user:{user_id}:session’ı saklar. 
    TTL vermezseniz anahtar süresiz kalabilir.
    TTL dolduğunda, Redis anahtarı otomatik olarak kaldırır ve oturumu almak imkânsız hale gelir.
    '''
    session_key = f"user:{user_id}:session"
    r.setex(session_key, ttl, token)

def get_session_with_expiry(user_id):
   
    session_key = f"user:{user_id}:session"
    token = r.get(session_key)
    return token.decode('utf-8') if token else None


store_session_with_expiry(2001, "session_token_abc", 3600)
retrieved_token = get_session_with_expiry(2001)
print(f"Retrieved token: {retrieved_token}")