# 🌍 ParametrixAI: Otonom İklim ve Aktüeryal Risk Yönetim Platformu

**ParametrixAI**, tarım sigortacılığındaki hantal hasar tespit süreçlerini **Yapay Zeka**, **Gerçek Zamanlı Uydu Telemetrisi** ve **Otonom Akıllı Kontratlar** ile yeniden tanımlayan profesyonel bir **InsurTech** çözümüdür.

## 🌟 Proje Vizyonu
Geleneksel tarım sigortalarında hasar tespiti eksper bazlıdır ve ödeme süreçleri ortalama 30-45 gün sürer. **ParametrixAI**, insan faktörünü aradan çıkararak nesnel uydu verileriyle **saniyeler içinde** hasar onayı ve ödeme tetiklemesi sağlar.

## 🛠️ Öne Çıkan Gelişmiş Özellikler (Titanium Sürüm)

### 🛰️ 4-Boyutlu Canlı Telemetri
Sadece sıcaklık değil; **Sıcaklık, Rüzgar Hızı, Bağıl Nem ve Yağış Miktarı** verilerini Open-Meteo uydularından 81 il bazında anlık olarak çeker ve analiz eder.

### 🧠 XAI (Açıklanabilir Yapay Zeka) Modeli
Arka planda çalışan **Random Forest Classifier**, riski sadece hesaplamakla kalmaz; "Feature Importance" analizi yaparak riskin hangi iklim faktöründen (örn: %65 Nem, %35 Sıcaklık) kaynaklandığını şeffaf bir şekilde görselleştirir.

### 💹 Aktüeryal Portföy & Ruin (İflas) Simülasyonu
Bir sigorta teknik departmanı gibi çalışan platform; 1.000 poliçelik sanal bir portföy üzerinden:
- **Toplanan Prim Havuzu**
- **Beklenen Toplam Tazminat**
- **Net Kâr/Zarar Projeksiyonu**
- **Ruin Probability (İflas Olasılığı):** Havuzun tükenme riskini istatistiksel olarak hesaplar.

### 📝 Dinamik Aktüeryal Karar Tablosu
Uydudan gelen her veri için sistem otomatik olarak finansal yorum üretir (Örn: *🚨 KRİTİK: Don tehlikesi* veya *✅ Normal: İdeal nem dengesi*).

### 📊 Kurumsal Raporlama (Excel Entegre)
Analiz sonuçlarını, Türkiye bölge ayarlarıyla %100 uyumlu, Türkçe karakter hatası barındırmayan profesyonel **Excel (.csv)** formatında dışa aktarır.

## 🚀 Kullanılan Teknolojiler
- **Dil:** Python 3.10+
- **Arayüz:** Streamlit (Modern FinTech UI)
- **Makine Öğrenmesi:** Scikit-Learn (Random Forest)
- **Veri İşleme:** Pandas & NumPy
- **API:** Open-Meteo Satellite Data

## 📦 Kurulum ve Kullanım

1. Gerekli paketleri yükleyin:
   ```bash
    pip install streamlit pandas numpy requests scikit-learn
2. Uygulamayı yerel sunucuda başlatın:   
```bash
  streamlit run app.py
  ```
 3.Tarayıcıda `localhost:8501` adresine gidin ve profesyonel görünüm için sağ üstten "Dark Mode" ayarını seçin. 
 👩‍💻 Geliştirici
Ayşe Selçuk 3. Sınıf Aktüerya Bilimleri Öğrencisi - Selçuk Üniversitesi 📧 İletişim: ayseselcuk484@gmail.com

💼 LinkedIn: https://www.linkedin.com/in/aayseselcuk/

Bu proje, tarım sigortacılığında dijital dönüşüm ve parametrik modelleme vizyonuyla Future Talent 201 modül bitirme ödevi olarak geliştirilmiştir.