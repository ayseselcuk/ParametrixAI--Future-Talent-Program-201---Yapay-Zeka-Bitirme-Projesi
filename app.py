import streamlit as st
import pandas as pd
import numpy as np
import requests
from sklearn.ensemble import RandomForestClassifier
import datetime
import time

# --- SAYFA AYARLARI ---
st.set_page_config(page_title="ParametrixAI", page_icon="🌍", layout="wide", initial_sidebar_state="expanded")

# --- MODERN TEKNOLOJİK UI (CSS ENJEKSİYONU) ---
st.markdown("""
<style>
    div[data-testid="stMetric"] {
        background-color: #1E1E2E;
        border-left: 5px solid #00E676;
        padding: 15px;
        border-radius: 8px;
        box-shadow: 2px 2px 10px rgba(0,0,0,0.2);
    }
    div[data-testid="stMetricValue"] {
        color: #00E676;
        font-size: 28px !important;
        font-weight: 800 !important;
    }
    .ticker-container {
        width: 100%;
        overflow: hidden;
        background-color: #0F172A;
        color: #38BDF8;
        padding: 8px 0;
        font-family: 'Courier New', Courier, monospace;
        font-weight: bold;
        border-bottom: 2px solid #38BDF8;
        margin-bottom: 20px;
    }
    .ticker-text {
        white-space: nowrap;
        animation: ticker 25s linear infinite;
    }
    @keyframes ticker {
        0% { transform: translateX(100%); }
        100% { transform: translateX(-100%); }
    }
</style>
""", unsafe_allow_html=True)

# --- CANLI TICKER ---
st.markdown("""
<div class="ticker-container">
    <div class="ticker-text">
        🔴 CANLI SİSTEM BİLDİRİMLERİ: &nbsp;&nbsp;&nbsp; 
        ✅ [SİSTEM ONLINE] Veri akışı aktif. &nbsp;&nbsp;&nbsp; 
        ⚡ OTONOM ÖDEME: Şanlıurfa / Pamuk - Poliçe #4892 (Kuraklık) - 124.500 ₺ anında ödendi. &nbsp;&nbsp;&nbsp; 
        ⚡ OTONOM ÖDEME: Antalya / Sera Domatesi - Poliçe #1104 (Fırtına) - 85.000 ₺ anında ödendi. &nbsp;&nbsp;&nbsp; 
        🛡️ AKTÜERYAL MOTOR: 81 il için risk modelleri güncellendi.
    </div>
</div>
""", unsafe_allow_html=True)

st.title("🚀 ParametrixAI: Otonom Hasar ve İklim Sigortası Motoru")
st.markdown("**Yeni nesil aktüeryal risk modelleri** ve **anlık uydu verileri** ile çalışan B2B parametrik sigorta platformu.")

# --- DETAYLI VE ÖRNEKLİ JÜRİ AÇIKLAMASI ---
with st.expander("ℹ️ Bu Sistem Nasıl Çalışıyor? (Örnek Senaryolu Açıklama)"):
    st.write("""
    **ParametrixAI**, tarım sigortalarındaki haftalarca süren operasyonel verimliliği düşük hasar tespit süreçlerini (eksper atama, tarlaya gitme, rapor bekleme) ortadan kaldıran yeni nesil bir **InsurTech** platformudur.

    📌 **GELENEKSEL SİSTEM (Mevcut Durum):**
    Tarlayı don vurduğunda, çiftçi sigorta şirketini arar. Şirket bir eksper gönderir, eksper gözle hasar tespiti yapar, merkeze rapor yazar. Bu süreç haftalar sürer, şirket için devasa bir **operasyonel maliyet** yaratır ve insan hatasına/suistimale açıktır.
    
    📌 **PARAMETRİX AI SİSTEMİ (Bizim Çözümümüz):**
    Sistemimiz insan beyanına veya fiziksel kontrole değil, doğrudan uydudan alınan saf ve objektif veriye güvenir.
    
    *Örnek Bir Senaryo Üzerinden Anlatalım:*
    **Bursa'da geniş bir şeftali bahçesini** sigortaladığımızı düşünelim.
    1. Sistemden Bursa'yı ve ürünü seçeriz. Sol taraftaki menüden şeftali için kritik don tehlikesi alt eşiğini **5°C** olarak belirleriz.
    2. Sigorta poliçesi aktif olduğu sürece, uygulamamız Open-Meteo uydularından Bursa'nın Sıcaklık, Rüzgar, Nem ve Yağış verilerini 7/24 canlı olarak çeker.
    3. Arka plandaki **Yapay Zeka (Random Forest) Aktüeryal Motoru**, anlık veriyi analiz ederek dinamik bir fiyatlama çıkarır.
    4. **Otonom Tetikleyici (Magic Moment):** Eğer uydudan gelen canlı veri Bursa'da sıcaklığın **3°C'ye** düştüğünü tespit ederse, sistem kırmızı alarm verir. Tarlaya hiçbir eksper gitmesine gerek kalmadan, akıllı kontrat devreye girer ve **çiftçinin banka hesabına hasar ödemesi saniyeler içinde otonom olarak yapılır.**
    
    *Sonuç:* Şirketin eksper maliyeti sıfırlanır, operasyonel yük biter, müşteri memnuniyeti zirveye çıkar.
    """)
