import pymongo
import json

veri_tabani=pymongo.MongoClient("mongodb://localhost:27017/")
db=veri_tabani["database"]
collection=db["ariza_kaydi"]

with open("mongodb/json/ariza.json","r",encoding="utf-8") as f:
    veri=json.load(f)

dokumanlar=[]
for ariza in veri["ariza_kayitlari"]:
    cihaz=ariza["cihaz"]
    dokumanlar.append({
        "sube_adi":ariza["sube_adi"],
        "sube_kodu":ariza["sube_kodu"],
        "ariza_id":cihaz["ariza_id"],
        "cihaz_kodu":cihaz["cihaz_kodu"],
        "oncelik_durumu":cihaz["oncelik_durumu"],
        "ariza_durum":cihaz["ariza_durum"],
        "mudahale_adimlari":cihaz["mudahale_adimlari"],
        "aciklama":cihaz["aciklama"]
    })

collection.insert_many(dokumanlar)