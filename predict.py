"""
Tahmin Yapma
Eğitilmiş model ile yeni evler için fiyat tahmini yapar
"""

import numpy as np
import pandas as pd
from linear_regression import LinearRegression

# Eğitim verisini yükle
# Modeli eğitmek için aynı veri setini kullanıyoruz
data = pd.read_csv('house_prices.csv')

# Bağımsız değişken (X): Ev büyüklükleri
X = data['house_size'].values

# Bağımlı değişken (y): Fiyatlar
y = data['price'].values

# Modeli oluştur ve eğit
# train.py ile aynı parametreleri kullanıyoruz
model = LinearRegression(learning_rate=0.0000001, iterations=10000)

# Modeli eğit
# Not: Gerçek uygulamalarda model bir kez eğitilip kaydedilir,
# burada her seferinde yeniden eğitiyoruz
model.fit(X, y)

# Yeni ev için tahmin yap
# Bu değeri istediğiniz ev büyüklüğüne göre değiştirebilirsiniz
new_house_size = 120  # m²

# Model ile tahmin yap
predicted_price = model.predict(new_house_size)

# Sonucu ekrana yazdır
print(f"{new_house_size} m² ev için tahmin edilen fiyat: {predicted_price:.2f} TL")