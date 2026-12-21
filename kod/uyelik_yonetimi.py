import datetime

from uyelik import Uyelik

FILTRELER = ("tumu", "aktif", "suresi_dolmus", "pasif", "iptal")


class UyelikYonetimi:
    def __init__(self, veri_tabani=None):
        self._veri_tabani = veri_tabani

    def uyelik_tanimla(self, uye_id, paket_id, baslangic_tarihi, bitis_tarihi=None, durum="aktif"):
        bitis_tarihi = self._bitis_belirle(paket_id, baslangic_tarihi, bitis_tarihi)
        uyelik = Uyelik(uye_id, paket_id, baslangic_tarihi, bitis_tarihi, durum)
        return self._baglantiyi_al().uyelik_ekle(uyelik)

    def uyelik_yenile(self, uyelik_id, ek_gun=None):
        if type(uyelik_id) is not int or uyelik_id < 1:
            raise ValueError("Yenilenecek üyeliği seçin.")
        uyelik = self._baglantiyi_al().uyelik_getir(uyelik_id)
        if uyelik is None:
            raise ValueError("Üyelik kaydı bulunamadı.")

        if ek_gun is None:
            ek_gun = self._baglantiyi_al().paket_sure_getir(uyelik.paket_id)
            if ek_gun is None:
                raise ValueError("Üyeliğin paketi bulunamadı.")
        elif type(ek_gun) is not int or ek_gun < 1:
            raise ValueError("Ek gün pozitif bir tam sayı olmalıdır.")

        bugun = datetime.date.today()
        mevcut_bitis = datetime.date.fromisoformat(uyelik.bitis_tarihi)
        if mevcut_bitis >= bugun:
            yeni_baslangic = mevcut_bitis + datetime.timedelta(days=1)
        else:
            yeni_baslangic = bugun
        yeni_bitis = yeni_baslangic + datetime.timedelta(days=ek_gun)

        yenilenen = Uyelik(uyelik.uye_id, uyelik.paket_id, yeni_baslangic.isoformat(),
                           yeni_bitis.isoformat(), "aktif", uyelik_id=uyelik_id)
        return self._baglantiyi_al().uyelik_guncelle(yenilenen)

    def uyelikleri_listele(self, filtre="tumu", arama=""):
        if filtre not in FILTRELER:
            raise ValueError("Geçersiz durum filtresi.")
        aranan = _arama_metni(arama.strip())
        bugun = datetime.date.today()

        sonuc = []
        for uyelik_id, uye_id, uye_ad, paket_id, paket_adi, sure_gun, baslangic, bitis, durum in self._baglantiyi_al().uyelikleri_getir():
            uyelik = Uyelik(uye_id, paket_id, baslangic, bitis, durum, uyelik_id=uyelik_id)
            etkin = uyelik.etkin_durum(bugun)
            if filtre != "tumu" and etkin != filtre:
                continue
            if aranan and aranan not in _arama_metni(uye_ad) and aranan not in _arama_metni(paket_adi):
                continue
            sonuc.append({
                "uyelik": uyelik,
                "uye_ad_soyad": uye_ad,
                "paket_adi": paket_adi,
                "kalan_gun": uyelik.kalan_gun(bugun),
                "etkin_durum": etkin,
            })
        return sonuc

    def uyelik_guncelle(self, uyelik_id, uye_id, paket_id, baslangic_tarihi, bitis_tarihi, durum):
        if type(uyelik_id) is not int or uyelik_id < 1:
            raise ValueError("Güncellenecek üyeliği seçin.")
        bitis_tarihi = self._bitis_belirle(paket_id, baslangic_tarihi, bitis_tarihi)
        uyelik = Uyelik(uye_id, paket_id, baslangic_tarihi, bitis_tarihi, durum, uyelik_id=uyelik_id)
        return self._baglantiyi_al().uyelik_guncelle(uyelik)

    def uyelik_sil(self, uyelik_id):
        if type(uyelik_id) is not int or uyelik_id < 1:
            raise ValueError("Silinecek üyeliği seçin.")
        self._baglantiyi_al().uyelik_sil(uyelik_id)

    def _bitis_belirle(self, paket_id, baslangic_tarihi, bitis_tarihi):
        if bitis_tarihi is not None and str(bitis_tarihi).strip():
            return bitis_tarihi
        sure = self._baglantiyi_al().paket_sure_getir(paket_id)
        if sure is None:
            raise ValueError("Seçilen paket bulunamadı.")
        try:
            baslangic = datetime.date.fromisoformat(str(baslangic_tarihi).strip())
        except ValueError:
            raise ValueError("Tarihler YYYY-AA-GG biçiminde olmalıdır.")
        return (baslangic + datetime.timedelta(days=sure)).isoformat()

    def _baglantiyi_al(self):
        if self._veri_tabani is None:
            raise RuntimeError("Veri tabanı henüz bağlı değil.")
        return self._veri_tabani


def _arama_metni(metin):
    return metin.replace("İ", "i").replace("ı", "i").lower()
