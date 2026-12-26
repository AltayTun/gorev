#Pub/Sub  gerçek zamanlı iletişim için popüler bir mesajlaşma modelidir. Yayıncılar bir kanala mesaj gönderir ve o kanala abone olan herkes bu mesajları alır.
import redis
import threading
r=redis.Redis(
    host="localhost",
    port=6379,
    db=0
)


def subscriber(r, channel_name):
    '''
    pubsub = r.pubsub() bir PubSub nesnesi oluşturur. pubsub.subscribe(channel_name), Redis’e o kanaldaki mesajları PubSub nesnesine yönlendirmesini söyler. 
    pubsub.listen() gelen mesajları sunduğu sonsuz bir yineliyicidir.
    r.publish(channel_name, message) channel_namein tüm abonelerine bir mesaj gönderir.
    '''
    pubsub = r.pubsub()
    pubsub.subscribe(channel_name)
    print(f"Subscribed to {channel_name}")

   
    for message in pubsub.listen():
        if message['type'] == 'message':
            print(f"Received message: {message['data'].decode('utf-8')}")

def publisher(r, channel_name, message):
   
    r.publish(channel_name, message)


channel = "updates"


sub_thread = threading.Thread(target=subscriber, args=(r, channel))
sub_thread.start()


publisher(r, channel, "Hello from Windows!")
publisher(r, channel, "Another update!")