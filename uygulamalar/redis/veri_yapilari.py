import redis
import json
r=redis.Redis(
    host="localhost",
    port=6379,
    db=0
)
"""
r.set("ai:prompt:system:v1","kısa ve net cevap ver")
prompt=r.get("ai:prompt:system:v1")

state={
    "model":"gpt-mini",
    "step":"retrieval"
}
r.set("ai:run:101:state",json.dumps(state))
"""

#r.set("prompt","metin")
#r.get("prompt")

#r.set("anahtar","emre",ex=30)
#r.ttl("anahtar")

"""
veri={
    "ad":"emre",
    "yas":18
}
r.set("bilgi",json.dumps(veri))
veri_getir=json.loads(r.get("bilgi"))
print(veri_getir["yas"])
"""


# r.set("sayac","0")
# yeni_sayac=r.incr("sayac")
# print("2:",yeni_sayac)

#ilk = r.set("kilit_testi", "ilk_deger", nx=True)
# ikinci = r.set("kilit_testi", "ikinci_deger", nx=True)
# print("5:", ilk, ikinci, r.get("kilit_testi"))

#r.set("ai:prompt:v1", "Yedek prompt")
#prompt=r.get("ai:prompt:v2") or r.get("ai:prompt:v1")
#print("1.",prompt)

#r.get("ai:oturum","acik",ex=60)
# ilk_ttl=r.ttl("ai:oturum")
# r.set("ai:oturum","bekliyor",keepttl=True)
# son_ttl=r.ttl("ai:oturum")
# print("2:",r.get("ai:oturum"),ilk_ttl,son_ttl)

# r.set("ai:token_sayaci","0")
# yeni=r.incr("token_sayaci")
# print("250:",yeni)
"""
sonuc_yokken = r.set("ai:ayar", "yeni", xx=True)   # anahtar yoksa None
r.set("ai:ayar", "eski")
sonuc_ varken = r.set("ai:ayar", "yeni", xx=True)  # anahtar varsa True
print("3:", sonuc_yokken, sonuc_varken, r.get("ai:ayar"))"""


r.hs