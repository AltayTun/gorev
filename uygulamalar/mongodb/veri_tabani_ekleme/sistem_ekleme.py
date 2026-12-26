import pymongo
import json

veri=pymongo.MongoClient("mongodb://localhost:27017/")
db=veri["database"]
collection=db["sistem"]

with open("mongodb/json/sistem.json","r",encoding="utf-8") as f:
    dosya=json.load(f)

dokumanlar=[]
for sube in dosya["subeler"]:
    for cihaz in sube["cihazlar"]:
        dokumanlar.append({
            "sube_adi": sube["sube_adi"],
            "sube_kodu": sube["sube_kodu"],
            "cihaz_kodu": cihaz["cihaz_kodu"],
            "cihaz_adi": cihaz["cihaz_adi"],
            "model_garanti_durumu": cihaz["model_garanti_durumu"],
            "mevcut_durum": cihaz["mevcut_durum"],
        })
collection.insert_many(dokumanlar)