-- 1. FİRMALAR TABLOSU (Companies)
CREATE TABLE IF NOT EXISTS companies (
    company_id INTEGER PRIMARY KEY AUTOINCREMENT,
    company_name VARCHAR(150) NOT NULL,
    industry VARCHAR(100),            -- Sektör (Örn: Siber Güvenlik, Yazılım)
    company_size_category VARCHAR(50), -- Ölçek (Mikro, Küçük, Orta, Büyük)
    employee_count INT,               -- Tahmini Çalışan Sayısı
    location VARCHAR(100),            -- Genel Merkez Konumu
    website VARCHAR(255),             -- Web Sitesi URL
    growth_signals TEXT,              -- Büyüme Göstergeleri (Örn: Açık İlan Var)
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 2. POTANSİYEL MÜŞTERİ ADAYLARI TABLOSU (Leads)
CREATE TABLE IF NOT EXISTS leads (
    lead_id INTEGER PRIMARY KEY AUTOINCREMENT,
    company_id INT,
    full_name VARCHAR(100) NOT NULL,
    title VARCHAR(150),               -- Unvan (Örn: Senior Security Analyst)
    location VARCHAR(100),            -- Kişi Konumu
    profile_url VARCHAR(255) UNIQUE,  -- LinkedIn Profil URL
    decision_power_score INT,         -- Karar Yetkisi Skoru (10-100)
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (company_id) REFERENCES companies(company_id)
);