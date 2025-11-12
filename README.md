# House Price Prediction - Linear Regression

Ev fiyat tahmini için sıfırdan implement edilmiş linear regression modeli.

## Özellikler

- Gradient descent algoritması ile model eğitimi
- Ev büyüklüğüne göre fiyat tahmini
- Görselleştirme desteği

## Kurulum

# Virtual environment oluştur

python -m venv venv

# Aktif et

source venv/bin/activate # Mac/Linux

# veya

venv\Scripts\activate # Windows

# Bağımlılıkları yükle

pip install -r requirements.txt## Nasıl Çalıştırılır

### 1. Veri Oluşturma

Öncelikle eğitim verisini oluşturun:

python generate_data.pyBu komut `house_prices.csv` dosyasını oluşturur. Dosya zaten varsa üzerine yazılır.

### 2. Model Eğitimi

Modeli eğitmek için:

python train.pyBu komut:

- Veriyi yükler
- Modeli eğitir (10000 iterasyon)
- Öğrenilen parametreleri (m ve b) ekrana yazdırır
- Eğitim sonuçlarını görselleştirir (grafik gösterir)

**Çıktı örneği:**
