import os
import sqlite3
from uye import Uye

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
        imlec = baglanti.execute(
            "INSERT INTO uyeler (ad, soyad, telefon, eposta) VALUES (?, ?, ?, ?)",
            (uye.ad, uye.soyad, uye.telefon, uye.eposta or None),
        )
        baglanti.commit()
        yeni_id = imlec.lastrowid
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
        baglanti.execute("UPDATE uyeler set ad=?, soyad=?, telefon=?, eposta=? WHERE uye_id=?",
        (uye.ad, uye.soyad, uye.telefon, uye.eposta or None, uye.uye_id))
        baglanti.commit()
        baglanti.close()
        return uye
    def uye_sil(self, uye_id):
        baglanti=self.baglan()
        baglanti.execute("DELETE FROM uyeler WHERE uye_id=?",(uye_id,))
        baglanti.commit()
        baglanti.close()
        