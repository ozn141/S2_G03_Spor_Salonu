import re

from uye import Uye


class UyeYonetimi:

    def __init__(self, veri_tabani=None):
        self._veri_tabani = veri_tabani

    def uye_ekle(self, ad, soyad, telefon, eposta=""):
        uye = Uye(ad, soyad, telefon, eposta)
        return self._baglantiyi_al().uye_ekle(uye)

    def uyeleri_listele(self):
        return self._baglantiyi_al().uyeleri_listele()

    def uye_ara(self, metin):
        aranan = _arama_metni(metin.strip())
        uyeler = self.uyeleri_listele()
        if not aranan:
            return uyeler

        telefon = re.sub(r"[\s().-]", "", aranan)
        bulunanlar = []
        for uye in uyeler:
            if (
                aranan in _arama_metni(uye.ad_soyad)
                or aranan in _arama_metni(uye.eposta)
                or (telefon and telefon in uye.telefon)
            ):
                bulunanlar.append(uye)
        return bulunanlar

    def uye_guncelle(self, uye_id, ad, soyad, telefon, eposta=""):
        if uye_id is None:
            raise ValueError("Güncellenecek üyeyi seçin.")
        uye = Uye(ad, soyad, telefon, eposta, uye_id=uye_id)
        return self._baglantiyi_al().uye_guncelle(uye)

    def uye_sil(self, uye_id):
        if type(uye_id) is not int or uye_id < 1:
            raise ValueError("Silinecek üyeyi seçin.")
        self._baglantiyi_al().uye_sil(uye_id)

    def _baglantiyi_al(self):
        if self._veri_tabani is None:
            raise RuntimeError("Veri tabanı henüz bağlı değil.")
        return self._veri_tabani


def _arama_metni(metin):
    return metin.replace("İ", "i").replace("ı", "i").lower()
