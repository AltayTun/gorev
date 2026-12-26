import json
import pymongo

veri_tabani=pymongo.MongoClient("mongodb://localhost")
db=veri_tabani["database"]



def kayit_korumasi():
    arizalar=db["ariza"]
    ariza=input("Arıza kodunu gir/Bilmiyorsanız qye bas:").upper()

    if ariza=="Q":
        cihaz_kodu=input("Cihaz kodunu gir:").upper()
        cihaz_bulundu=list(arizalar.find({"cihaz_kodu":cihaz_kodu}))
        if cihaz_bulundu:
            print("Cihaz bulundu")
        else:
            print("Cihaz bulunamadı")
    else:
        ariza_bulundu=list(arizalar .find({"ariza_id":ariza}))
        if ariza_bulundu:
            print("Arıza bulundu")
        else:
            print("Arıza bulunamadı")


def parca_dus():
    parca=db["parca_hareketleri"]
    kayit_korumasi()
    
