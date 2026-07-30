# LinkedIn Potansiyel Müşteri Analiz ve Skorlama Platformu (LeadIntel Pro)

Bu proje; LinkedIn üzerinden potansiyel müşteri adaylarının (leads) otomatik olarak toplanması, veritabanına kaydedilmesi, yapay zeka tabanlı skorlama algoritmalarıyla önceliklendirilmesi ve CRM sistemlerine entegrasyonunu sağlayan **4 aşamalı uçtan uca bir otomasyon pipeline'ı** ve **FastAPI tabanlı yönetim paneli** sunar.

## 🚀 Proje Mimarısı & 4 Aşama

 projenin temel çalışma mantığı aşağıdaki 4 ana modülden oluşmaktadır:

1. **Aşama 1 (Scraping):** `stage1_scraper.py` — Belirlenen unvan ve kriterlere göre LinkedIn üzerindeki profilleri toplar ve ham veri olarak kaydeder.
2. **Aşama 2 (Veri Analizi & DB):** `stage2_analysis.py` — Toplanan profilleri temizler, yapısını düzenler ve SQLite veritabanına aktarır.
3. **Aşama 3 (Skorlama):** `stage3_scoring.py` — Aday profillerini karar verici pozisyon, firma ölçeği ve sektör kriterlerine göre 0-100 arasında puanlandırır.
4. **Aşama 4 (CRM Entegrasyonu):** `stage4_crm_integration.py` — Yüksek puanlı müşteri adaylarını otomatik olarak CRM payload'una dönüştürür ve entegrasyonu tamamlar.

## 🛠️ Teknolojiler & Kütüphaneler

* **Backend:** Python 3.13, FastAPI, Uvicorn
* **Frontend / UI:** HTML5, Tailwind CSS, FontAwesome, Jinja2 Templates
* **Veritabanı:** SQLite
* **Veri İşleme:** JSON, SQL, Python Standard Libraries

## 💻 Kurulum ve Çalıştırma

1. Repoyu klonlayın:
   ```bash
   git clone [https://github.com/Sevim-nur/linkedin-lead-project.git](https://github.com/Sevim-nur/linkedin-lead-project.git)
   cd linkedin-lead-project
   
