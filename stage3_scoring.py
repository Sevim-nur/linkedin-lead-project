import sqlite3
import json
import logging

logging.basicConfig(
    filename='scraping.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def calculate_lead_score(title, size_category, growth_signals):
    """Ağırlıklı Müşteri Skorlama Algoritması (100 üzerinden)"""
    
    # 1. Karar Yetkisi Skoru (S1 - %35)
    title_lower = title.lower()
    if any(term in title_lower for term in ["ceo", "cto", "ciso", "director", "manager", "yönetici", "müdür"]):
        s1 = 100
    elif any(term in title_lower for term in ["senior", "lead", "uzman", "analyst"]):
        s1 = 75
    else:
        s1 = 40

    # 2. Firma Büyüklüğü & Sektör Skoru (S2 - %35)
    if size_category == "Küçük Ölçek" or size_category == "Orta Ölçek":
        s2 = 100  # B2B pazarlama için ideal hedef kitle
    elif size_category == "Büyük Ölçek":
        s2 = 80
    else:
        s2 = 50

    # 3. Büyüme & Aktiflik Sinyali Skoru (S3 - %15)
    if "açık iş" in growth_signals.lower() or "yatırım" in growth_signals.lower() or "şube" in growth_signals.lower():
        s3 = 100
    else:
        s3 = 40

    # 4. Anahtar Kelime Uyumu (S4 - %15)
    s4 = 100  # Arama parametresi eşleştiği için varsayılan tam puan

    # Ağırlıklı Toplam Hesaplama
    total_score = round((s1 * 0.35) + (s2 * 0.35) + (s3 * 0.15) + (s4 * 0.15), 2)
    return total_score

def run_stage3_scoring():
    print("[BİLGİ] Aşama 3: Müşteri Skorlama Algoritması Çalıştırılıyor...")
    
    conn = sqlite3.connect("leads_database.db")
    cursor = conn.cursor()

    # Veritabanına score kolonu yoksa ekleyelim
    try:
        cursor.execute("ALTER TABLE leads ADD COLUMN total_lead_score REAL;")
    except sqlite3.OperationalError:
        pass # Kolon zaten varsa devam et

    # Verileri çekip skorlayalım
    cursor.execute("""
        SELECT l.lead_id, l.full_name, l.title, c.company_name, c.company_size_category, c.growth_signals 
        FROM leads l
        JOIN companies c ON l.company_id = c.company_id
    """)
    rows = cursor.fetchall()

    scored_leads = []

    for row in rows:
        lead_id, full_name, title, company_name, size_category, growth_signals = row
        
        score = calculate_lead_score(title, size_category, growth_signals)
        
        # Veritabanını güncelle
        cursor.execute("UPDATE leads SET total_lead_score = ? WHERE lead_id = ?", (score, lead_id))
        
        scored_leads.append({
            "lead_id": lead_id,
            "full_name": full_name,
            "title": title,
            "company_name": company_name,
            "score": score
        })

    conn.commit()
    conn.close()

    # Skora göre büyükten küçüğe sırala
    scored_leads.sort(key=lambda x: x["score"], reverse=True)

    # JSON olarak öncelikli müşteri listesini kaydet
    with open("priority_leads.json", "w", encoding="utf-8") as f:
        json.dump(scored_leads, f, ensure_ascii=False, indent=4)

    print(f"[BAŞARILI] {len(scored_leads)} aday skorlandı. 'priority_leads.json' dosyasına kaydedildi.")
    logging.info("Aşama 3: Müşteri skorlama başarıyla tamamlandı.")

if __name__ == "__main__":
    run_stage3_scoring()
    