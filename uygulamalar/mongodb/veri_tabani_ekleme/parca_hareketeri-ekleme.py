import json
import pymongo

veri_tabani=pymongo.MongoClient("mongodb://localhost:27017/")

db=veri_tabani["database"]
collection=db["parca_hareketleri"]

with open("mongodb/json/parca_hareketleri.json","r",encoding="utf-8") as f:
    bilgi=json.load(f)

dokumanlar=[]
for parca in bilgi["parca_hareketleri"]:
    dokumanlar.append({
        "ariza_id":parca["ariza_id"],
        "kullanilan_parca_kodu":parca["kullanilan_parca_kodu"],
        "dusulen_adet":parca["dusulen_adet"],
        "aciklama":parca["aciklama"]
    })

collection.insert_many(dokumanlar)