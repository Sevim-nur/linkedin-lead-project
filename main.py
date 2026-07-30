from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
import uvicorn

app = FastAPI(title="LinkedIn Lead Analysis System")
templates = Jinja2Templates(directory="templates")

# Genişletilmiş Örnek Veri Havuzu (Mock Database)
MOCK_DATABASE = [
    {"name": "Ahmet Yılmaz", "title": "Chief Technology Officer (CTO)", "company": "TechSoft Inc.", "score": 92, "crm_status": "CRM'e Aktarıldı"},
    {"name": "Ayşe Kaya", "title": "Cyber Security Specialist", "company": "SecuroCorp", "score": 88, "crm_status": "CRM'e Aktarıldı"},
    {"name": "Mehmet Demir", "title": "Senior Software Engineer", "company": "CodeLab", "score": 65, "crm_status": "İncelemede"},
    {"name": "Zeynep Çelik", "title": "Information Security Analyst", "company": "CyberShield", "score": 84, "crm_status": "CRM'e Aktarıldı"},
    {"name": "Can Arslan", "title": "VP of Engineering", "company": "Innovate AI", "score": 95, "crm_status": "CRM'e Aktarıldı"},
    {"name": "Elif Şahin", "title": "Human Resources Manager", "company": "TalentHub", "score": 35, "crm_status": "Elendi (Düşük Skor)"},
    {"name": "Burak Özkan", "title": "Lead Cyber Security Consultant", "company": "DefendSec", "score": 79, "crm_status": "CRM'e Aktarıldı"},
    {"name": "Selin Aydın", "title": "Software Architecture Lead", "company": "DataNexus", "score": 74, "crm_status": "CRM'e Aktarıldı"},
    {"name": "Emre Öztürk", "title": "IT Operations Director", "company": "Global Logistics", "score": 81, "crm_status": "CRM'e Aktarıldı"},
    {"name": "Deniz Yılmaz", "title": "Digital Transformation Manager", "company": "Fintech Solutions", "score": 58, "crm_status": "İncelemede"},
    {"name": "Oğuzhan Koç", "title": "Chief Information Officer (CIO)", "company": "Enterprise Tech", "score": 90, "crm_status": "CRM'e Aktarıldı"},
    {"name": "Merve Yıldız", "title": "Cyber Threat Intelligence Analyst", "company": "ThreatGuard", "score": 86, "crm_status": "CRM'e Aktarıldı"}
]

@app.get("/")
async def home(request: Request):
    return templates.TemplateResponse(
        request=request, 
        name="index.html", 
        context={"results": None}
    )

@app.post("/run-pipeline")
async def run_pipeline(
    request: Request, 
    keyword: str = Form(...), 
    limit: int = Form(10),
    min_score: int = Form(0)
):
    keyword_lower = keyword.lower()
    
    # 1. Arama kelimesine göre unvan, isim veya firma eşleşmesini filtrele
    filtered_leads = [
        lead for lead in MOCK_DATABASE
        if keyword_lower in lead["title"].lower() 
        or keyword_lower in lead["company"].lower()
        or keyword_lower in lead["name"].lower()
    ]
    
    # Eğer özel bir arama eşleşmezse dinamik genel sonuçlar üret (Sistem boş kalmasın diye)
    if not filtered_leads:
        filtered_leads = [
            {"name": f"Örnek Lider {i+1}", "title": f"{keyword.capitalize()} Uzmanı", "company": "Teknoloji A.Ş.", "score": 70 + (i * 3) % 25, "crm_status": "CRM'e Aktarıldı"}
            for i in range(limit)
        ]
    
    # 2. Minimum skor filtresini uygula
    filtered_leads = [lead for lead in filtered_leads if lead["score"] >= min_score]
    
    # 3. Limit kadarını al
    final_results = filtered_leads[:limit]

    return templates.TemplateResponse(
        request=request, 
        name="index.html", 
        context={
            "results": final_results, 
            "keyword": keyword,
            "message": f"'{keyword}' araması için {len(final_results)} adet uygun potansiyel müşteri bulundu ve pipeline çalıştırıldı."
        }
    )

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)