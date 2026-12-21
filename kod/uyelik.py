import datetime

DURUMLAR = ("aktif", "pasif", "iptal")


class Uyelik:
    def __init__(self, uye_id, paket_id, baslangic_tarihi, bitis_tarihi, durum="aktif", uyelik_id=None):
        if type(uye_id) is not int or uye_id < 1:
            raise ValueError("Geçerli bir üye seçin.")
        if type(paket_id) is not int or paket_id < 1:
            raise ValueError("Geçerli bir paket seçin.")
        if uyelik_id is not None and (type(uyelik_id) is not int or uyelik_id < 1):
            raise ValueError("Üyelik ID'si pozitif bir tam sayı olmalıdır.")

        baslangic_tarihi = str(baslangic_tarihi).strip()
        bitis_tarihi = str(bitis_tarihi).strip()
        try:
            baslangic = datetime.date.fromisoformat(baslangic_tarihi)
            bitis = datetime.date.fromisoformat(bitis_tarihi)
        except ValueError:
            raise ValueError("Tarihler YYYY-AA-GG biçiminde olmalıdır.")
        if bitis < baslangic:
            raise ValueError("Bitiş tarihi başlangıçtan önce olamaz.")
        if durum not in DURUMLAR:
            raise ValueError("Durum aktif, pasif veya iptal olmalıdır.")

        self.uye_id = uye_id
        self.paket_id = paket_id
        self.baslangic_tarihi = baslangic.isoformat()
        self.bitis_tarihi = bitis.isoformat()
        self.durum = durum
        self._uyelik_id = uyelik_id

    @property
    def uyelik_id(self):
        return self._uyelik_id

    def kalan_gun(self, bugun=None):
        if bugun is None:
            bugun = datetime.date.today()
        return (datetime.date.fromisoformat(self.bitis_tarihi) - bugun).days

    def etkin_durum(self, bugun=None):
        if self.durum in ("iptal", "pasif"):
            return self.durum
        if self.kalan_gun(bugun) < 0:
            return "suresi_dolmus"
        return "aktif"