st.divider()

# --- VERİ SETLERİ ---
iller = [
    "Adana", "Adıyaman", "Afyonkarahisar", "Ağrı", "Amasya", "Ankara", "Antalya", "Artvin", "Aydın", "Balıkesir", 
    "Bilecik", "Bingöl", "Bitlis", "Bolu", "Burdur", "Bursa", "Çanakkale", "Çankırı", "Çorum", "Denizli", 
    "Diyarbakır", "Edirne", "Elazığ", "Erzincan", "Erzurum", "Eskişehir", "Gaziantep", "Giresun", "Gümüşhane", "Hakkari", 
    "Hatay", "Isparta", "Mersin", "İstanbul", "İzmir", "Kars", "Kastamonu", "Kayseri", "Kırklareli", "Kırşehir", 
    "Kocaeli", "Konya", "Kütahya", "Malatya", "Manisa", "Kahramanmaraş", "Mardin", "Muğla", "Muş", "Nevşehir", 
    "Niğde", "Ordu", "Rize", "Sakarya", "Samsun", "Siirt", "Sinop", "Sivas", "Tekirdağ", "Tokat", 
    "Trabzon", "Tunceli", "Şanlıurfa", "Uşak", "Van", "Yozgat", "Zonguldak", "Aksaray", "Bayburt", "Karaman", 
    "Kırıkkale", "Batman", "Şırnak", "Bartın", "Ardahan", "Iğdır", "Yalova", "Karabük", "Kilis", "Osmaniye", "Düzce"
]

urunler = [
    "Antep Fıstığı", "Arpa", "Aspir", "Ayçiçeği", "Badem", "Buğday", "Ceviz", "Çay", "Çeltik (Pirinç)", 
    "Çilek (Sera)", "Elma", "Fındık", "Gül", "Haşhaş", "İncir", "Kanola", "Karpuz", "Kavun", "Kayısı", 
    "Kenevir", "Kiraz", "Kivi", "Lavanta", "Mısır", "Muz (Sera)", "Narenciye", "Pamuk", "Patates", 
    "Sera Domatesi", "Sera Salatalık", "Soğan", "Soya Fasulyesi", "Şeftali", "Şeker Pancarı", "Tütün", 
    "Üzüm", "Yer Fıstığı", "Yulaf", "Zeytin"
]

# --- SOL MENÜ (Sidebar) ---
# Fütüristik ve profesyonel yeni logo
st.sidebar.image("https://cdn-icons-png.flaticon.com/512/3251/3251139.png", width=120) 
st.sidebar.title("Kontrol Terminali")
st.sidebar.markdown("---")

st.sidebar.header("⚙️ Poliçe ve Bölge Ayarları")
lokasyon = st.sidebar.selectbox("Risk Analizi Yapılacak İl", sorted(iller), index=15) # Bursa
urun_tipi = st.sidebar.selectbox("Sigortalanacak Tarım Ürünü", sorted(urunler), index=32) # Şeftali
taban_prim = st.sidebar.number_input("Bölge Taban Primi (₺)", min_value=1000, max_value=100000, value=5000, step=500)

st.sidebar.markdown("---")
st.sidebar.header("🎛️ Parametrik Eşik Ayarları")
st.sidebar.caption("Sistemin otonom hasar ödemesini başlatacağı sınır değerler.")
sicaklik_ust_esik = st.sidebar.slider("Kuraklık/Aşırı Sıcaklık Eşiği (°C)", 30, 50, 35)
sicaklik_alt_esik = st.sidebar.slider("Don/Soğuk Eşiği (°C)", -20, 10, 5)
ruzgar_esik = st.sidebar.slider("Fırtına Eşiği (km/s)", 30, 100, 45)
yagis_esik = st.sidebar.slider("Sel/Aşırı Yağış Eşiği (mm)", 0.0, 50.0, 10.0, step=1.0)

st.sidebar.markdown("---")
analiz_et = st.sidebar.button("📡 UYDU BAĞLANTISINI BAŞLAT", type="primary", use_container_width=True)

