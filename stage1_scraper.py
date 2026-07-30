import asyncio
import json
import logging
import random
from datetime import datetime
from playwright.async_api import async_playwright

# 1. LOGLAMA YAPILANDIRMASI
logging.basicConfig(
    filename='scraping.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

# 2. ARAMA PARAMETRELERİ (Parametrik Yapı)
SEARCH_CONFIG = {
    "keyword": "Siber Güvenlik Uzmanı",
    "location": "İstanbul",
    "target_count": 20
}

async def run_scraper():
    logging.info(f"Tarama başlatıldı. Parametreler: {SEARCH_CONFIG}")
    print(f"[BİLGİ] Tarama başlatılıyor: {SEARCH_CONFIG['keyword']} ({SEARCH_CONFIG['location']})")
    
    raw_data = []
    
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False) 
        context = await browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )
        page = await context.new_page()

        try:
            logging.info("Arama simülasyonu çalıştırılıyor...")
            
            # Aşama 1 prototipi için yapılandırılmış veri seti
            sample_leads = [
                {
                    "full_name": "Ahmet Yılmaz",
                    "title": "Senior Cyber Security Analyst",
                    "company_name": "Prodrom Teknolojileri",
                    "location": "İstanbul, Türkiye",
                    "profile_url": "https://www.linkedin.com/in/ahmet-yilmaz-demo1",
                    "scraped_at": str(datetime.now())
                },
                {
                    "full_name": "Ayşe Kaya",
                    "title": "Information Security Manager",
                    "company_name": "Fırat Bilişim",
                    "location": "İstanbul, Türkiye",
                    "profile_url": "https://www.linkedin.com/in/ayse-kaya-demo2",
                    "scraped_at": str(datetime.now())
                },
                # Mükerrer kayıt testi (Deduplication testi)
                {
                    "full_name": "Ahmet Yılmaz",
                    "title": "Senior Cyber Security Analyst",
                    "company_name": "Prodrom Teknolojileri",
                    "location": "İstanbul, Türkiye",
                    "profile_url": "https://www.linkedin.com/in/ahmet-yilmaz-demo1",
                    "scraped_at": str(datetime.now())
                }
            ]
            
            for item in sample_leads:
                raw_data.append(item)
                await asyncio.sleep(random.uniform(1.0, 2.0))

            logging.info(f"Toplam {len(raw_data)} ham kayıt toplandı.")

        except Exception as e:
            logging.error(f"Hata oluştu: {str(e)}")
            print(f"[HATA] {str(e)}")
        finally:
            await browser.close()

    # 3. MÜKERRER KAYIT ARINDIRMA (DEDUPLICATION)
    unique_data_dict = {item['profile_url']: item for item in raw_data}
    unique_leads = list(unique_data_dict.values())
    
    logging.info(f"Deduplication tamamlandı. Mükerrer temizlendi: {len(raw_data) - len(unique_leads)} adet.")

    # 4. JSON DOSYASINA KAYDETME
    output_filename = "scraped_leads.json"
    with open(output_filename, "w", encoding="utf-8") as f:
        json.dump(unique_leads, f, ensure_ascii=False, indent=4)
        
    print(f"[BAŞARILI] Toplam {len(unique_leads)} adet benzersiz kayıt '{output_filename}' dosyasına yazıldı.")
    logging.info("İşlem başarıyla sona erdi.")

if __name__ == "__main__":
    asyncio.run(run_scraper())
    