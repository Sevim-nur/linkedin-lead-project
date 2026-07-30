# 🎯 LeadIntel Pro - B2B Potansiyel Müşteri Analiz, Skorlama ve CRM Entegrasyon Platformu

![Python](https://img.shields.io/badge/Python-3.13-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-green.svg)
![Database](https://img.shields.io/badge/SQLite-Database-orange.svg)
![Architecture](https://img.shields.io/badge/Architecture-4--Stage%20Pipeline-purple.svg)

**LeadIntel Pro**, LinkedIn üzerindeki B2B potansiyel müşteri adaylarının (leads) ve firma profillerinin otomatik olarak toplanması, veri madenciliği yöntemleriyle temizlenip ilişkisel veritabanına aktarılması, kural ve ağırlıklı skorlama algoritmalarıyla analiz edilmesi ve elde edilen yüksek değerli müşterilerin kurumsal CRM sistemlerine (HubSpot, Salesforce vb.) entegrasyonu için dönüştürülmesini sağlayan **uçtan uca bir B2B Veri İşleme Boru Hattı (Data Pipeline)** sistemidir.

---

## 💡 Neden Bu Proje? (Mimari Yaklaşım)

Pazarlama ve satış süreçlerinde ham veri tek başına anlam ifade etmez. Bu platform, ham web verisini işlenebilir ticari istihbarata dönüştüren bir **Enterprise Middleware (Ara Yazılım)** olarak tasarlanmıştır. Sıfırdan karmaşık bir CRM paneli inşa etmek yerine, kurumsal CRM sistemlerinin REST API standartlarına tam uyumlu bir veri dönüşüm hattı (`CRM Payload Architecture`) sunar.

---

## 📐 Sistem ve İş Akışı (4-Stage Pipeline Architecture)

Sistem, modüler ve sürdürülebilir bir mimari için **4 Ana Aşama (Stage)** halinde tasarlanmıştır:

```text
[ LinkedIn / Web ] ──(Stage 1: Scraping)──> [ Ham Veri (scraped_leads.json) ]
                                                      │
                                             (Stage 2: ETL & Analysis)
                                                      ▼
[ REST API / Web UI ] ◄──(Stage 3: Scoring)─── [ SQLite Veritabanı (leads_database.db) ]
           │                                          │
    (High Score Leads)                         (Qualifying Leads)
           │                                          │
           └─────────────(Stage 4: CRM Integration)───┘
                                  │
                                  ▼
                [ CRM JSON Payloads (priority_leads.json) ]
                                  │
                 (Salesforce / HubSpot API Ready)