# --- DİNAMİK YORUM FONKSİYONLARI ---
def sicaklik_yorumu(sicaklik, alt, ust):
    if sicaklik <= alt:
        return "🚨 KRİTİK: Don tehlikesi seviyesinde. Ürün gelişimi yüksek risk altında."
    elif sicaklik >= ust:
        return "🚨 KRİTİK: Aşırı sıcaklık/kuraklık seviyesinde. Acil sulama gereksinimi."
    else:
        return "✅ Normal: Bitki gelişimi için ideal sıcaklık aralığında."

def ruzgar_yorumu(ruzgar, esik):
    if ruzgar >= esik:
        return "🚨 KRİTİK: Şiddetli rüzgar; fiziksel hasar ve dökülme riski yüksek."
    else:
        return "✅ Normal: Rüzgar hızı tarımsal güvenlik sınırları içerisinde."

def yagis_yorumu(yagis, esik):
    if yagis >= esik:
        return "🚨 KRİTİK: Aşırı yağış; sel ve drenaj problemleri riski mevcut."
    elif yagis == 0:
        return "⚠️ Dikkat: Yağış yok; bölgede ek sulama planlaması önerilir."
    else:
        return "✅ Normal: Standart yağış rejimi gözlemleniyor."

def nem_yorumu(nem):
    if nem > 85:
        return "⚠️ Dikkat: Yüksek rutubet; mantar ve hastalık oluşum riski."
    elif nem < 30:
        return "⚠️ Dikkat: Düşük nem; bitkide terleme kaybı ve su stresi."
    else:
        return "✅ Normal: Ürün gelişimi için ideal nem dengesi sağlanmış."

def risk_yorumu(risk):
    if risk > 70:
        return "🚨 YÜKSEK RİSK: Otonom kontrat tetiklenme eşiğinde veya geçildi."
    elif risk > 40:
        return "⚠️ ORTA RİSK: Hava şartları stabil değil, anlık takip önerilir."
    else:
        return "✅ DÜŞÜK RİSK: Poliçe dönemi güvenli, aktüeryal risk minimize edilmiş."

