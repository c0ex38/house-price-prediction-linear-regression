"""
Veri Oluşturma
Eğitim için sentetik ev fiyat verisi oluşturur
"""

import numpy as np
import pandas as pd

# Rastgele sayı üreteci için seed değeri
# Aynı seed ile her seferinde aynı veri seti oluşturulur (reproducibility)
np.random.seed(42)

# Ev büyüklüklerini oluştur
# 50-200 m² arasında rastgele 100 ev büyüklüğü üret
house_sizes = np.random.uniform(50, 200, 100)

# Fiyatları oluştur
# Gerçek ilişki: Fiyat = 5000 * m² + 100000 + gürültü
# - 5000: Her m² için fiyat artışı (eğim)
# - 100000: Temel fiyat (kesim noktası)
# - np.random.normal(0, 10000, 100): Rastgele gürültü (ortalama 0, standart sapma 10000)
#   Bu gürültü gerçek dünya verilerindeki rastgelelikleri simüle eder
prices = 5000 * house_sizes + 100000 + np.random.normal(0, 10000, 100)

# DataFrame oluştur
# İki sütunlu bir tablo: house_size ve price
data = pd.DataFrame(
    {
        'house_size': house_sizes,  # Ev büyüklükleri (m²)
        'price': prices  # Fiyatlar (TL)
    }
)

# Veriyi CSV dosyasına kaydet
# index=False: Satır numaralarını kaydetme
data.to_csv('house_prices.csv', index=False)

# Bilgilendirme mesajı
print(f"Veri oluşturuldu: {len(data)} adet ev kaydı")
print(f"Ev büyüklükleri: {data['house_size'].min():.2f} - {data['house_size'].max():.2f} m²")
print(f"Fiyatlar: {data['price'].min():.2f} - {data['price'].max():.2f} TL")
print("Dosya kaydedildi: house_prices.csv")