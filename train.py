"""
Model Eğitimi
Linear Regression modelini eğitir ve sonuçları görselleştirir
"""

import numpy as np
import pandas as pd
from linear_regression import LinearRegression

# CSV dosyasından veriyi oku
# house_prices.csv dosyası ev büyüklükleri ve fiyatları içerir
data = pd.read_csv('house_prices.csv')

# Bağımsız değişken (X): Ev büyüklükleri (m²)
X = data['house_size'].values

# Bağımlı değişken (y): Fiyatlar (TL)
y = data['price'].values

# Modeli oluştur
# learning_rate: Öğrenme hızı (küçük değer daha yavaş ama daha stabil öğrenme)
# iterations: Eğitim iterasyon sayısı (daha fazla iterasyon daha iyi sonuç verebilir)
model = LinearRegression(learning_rate=0.0000001, iterations=10000)

# Modeli eğit
# Gradient Descent algoritması ile parametreleri öğren
model.fit(X, y)

# Öğrenilen parametreleri ekrana yazdır
print(f"Öğrenilen parametreler:")
print(f"Eğim(m): {model.m:.2f}")  # Her m² için fiyat artışı
print(f"Kesim(b): {model.b:.2f}")  # Temel fiyat (0 m² için)
print(f"\nFormül: Fiyat = {model.m:.2f} * EvBüyüklüğü + {model.b:.2f}")

# Sonuçları görselleştir
# Gerçek veriler ve model tahminlerini grafikte göster
model.plot(X, y)