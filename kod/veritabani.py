import os
import sqlite3
from uye import Uye
from uyelik import Uyelik

class Veritabani:
    def __init__(self):
        klasor = os.path.dirname(os.path.abspath(__file__))
        self.yol = os.path.join(klasor, "spor_salonu.db")

    def baglan(self):
        baglanti = sqlite3.connect(self.yol)
        baglanti.execute("PRAGMA foreign_keys = ON")
        return baglanti

    def uye_ekle(self, uye):
        baglanti = self.baglan()
        try:
            imlec = baglanti.execute(
                "INSERT INTO uyeler (ad, soyad, telefon, eposta) VALUES (?, ?, ?, ?)",
                (uye.ad, uye.soyad, uye.telefon, uye.eposta or None),
            )
            baglanti.commit()
            yeni_id = imlec.lastrowid
        except sqlite3.IntegrityError:
            raise ValueError("Bu telefon veya e-posta zaten kayıtlı.")
        finally:
            baglanti.close()
        return Uye(uye.ad, uye.soyad, uye.telefon, uye.eposta, uye_id=yeni_id)

    def uyeleri_listele(self):
        baglanti = self.baglan()
        satirlar = baglanti.execute(
            "SELECT uye_id,ad, soyad, telefon, eposta FROM uyeler"
        ).fetchall()
        baglanti.close()
        sonuc = []
        for uye_id, ad, soyad, telefon, eposta in satirlar:
            sonuc.append(Uye(ad, soyad, telefon, eposta or "", uye_id=uye_id))
        return sonuc
    def uye_guncelle(self,uye):
        baglanti=self.baglan()
        try:
            baglanti.execute("UPDATE uyeler set ad=?, soyad=?, telefon=?, eposta=? WHERE uye_id=?",
            (uye.ad, uye.soyad, uye.telefon, uye.eposta or None, uye.uye_id))
            baglanti.commit()
        except sqlite3.IntegrityError:
            raise ValueError("Bu telefon veya e-posta başka bir üyede kayıtlı.")
        finally:
            baglanti.close()
        return uye
    def uye_sil(self, uye_id):
        baglanti=self.baglan()
        baglanti.execute("DELETE FROM uyeler WHERE uye_id=?",(uye_id,))
        baglanti.commit()
        baglanti.close()


    def paket_sure_getir(self, paket_id):
        baglanti = self.baglan()
        satir = baglanti.execute(
            "SELECT sure_gun FROM paketler WHERE paket_id=?", (paket_id,)
        ).fetchone()
        baglanti.close()
        if satir is None:
            return None
        return satir[0]

    def uyelik_ekle(self, uyelik):
        baglanti = self.baglan()
        try:
            imlec = baglanti.execute(
                "INSERT INTO uyelikler (uye_id, paket_id, baslangic_tarihi, bitis_tarihi, durum) VALUES (?, ?, ?, ?, ?)",
                (uyelik.uye_id, uyelik.paket_id, uyelik.baslangic_tarihi, uyelik.bitis_tarihi, uyelik.durum),
            )
            baglanti.commit()
            yeni_id = imlec.lastrowid
        except sqlite3.IntegrityError:
            raise ValueError("Seçilen üye veya paket bulunamadı.")
        finally:
            baglanti.close()
        return Uyelik(uyelik.uye_id, uyelik.paket_id, uyelik.baslangic_tarihi,
                      uyelik.bitis_tarihi, uyelik.durum, uyelik_id=yeni_id)

    def uyelikleri_getir(self):
        baglanti = self.baglan()
        satirlar = baglanti.execute(
            "SELECT u.uyelik_id, u.uye_id, y.ad || ' ' || y.soyad, u.paket_id, p.paket_adi, p.sure_gun, "
            "u.baslangic_tarihi, u.bitis_tarihi, u.durum "
            "FROM uyelikler u "
            "JOIN uyeler y ON y.uye_id = u.uye_id "
            "JOIN paketler p ON p.paket_id = u.paket_id "
            "ORDER BY u.uyelik_id DESC"
        ).fetchall()
        baglanti.close()
        return satirlar

    def uyelik_getir(self, uyelik_id):
        baglanti = self.baglan()
        satir = baglanti.execute(
            "SELECT uyelik_id, uye_id, paket_id, baslangic_tarihi, bitis_tarihi, durum FROM uyelikler WHERE uyelik_id=?",
            (uyelik_id,),
        ).fetchone()
        baglanti.close()
        if satir is None:
            return None
        uyelik_id, uye_id, paket_id, baslangic, bitis, durum = satir
        return Uyelik(uye_id, paket_id, baslangic, bitis, durum, uyelik_id=uyelik_id)

    def uyelik_guncelle(self, uyelik):
        baglanti = self.baglan()
        try:
            imlec = baglanti.execute(
                "UPDATE uyelikler SET uye_id=?, paket_id=?, baslangic_tarihi=?, bitis_tarihi=?, durum=? WHERE uyelik_id=?",
                (uyelik.uye_id, uyelik.paket_id, uyelik.baslangic_tarihi, uyelik.bitis_tarihi,
                 uyelik.durum, uyelik.uyelik_id),
            )
            baglanti.commit()
            degisen = imlec.rowcount
        except sqlite3.IntegrityError:
            raise ValueError("Seçilen üye veya paket bulunamadı.")
        finally:
            baglanti.close()
        if degisen == 0:
            raise ValueError("Üyelik kaydı bulunamadı.")
        return uyelik

    def uyelik_sil(self, uyelik_id):
        baglanti = self.baglan()
        baglanti.execute("DELETE FROM uyelikler WHERE uyelik_id=?", (uyelik_id,))
        baglanti.commit()
        baglanti.close()
