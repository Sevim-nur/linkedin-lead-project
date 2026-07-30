import json
import sqlite3
import logging

# Log Yapılandırması
logging.basicConfig(
    filename='scraping.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def determine_company_size(employee_count):
    """Çalışan sayısına göre firma ölçeğini belirler"""
    if employee_count < 10:
        return "Mikro Ölçek"
    elif employee_count <= 50:
        return "Küçük Ölçek"
    elif employee_count <= 250:
        return "Orta Ölçek"
    else:
        return "Büyük Ölçek"

def run_stage2_analysis():
    print("[BİLGİ] Aşama 2: Firma Analizi ve Veritabanı İşlemleri Başlatılıyor...")
    
    # 1. Veritabanı Bağlantısı ve Tablo Oluşturma
    conn = sqlite3.connect("leads_database.db")
    cursor = conn.cursor()
    
    # Şemayı Oluştur
    with open("database_schema.sql", "r", encoding="utf-8") as f:
        cursor.executescript(f.read())
    conn.commit()

    # 2. Aşama 1'den Gelen JSON Verisini Okuma
    try:
        with open("scraped_leads.json", "r", encoding="utf-8") as f:
            leads_data = json.load(f)
    except FileNotFoundError:
        print("[HATA] 'scraped_leads.json' dosyası bulunamadı. Lütfen önce Aşama 1'i çalıştırın.")
        return

    # Örnek Firma Analiz Verileri (Zenginleştirme Simülasyonu)
    company_profiles = {
        "Prodrom Teknolojileri": {
            "industry": "Siber Güvenlik & Bilişim",
            "employee_count": 35,
            "website": "https://prodrom.com",
            "growth_signals": "Aktif açık iş ilanları mevcut, Ar-Ge yatırımı artışta."
        },
        "Fırat Bilişim": {
            "industry": "Yazılım & Sistem Entegrasyonu",
            "employee_count": 120,
            "website": "https://firatbilisim.com",
            "growth_signals": "Yeni şube açılışı yapıldı."
        }
    }

    # 3. Verileri İşleme ve Veritabanına Kaydetme
    for item in leads_data:
        comp_name = item.get("company_name", "Bilinmeyen Firma")
        
        # Firma profili varsa çek, yoksa varsayılan at
        details = company_profiles.get(comp_name, {
            "industry": "Teknoloji",
            "employee_count": 15,
            "website": "N/A",
            "growth_signals": "Standart Faaliyet"
        })

        size_category = determine_company_size(details["employee_count"])

        # Firmayı Ekle veya Varsa ID'sini Al
        cursor.execute("SELECT company_id FROM companies WHERE company_name = ?", (comp_name,))
        row = cursor.fetchone()
        
        if row:
            company_id = row[0]
        else:
            cursor.execute("""
                INSERT INTO companies (company_name, industry, company_size_category, employee_count, website, growth_signals)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (comp_name, details["industry"], size_category, details["employee_count"], details["website"], details["growth_signals"]))
            company_id = cursor.lastrowid

        # Kişiyi (Lead) Ekle
        cursor.execute("""
            INSERT OR IGNORE INTO leads (company_id, full_name, title, location, profile_url, decision_power_score)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (company_id, item["full_name"], item["title"], item["location"], item["profile_url"], 80))

    conn.commit()
    conn.close()
    
    print("[BAŞARILI] Firma analizi tamamlandı ve veriler 'leads_database.db' veritabanına kaydedildi.")
    logging.info("Aşama 2: Firma analizi ve veritabanı kaydı başarıyla tamamlandı.")

if __name__ == "__main__":
    run_stage2_analysis()