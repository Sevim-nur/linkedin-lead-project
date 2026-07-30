import json
import logging
import os
import time
import requests
from dotenv import load_dotenv

# Ortam değişkenlerini yükle
load_dotenv()

CRM_API_URL = os.getenv("CRM_API_URL", "https://reqres.in/api/users")
CRM_API_KEY = os.getenv("CRM_API_KEY", "default_secret_key")

logging.basicConfig(
    filename='scraping.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def validate_lead_data(lead):
    required_fields = ["full_name", "company_name", "title"]
    for field in required_fields:
        if not lead.get(field):
            return False, f"Zorunlu alan eksik: {field}"
    return True, "Validasyon Başarılı"

def send_to_crm_with_retry(lead, max_retries=3):
    headers = {
        "Authorization": f"Bearer {CRM_API_KEY}",
        "Content-Type": "application/json"
    }
    payload = {
        "name": lead["full_name"],
        "job": lead["title"],
        "company": lead["company_name"],
        "score": lead["score"]
    }

    for attempt in range(1, max_retries + 1):
        try:
            response = requests.post(CRM_API_URL, json=payload, headers=headers, timeout=5)
            if response.status_code in [200, 201]:
                logging.info(f"[CRM BAŞARILI] {lead['full_name']} CRM'e aktarıldı.")
                return True
        except Exception as e:
            logging.error(f"[CRM İSTİSNA] Deneme {attempt}: {str(e)}")
        time.sleep(1)
    return False

def run_stage4_crm_export():
    print("[BİLGİ] Aşama 4: CRM API Entegrasyonu Başlatılıyor...")
    
    with open("priority_leads.json", "r", encoding="utf-8") as f:
        leads = json.load(f)

    high_priority_leads = [l for l in leads if l["score"] >= 70.0]
    print(f"[BİLGİ] Toplam {len(leads)} adayın {len(high_priority_leads)} tanesi öncelikli (>=70 puan) bulundu.")

    success_count = 0
    for lead in high_priority_leads:
        is_valid, msg = validate_lead_data(lead)
        if not is_valid:
            continue

        print(f" -> CRM'e Aktarılıyor: {lead['full_name']} (Skor: {lead['score']})...")
        if send_to_crm_with_retry(lead):
            success_count += 1

    print(f"[BAŞARILI] {success_count}/{len(high_priority_leads)} öncelikli aday başarıyla CRM sistemine aktarıldı!")
    logging.info(f"Aşama 4 tamamlandı. Toplam {success_count} kayıt CRM'e aktarıldı.")

if __name__ == "__main__":
    run_stage4_crm_export()