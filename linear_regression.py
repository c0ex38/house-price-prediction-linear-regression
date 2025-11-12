"""
Linear Regression Modeli
Gradient Descent algoritması kullanarak ev fiyat tahmini yapan sınıf
"""

import numpy as np
import matplotlib.pyplot as plt

class LinearRegression:
    """
    Linear Regression sınıfı
    Gradient Descent algoritması ile model parametrelerini öğrenir
    """
    
    def __init__(self, learning_rate=0.01, iterations=1000):
        """
        Model parametrelerini başlatır
        
        Args:
            learning_rate (float): Öğrenme hızı (varsayılan: 0.01)
            iterations (int): Eğitim iterasyon sayısı (varsayılan: 1000)
        """
        self.learning_rate = learning_rate  # Öğrenme hızı - parametrelerin ne kadar hızlı güncelleneceğini belirler
        self.iterations = iterations  # Toplam eğitim iterasyon sayısı
        self.m = 0  # Eğim (slope) - başlangıç değeri 0
        self.b = 0  # Kesim noktası (intercept) - başlangıç değeri 0
        self.cost_history = []  # Her iterasyondaki maliyet değerlerini saklar

    def fit(self, X, y):
        """
        Modeli eğitir - Gradient Descent algoritması kullanarak
        
        Args:
            X: Ev büyüklükleri (m^2) - bağımsız değişken
            y: Fiyatlar (TL) - bağımlı değişken (hedef değerler)
        """
        # Veri noktası sayısı
        n = len(X)
        
        # Her iterasyonda parametreleri güncelle
        for i in range(self.iterations):
            # Mevcut parametrelerle tahmin hesapla
            # Formül: y = m*x + b
            y_pred = self.m * X + self.b
            
            # Hata (cost) hesapla - Mean Squared Error (MSE)
            # Gerçek değerler ile tahminler arasındaki farkın karesinin ortalaması
            cost = (1/n) * np.sum((y_pred - y)**2)
            self.cost_history.append(cost)  # Maliyet geçmişini kaydet
            
            # Gradient hesapla (türevler)
            # Cost fonksiyonunun m ve b'ye göre türevleri
            # Bu türevler, parametrelerin hangi yönde güncellenmesi gerektiğini gösterir
            dm = (2/n) * np.sum(X * (y_pred - y))  # m parametresinin türevi
            db = (2/n) * np.sum(y_pred - y)  # b parametresinin türevi
            
            # Parametreleri güncelle
            # Gradient'in tersi yönünde (çünkü minimum noktayı arıyoruz)
            # learning_rate ile çarparak adım boyutunu kontrol ediyoruz
            self.m -= self.learning_rate * dm
            self.b -= self.learning_rate * db
    
    def predict(self, X):
        """
        Yeni evler için fiyat tahmini yapar
        
        Args:
            X: Ev büyüklükleri (m^2) - tek değer veya array olabilir
            
        Returns:
            Tahmin edilen fiyatlar (TL)
        """
        # Öğrenilen parametrelerle tahmin yap
        # Formül: y = m*x + b
        return self.m * X + self.b
    
    def plot(self, X, y):
        """
        Eğitim sonuçlarını görselleştirir
        
        Args:
            X: Ev büyüklükleri (m^2)
            y: Gerçek fiyatlar (TL)
        """
        # Gerçek veri noktalarını scatter plot olarak göster
        plt.scatter(X, y, color='blue', label='Gerçek veriler')
        
        # Model tahminlerini çizgi olarak göster
        plt.plot(X, self.predict(X), color='red', label='Tahmin')
        
        # Eksen etiketlerini ayarla
        plt.xlabel('Ev büyüklüğü (m^2)')
        plt.ylabel('Fiyat (TL)')
        
        # Grafik başlığı
        plt.title('Linear Regression')
        
        # Legend (açıklama) ekle
        plt.legend()
        
        # Grafiği göster
        plt.show()
            