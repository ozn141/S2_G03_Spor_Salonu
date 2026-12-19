# Proje Devir Notları — Ozan

## Tamamlanan Çalışmalar

- CustomTkinter ana pencere ve ortak tema
- Ana sayfa ve navigasyon
- Üye yönetimi arayüzü
- Uye ve UyeYonetimi OOP sınıfları
- Üye yönetimi arayüz entegrasyonu
- Deneme verileriyle gerçekleştirilen kontroller

## İlgili Dosyalar

- kod/main.py: Uygulamanın başlangıç dosyası
- kod/gui_main.py: Ana pencere ve navigasyon
- kod/gui_members.py: Üye yönetimi arayüzü
- kod/uye.py: Uye sınıfı
- kod/uye_yonetimi.py: UyeYonetimi sınıfı

## Üye Bilgileri

- Ad: Zorunlu
- Soyad: Zorunlu
- Telefon: Zorunlu
- E-posta: İsteğe bağlı
- ID: Veri tabanı tarafından sağlanacak

## Veri Tabanı Entegrasyonu

Üye ekleme, listeleme, güncelleme ve silme
işlemlerinin kalıcı veri tabanı bağlantısı
ikinci kişi tarafından tamamlanacaktır.

Mevcut işlemler deneme nesnesi kullanılarak
kontrol edilmiştir.

## Veri Tabanı Bağlantı Gereksinimleri

Veri tabanı nesnesi `GymApp(veri_tabani=...)` ile veriliyor.
`UyeYonetimi` bu nesne üzerinden dört metodu çağırıyor.

- **Ekleme** `uye_ekle(uye)` yeni bir `Uye` nesnesi alıyor (`uye_id` henüz `None`). Veri tabanının verdiği ID ile kayıtlı `Uye` nesnesini döndürüyor.
- **Listeleme** `uyeleri_listele()` parametre almıyor. ID'leriyle birlikte kayıtlı `Uye` nesnelerinin listesini döndürüyor. Kayıt yoksa boş liste dönüyor.
- **Güncelleme** `uye_guncelle(uye)` mevcut ID'yi ve güncel bilgileri taşıyan bir `Uye` nesnesi alıyor. Güncellenmiş `Uye` nesnesini döndürüyor.
- **Silme** `uye_sil(uye_id)` üyenin pozitif tam sayı olan ID'sini alıyor. İşlem tamamlanınca `None` dönebilir, `UyeYonetimi` bu dönüşü kullanmıyor.

## Sonraki Aşama

İkinci kişi ortak SQLite veri tabanını ve
veri tabanı erişim sınıfını oluşturacaktır.

Üye yönetimi modülüyle veri tabanı bağlantısını
tamamladıktan sonra üyelik paketleri modülünü
geliştirecektir.
