# Spor Salonu Yonetim Sistemi


MBP 207 Görsel Programlama Dönem Sonu Projesi
Section 2 - Grup 03

## Projenin Amacı

Spor salonu üyelerinin, üyelik paketlerinin ve üyelik
sürelerinin tek bir masaüstü uygulaması üzerinden
yönetilmesini sağlayan bir sistem geliştirmek.

## Grup Üyeleri ve Görev Dağılımı

| Grup Üyesi | GitHub | Görev |
|---|---|---|
| Ozan Batı Yıldız | ozn141 | Proje altyapısı ve üye yönetimi |
| Bora Berke Duyar | Thug1907 | Veri tabanı ve üyelik paketleri |
| Baris Polat | brspolat | Üyelik takibi ve son entegrasyon |

## Kullanılan Teknolojiler

- Python 3.12
- CustomTkinter
- SQLite
- Git ve GitHub

## Kurulum ve Çalıştırma

Sanal ortam oluşturulur:

```bash
python3 -m venv .venv
```

Linux üzerinde sanal ortam etkinleştirilir:

```bash
source .venv/bin/activate
```

Gerekli kütüphaneler yüklenir:

```bash
pip install -r kod/requirements.txt
```

Uygulama çalıştırılır:

```bash
python kod/main.py
```

## Projenin Mevcut Durumu

Proje altyapısı, ana pencere, navigasyon ve üye
yönetimi modülü hazırlanmıştır.

Üye yönetimine ait OOP sınıfları geliştirilmiş ve
arayüz entegrasyonu gerçekleştirilmiştir.

SQLite entegrasyonu, üyelik paketleri ve üyelik
takibi modülleri sonraki geliştirme aşamalarında
tamamlanacaktır.

# Yapay Zekâ Kullanım Beyanı

Bu proje kapsamında yapay zekâ araçlarından **yalnızca kullanıcı arayüzü (UI) ve veritabanı (database)** katmanlarında destek alınmıştır.

* **UI Katmanı:** CustomTkinter ekran düzeni, tema ve yerleşim desteği için Claude'dan yardım alınmıştır.
* **Veritabanı Katmanı:** Şema ve sorgu düzenlemelerinde Codex'ten yardım alınmıştır.
* **İş Mantığı ve OOP Sınıfları:** Üyelik takibi, üye yönetimi ve paket yönetimi sınıfları ile iş kuralları ekip tarafından geliştirilmiştir.

## Sorumluluk ve Doğrulama

Üretilen tüm çıktıların SQLite (`spor_salonu.db` / `veritabani.sql`) şeması, yabancı anahtar kuralları ve uygulama akışıyla uyumu ekip tarafından kontrol edilmiş ve test edilmiştir.

## GitHub Deposu

https://github.com/ozn141/S2_G03_Spor_Salonu
