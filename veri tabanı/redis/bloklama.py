#BLOP:Redis'te bir List (liste) yapısının en başındaki (sol ucundaki) elemanı alıp listeden çıkaran, ama liste o an boşsa hemen nil dönmek yerine yeni bir eleman gelene kadar bekleyen (bloklayan) komuttur.
import redis

r=redis.Redis(
    host="localhost",
    port=6379,
    db=0
)
#Liste boşsa blpop başka bir öğe itilene kadar bekler.Bir öğe alındığında listeden kaldırılır ve yazdırılrı
#Bu yaklaşım, çalışanların görevleri ortaya çıktıkça tükettiği üretici-tüketici desenleri için idealdir.
def blocking_consumer(queue_name):
   
    print(f"Waiting on queue: {queue_name}")
    while True:
        result = r.blpop(queue_name) #Kuyruğun başından eleman çeker; timeout verilmediği için kuyruk boşalınca None dönmek yerine yeni eleman gelene kadar bloklanır (bekler).
        if result:
            list_name, task_bytes = result
            task = task_bytes.decode('utf-8')
            print(f"Received task: {task}")
        else:
            print("Queue is empty or an error occurred.")
            break

def enqueue_task(queue_name, task):
    r.rpush(queue_name, task)

enqueue_task("blocking_queue", "task_block_1")
enqueue_task("blocking_queue", "task_block_2")


blocking_consumer("blocking_queue")