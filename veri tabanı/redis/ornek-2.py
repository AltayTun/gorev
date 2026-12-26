import redis

r=redis.Redis(
    host="localhost",
    port=6379,
    db=0
)

def enqueue_task(queue_name,task):
    r.rpush(queue_name,task)

def dequeue_task(queue_name):
    task= r.lpop(queue_name)
    return task.decode('utf-8') if task else None #redisten gelen byte verisini metne çevirir kuyruk boşsa doğrudan None döner
enqueue_task("my_queue", "send_email")
enqueue_task("my_queue", "generate_report")

while True:
    task = dequeue_task("my_queue")
    if not task:
        print("No more tasks in queue.")
        break
    print(f"Processing task: {task}")