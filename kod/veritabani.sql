PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS uyeler (
    uye_id INTEGER PRIMARY KEY AUTOINCREMENT,
    ad TEXT NOT NULL CHECK (length(trim(ad)) > 0),
    soyad TEXT NOT NULL CHECK (length(trim(soyad)) > 0),
    telefon TEXT NOT NULL UNIQUE CHECK (length(trim(telefon)) BETWEEN 10 AND 16),
    eposta TEXT UNIQUE CHECK (eposta IS NULL OR (length(trim(eposta)) > 0 AND eposta LIKE '%_@_%._%')),
    kayit_tarihi TEXT NOT NULL DEFAULT (date('now'))
);

CREATE TABLE IF NOT EXISTS paketler (
    paket_id INTEGER PRIMARY KEY AUTOINCREMENT,
    paket_adi TEXT NOT NULL UNIQUE CHECK (length(trim(paket_adi)) > 0),
    sure_gun INTEGER NOT NULL CHECK (sure_gun > 0),
    ucret REAL NOT NULL CHECK (ucret >= 0),
    aciklama TEXT NOT NULL DEFAULT '',
    paket_tipi TEXT NOT NULL DEFAULT 'standart' CHECK (paket_tipi IN ('standart', 'vip')),
    pt_dahil INTEGER NOT NULL DEFAULT 0 CHECK (pt_dahil IN (0, 1))
);

CREATE TABLE IF NOT EXISTS uyelikler (
    uyelik_id INTEGER PRIMARY KEY AUTOINCREMENT,
    uye_id INTEGER NOT NULL,
    paket_id INTEGER NOT NULL,
    baslangic_tarihi TEXT NOT NULL,
    bitis_tarihi TEXT NOT NULL,
    durum TEXT NOT NULL DEFAULT 'aktif' CHECK (durum IN ('aktif', 'pasif', 'iptal')),
    CHECK (bitis_tarihi >= baslangic_tarihi),
    FOREIGN KEY (uye_id) REFERENCES uyeler(uye_id) ON DELETE CASCADE,
    FOREIGN KEY (paket_id) REFERENCES paketler(paket_id) ON DELETE RESTRICT
);

CREATE INDEX IF NOT EXISTS idx_uyelikler_uye_id ON uyelikler(uye_id);
CREATE INDEX IF NOT EXISTS idx_uyelikler_paket_id ON uyelikler(paket_id);
