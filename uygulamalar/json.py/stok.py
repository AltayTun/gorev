import json

with open("json.py/stok_transfer.json", encoding="utf-8") as f:
    veri = json.load(f)

with open("json.py/stok_transfer_yedek.json", "w", encoding="utf-8") as yedek:
    json.dump(veri, yedek, ensure_ascii=False,indent=4)


class transfer:
    def __init__(self, sube_kodu="", transfer_sube_kodu="", urun_kodu="", transfer_edilecek_urun_adedi=0):
        self.sube_kodu = sube_kodu
        self.transfer_sube_kodu = transfer_sube_kodu
        self.urun_kodu = urun_kodu
        self.transfer_edilecek_urun_adedi = transfer_edilecek_urun_adedi

    def transfer_girimi(self):
        self.sube_kodu = input("Lütfen gönderdiğiniz şubenin kodunu girin:").upper()
        self.transfer_sube_kodu = input("Lütfen transfer edilecek şubenin kodunu girin:").upper()
        self.urun_kodu = input("Lütfen transfer edeceğiniz ürün kodunu giriniz:").upper()
        self.transfer_edilecek_urun_adedi = int(input("Lütfen transfer edilecek ürün adedini firiniz:"))

    def json_ekleme(self, aciklama="", durum=True):
        if aciklama == "":
            aciklama = input("Açıklama giriniz:")

        veri["islem_gecmisi"].append({
            "tarih": "",
            "saat": "",
            "kaynak_sube": self.sube_kodu,
            "alici_sube": self.transfer_sube_kodu,
            "urun_kodu": self.urun_kodu,
            "adet": self.transfer_edilecek_urun_adedi,
            "yapilan_islem_durumu": durum,
            "aciklama": aciklama
        })
        with open("json.py/stok_transfer.json", "w", encoding="utf-8") as ekleme:
            json.dump(veri, ekleme, ensure_ascii=False,indent=4)

    def kontrol(self):
        if self.sube_kodu == self.transfer_sube_kodu:
            print("Transfer kodunu aynı veya hatalı girdiniz")
            self.json_ekleme("Ayni sube transferi", False)
        else:
            for sube in veri["subeler"]:
                if sube["sube_kodu"] == self.sube_kodu:
                    for urun in sube["urun_bilgisi"]:
                        if urun["urun_kodu"] == self.urun_kodu:
                            if ( self.transfer_edilecek_urun_adedi > 0 and self.transfer_edilecek_urun_adedi <= urun["stok_adet"]):
                                for hedef_sube in veri["subeler"]:
                                    if hedef_sube["sube_kodu"] == self.transfer_sube_kodu:
                                        urun["stok_adet"] -= self.transfer_edilecek_urun_adedi

                                        for hedef_urun in hedef_sube["urun_bilgisi"]:
                                            if hedef_urun["urun_kodu"] == self.urun_kodu:
                                                hedef_urun["stok_adet"] += self.transfer_edilecek_urun_adedi
                                                break
                                        else:
                                            hedef_sube["urun_bilgisi"].append({
                                                "urun_kodu": urun["urun_kodu"],
                                                "urun_adi": urun["urun_adi"],
                                                "stok_adet": self.transfer_edilecek_urun_adedi,
                                                "kritik_esik": urun["kritik_esik"]
                                            })

                                        self.json_ekleme("", True)
                                        break
                                else:
                                    print("Transfer kodunu aynı veya hatalı girdiniz")
                                    self.json_ekleme("Hedef sube bulunamadi", False)
                            else:
                                print("yetersiz adet")
                                self.json_ekleme("Yetersiz stok", False)
                            break
                    else:
                        print("Ürün kodu hatalı")
                        self.json_ekleme("Urun kodu hatali", False)
                    break
            else:
                print("Şube kodu hatalı")
                self.json_ekleme("Sube kodu hatali", False)


islem = transfer()
islem.transfer_girimi()
islem.kontrol()
