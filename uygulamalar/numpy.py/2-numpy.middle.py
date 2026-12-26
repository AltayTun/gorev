import numpy as np
#Satır Bazlı Karşılaştırma & Koşullu Ceza/Bonus
performans=np.random.default_rng(101)
performans_matrisi=performans.integers(0,100,(4,3))
ortalama=performans_matrisi.mean(axis=1)
satir_ortalama=np.where((ortalama<60)[:, None],performans_matrisi+10,performans_matrisi-5)   #reshape(-1,1)
print(f"Ortalama:{satir_ortalama.mean()}")
print(f"Matris:{performans_matrisi}\nSatır Ortalama:{satir_ortalama}")
#Eksik/Aykırı Değer Temizleme & Kopya Koruması
guvenlik=np.random.default_rng(100)
guvenlik_matrisi=guvenlik.integers(-100,100,(3,3))
kopyalama=guvenlik_matrisi.copy()
sinir = np.clip(kopyalama, 0, 100)

print("Asıl matris:",guvenlik_matrisi)
print("Temizlenmiş matris:",sinir)
print("Baraj sayımı:",(sinir>50).sum())
#Sütun Oranları & En Kritik Satır/Sütun

#Çoklu Aralık Maskesi & Etiket Matrisi

#Reshape, Dilimleme & İstatistik Özeti