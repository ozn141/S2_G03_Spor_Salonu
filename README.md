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

## Yapay Zekâ Kullanım Beyanı

ChatGPT; proje planlaması, geliştirme ortamının
hazırlanması, GitHub işlemleri ve dokümantasyon
konularında kullanılmıştır.

Codex; main.py, gui_main.py ve gui_members.py
dosyalarının grafik arayüz tasarımı ve GUI kodunun
hazırlanmasında kullanılmıştır.

Üye yönetimine ait OOP sınıfları, iş mantığı, veri
doğrulama ve hata yönetimi öğrenci tarafından
bağımsız olarak geliştirilmiştir.

Diğer grup üyelerinin yapay zekâ kullanım bilgileri
ilgili geliştirme aşamalarından sonra eklenecektir.

## GitHub Deposu

https://github.com/ozn141/S2_G03_Spor_Salonu
