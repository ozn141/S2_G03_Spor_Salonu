import sqlite3
class Paket:
    def __init__(self, paket_adi, sure_gun, ucret, aciklama="",
                 paket_tipi="standart", pt_dahil=0, paket_id=None):
        paket_adi = paket_adi.strip()
        if not paket_adi:
            raise ValueError("Paket Boş Bırakılmaz.")
        if sure_gun <= 0:
            raise ValueError("Süre 0 Olamaz.")
        if ucret < 0:
            raise ValueError("Ücret negatif olamaz.")
        if paket_tipi not in ("standart", "vip"):
            raise ValueError("Lütfen seçim yapınız.Hangi Paket?.")
        self.paket_adi = paket_adi
        self.sure_gun = sure_gun
        self.ucret = ucret
        self.aciklama = aciklama
        self.pt_dahil = pt_dahil
        self.paket_tipi = paket_tipi
        self.paket_id = paket_id
    def __str__(self):
        return f"{self.paket_adi} - {self.ucret} TL"
class PaketYoneticisi:
    def __init__(self, veri_tabani):
        self.veri_tabani = veri_tabani
    def paket_ekle(self, paket):
        baglanti = self.veri_tabani.baglan()
        try:
            imlec = baglanti.execute(
                "INSERT INTO paketler (paket_adi, sure_gun, ucret, aciklama, paket_tipi, pt_dahil) VALUES (?, ?, ?, ?, ?, ?)",
                (paket.paket_adi, paket.sure_gun, paket.ucret, paket.aciklama, paket.paket_tipi, paket.pt_dahil),
            )
            baglanti.commit()
            yeni_id = imlec.lastrowid
        except sqlite3.IntegrityError:
            raise ValueError("Bu isimde bir paket zaten var.")
        finally:
            baglanti.close()
        paket.paket_id = yeni_id
        return paket
    def paketleri_listele(self):
        baglanti = self.veri_tabani.baglan()
        satirlar = baglanti.execute(
            "SELECT paket_id, paket_adi, sure_gun, ucret, aciklama, paket_tipi, pt_dahil FROM paketler"
        ).fetchall()
        baglanti.close()
        sonuc = []
        for paket_id, paket_adi, sure_gun, ucret, aciklama, paket_tipi, pt_dahil in satirlar:
            sonuc.append(Paket(paket_adi, sure_gun, ucret, aciklama, paket_tipi, pt_dahil, paket_id=paket_id))
        return sonuc
    def paket_guncelle(self,paket):
        baglanti = self.veri_tabani.baglan()
        try:
            baglanti.execute("UPDATE paketler SET paket_adi=?, sure_gun=?, ucret=?, aciklama=?, paket_tipi=?, pt_dahil=? WHERE paket_id=?",
            (paket.paket_adi, paket.sure_gun, paket.ucret, paket.aciklama, paket.paket_tipi, paket.pt_dahil, paket.paket_id))
            baglanti.commit()
        except sqlite3.IntegrityError:
            raise ValueError("Bu isimde bir paket zaten var.")
        finally:
            baglanti.close()
        return paket
    def paket_sil(self, paket_id):
        baglanti = self.veri_tabani.baglan()
        try:
            baglanti.execute("DELETE FROM paketler WHERE paket_id=?",(paket_id,))
            baglanti.commit()
        except sqlite3.IntegrityError:
            raise ValueError("Bu pakete bağlı üyelikler var, silinemez.")
        finally:
            baglanti.close()  
