#Görevi:çakışma ihtimali pratikte yok denecek kadar az olan benzersiz ID'ler üretmektir
import uuid 
import redis

r=redis.Redis(
    host='localhost',
    port=6379,
    db=0
)
def store_user_session(user_id):
    session_key = f"user:{user_id}:session"
    token = str(uuid.uuid4())   
    r.set(session_key, token)  #session_key anahtarı adında tokeni redise kaydeder
    return token

def get_user_session(user_id):
    session_key = f"user:{user_id}:session"
    return r.get(session_key)

def delete_user_session(user_id):
    session_key = f"user:{user_id}:session"
    r.delete(session_key)      #Redisteki o kullanıcının kaydını siler


session_token = store_user_session(1001)
print(f"Stored session token: {session_token}")

retrieved_token = get_user_session(1001)
print(f"Retrieved session token: {retrieved_token}")

delete_user_session(1001)
print(f"Session after delete: {get_user_session(1001)}")