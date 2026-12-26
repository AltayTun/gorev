#lock:aynı anda çalışan birden fazla süreç veya worker'ın aynı kaynağa aynı anda müdahale etmesini engellemek için kullanılan geçici bir kilittir

'''
Kilidi al (SET + NX + EX): Anahtar yoksa oluştur ve mutlaka bir süre (TTL) ver.
Böylece kilidi alan süreç çökerse kilit sonsuza kadar kilitli kalmaz.
'''

import time
import redis
from redis.exceptions import LockError

r=redis.Redis(
    host="localhost",
    port=6379,
    db=0
)

def process_critical_section():
    '''
    timeout=10 ile bir kilit oluşturuyoruz; kilit manuel olarak serbest bırakılmazsa Redis,
    belirsiz süreli bloklanmayı (deadlock) önlemek için 10 saniye sonra otomatik olarak kaldırır. lock.acquire(blocking=True, blocking_timeout=5) kilidi edinmeyi 5 saniyeye kadar dener, sonra vazgeçer.
    İş bitince lock.release(), kaynağı diğer süreçlere açar.
    '''
    lock = r.lock("resource_lock", timeout=10)
    try:
        
        acquired = lock.acquire(blocking=True, blocking_timeout=5)
        if acquired:
            print("Lock acquired; performing critical operation...")
            time.sleep(3) 
        else:
            print("Failed to acquire lock within 5 seconds.")
    except LockError:
        print("A LockError occurred, possibly releasing already released lock.")
    finally:
        
        lock.release()
        print("Lock released.")


process_critical_section()