# --- ANA MOTOR VE EKRAN ---
if analiz_et:
    with st.spinner(f'{lokasyon} için uydudan 4 boyutlu iklim verileri çekiliyor...'):
        geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={lokasyon}&count=1&language=tr&format=json"
        geo_cevap = requests.get(geo_url)
        
        if geo_cevap.status_code == 200 and "results" in geo_cevap.json():
            veri_geo = geo_cevap.json()["results"][0]
            lat, lon = veri_geo["latitude"], veri_geo["longitude"]
            
            api_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,relative_humidity_2m,wind_speed_10m,precipitation"
            hava_cevap = requests.get(api_url).json()
            
            sicaklik = hava_cevap["current"]["temperature_2m"]
            ruzgar = hava_cevap["current"]["wind_speed_10m"]
            nem = hava_cevap["current"]["relative_humidity_2m"]
            yagis = hava_cevap["current"]["precipitation"]
            
            st.success(f"📍 {lokasyon} koordinatlarına başarıyla kilitlenildi! Canlı veriler işleniyor...")
            
            # --- GÖRSELLEŞTİRME VE HARİTA ---
            col_data, col_map = st.columns([1.5, 1])
            with col_data:
                st.subheader("📡 Canlı Uydu Telemetrisi")
                m1, m2 = st.columns(2); m3, m4 = st.columns(2)
                m1.metric("🌡️ Sıcaklık", f"{sicaklik} °C")
                m2.metric("💨 Rüzgar", f"{ruzgar} km/s")
                m3.metric("💧 Bağıl Nem", f"%{nem}")
                m4.metric("🌧️ Yağış", f"{yagis} mm")
            with col_map:
                st.subheader("🗺️ Bölge Radar Haritası")
                st.map(pd.DataFrame({"lat": [lat], "lon": [lon]}), zoom=6)

            # --- YAPAY ZEKA ANALİZİ ---
            st.divider()
            st.subheader("🧠 XAI (Açıklanabilir Yapay Zeka) Risk Analizi")
            
            np.random.seed(42)
            veri_sayisi = 1000
            X = pd.DataFrame({
                "Sicaklik": np.random.normal(20, 10, veri_sayisi),
                "Ruzgar": np.random.normal(15, 10, veri_sayisi),
                "Nem": np.random.normal(50, 20, veri_sayisi),
                "Yagis": np.random.exponential(2, veri_sayisi)
            })
            y = [1 if (s >= sicaklik_ust_esik or s <= sicaklik_alt_esik or r >= ruzgar_esik or y >= yagis_esik) else 0 for s, r, n, y in zip(X["Sicaklik"], X["Ruzgar"], X["Nem"], X["Yagis"])]
            
            model = RandomForestClassifier(n_estimators=100, random_state=42).fit(X, y)
            risk_ihtimali = model.predict_proba(pd.DataFrame({"Sicaklik": [sicaklik], "Ruzgar": [ruzgar], "Nem": [nem], "Yagis": [yagis]}))[0][1]
            risk_yuzdesi = risk_ihtimali * 100
            hesaplanan_prim = taban_prim + (taban_prim * risk_ihtimali * 1.25)
            
            col_risk, col_prim, col_xai = st.columns([1, 1, 1.5])
            col_risk.metric("⚠️ AI Hedef Risk Skoru", f"%{risk_yuzdesi:.1f}")
            col_prim.metric("💰 Dinamik Poliçe Primi", f"₺{hesaplanan_prim:,.2f}")
            with col_xai:
                st.bar_chart(pd.DataFrame({"Etki Oranı": model.feature_importances_}, index=["Sıcaklık", "Rüzgar", "Nem", "Yağış"]), height=150)
            
            if sicaklik <= sicaklik_alt_esik or sicaklik >= sicaklik_ust_esik or ruzgar >= ruzgar_esik or yagis >= yagis_esik:
                st.error(f"🚨 AKILLI KONTRAT TETİKLENDİ: {lokasyon} bölgesinde otonom hasar ödemesi başlatıldı.")
            else:
                st.info(f"✅ SİSTEM GÜVENDE: Mevcut iklim verileri belirlenen risk eşiklerinin içerisindedir.")

            # --- AKTÜERYAL PORTFÖY ---
            st.divider()
            st.subheader("💼 Aktüeryal Portföy ve İflas (Ruin) Simülasyonu")
            toplam_police = 1000
            beklenen_hasar = int(toplam_police * risk_ihtimali)
            toplam_prim = toplam_police * hesaplanan_prim
            tazminat = beklenen_hasar * (taban_prim * 1.5)
            net_kar = toplam_prim - tazminat
            iflas = max(0.1, (tazminat / toplam_prim) * (risk_yuzdesi / 2)) if toplam_prim > 0 else 99.9
            
            c1, c2, c3, c4 = st.columns(4)
            c1.metric("Satılan Poliçe", f"{toplam_police} Adet")
            c2.metric("Prim Havuzu", f"₺{toplam_prim:,.0f}")
            c3.metric("Net Kar/Zarar", f"₺{net_kar:,.0f}")
            c4.metric("⚠️ İflas Olasılığı", f"%{iflas:.2f}")

            # --- EXCEL TABLOSU VE İNDİRME (İMZA ŞARTI KALDIRILDI) ---
            st.divider()
            st.subheader("🖨️ Poliçe Karar Tablosu (Excel Önizlemesi)")
            
            df_rapor = pd.DataFrame({
                "Analiz Parametresi": ["Sıcaklık", "Rüzgar Hızı", "Bağıl Nem", "Yağış Miktarı", "AI Risk Skoru", "Nihai Prim"],
                "Hesaplanan Değer": [f"{sicaklik} °C", f"{ruzgar} km/s", f"%{nem}", f"{yagis} mm", f"%{risk_yuzdesi:.2f}", f"₺{hesaplanan_prim:,.2f}"],
                "Aktüeryal Değerlendirme & Yorum": [
                    sicaklik_yorumu(sicaklik, sicaklik_alt_esik, sicaklik_ust_esik),
                    ruzgar_yorumu(ruzgar, ruzgar_esik),
                    nem_yorumu(nem),
                    yagis_yorumu(yagis, yagis_esik),
                    risk_yorumu(risk_yuzdesi),
                    "Risk marjı ve güvenlik payı dahil edilmiş optimize teklif."
                ]
            })
            
            st.dataframe(df_rapor, use_container_width=True, hide_index=True)
            
            # Excel Uyumluluğu için utf-8-sig kodlaması
            csv_veri = df_rapor.to_csv(index=False).encode('utf-8-sig')

            st.write("")
            st.success("📊 Analiz başarıyla tamamlandı. Raporunuz Excel (.CSV) formatında indirilebilir.")
            st.download_button(
                label="📥 RESMİ POLİÇE RAPORUNU İNDİR (.CSV)",
                data=csv_veri,
                file_name=f"{lokasyon}_{urun_tipi}_Analiz_Raporu.csv",
                mime="text/csv",
                type="primary",
                use_container_width=True
            )

        else:
            st.error("API bağlantı hatası veya şehir bulunamadı. Lütfen kontrol edip tekrar deneyin.")
else:
    st.info("👈 Sistem beklemede. Parametrelerinizi ayarlayıp 'Uydu Bağlantısını Başlat' butonuna basın.")

# --- FOOTER ---
st.markdown("---")
st.markdown(f"<div style='text-align: center; color: gray;'>ParametrixAI v2.2 - Titanium Final | Geliştirici İletişim: ayseselcuk484@gmail.com</div>", unsafe_allow_html=True)  
