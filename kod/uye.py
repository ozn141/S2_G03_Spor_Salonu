import re


class Uye:
    def __init__(self, ad, soyad, telefon, eposta="", uye_id=None):
        ad = ad.strip()
        soyad = soyad.strip()
        eposta = eposta.strip() if eposta is not None else ""

        if not ad or not soyad:
            raise ValueError("Ad ve soyad boş bırakılamaz.")
        if eposta and not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s.]+", eposta):
            raise ValueError("Geçerli bir e-posta adresi girin.")
        if uye_id is not None and (type(uye_id) is not int or uye_id < 1):
            raise ValueError("Üye ID'si pozitif bir tam sayı olmalıdır.")

        self.ad = ad
        self.soyad = soyad
        self.telefon = telefon
        self.eposta = eposta
        self._uye_id = uye_id

    @property
    def uye_id(self):
        return self._uye_id

    @property
    def ad_soyad(self):
        return f"{self.ad} {self.soyad}"

    @property
    def telefon(self):
        return self._telefon

    @telefon.setter
    def telefon(self, deger):
        numara = re.sub(r"[\s().-]", "", deger)
        if not re.fullmatch(r"\+?[0-9]{10,15}", numara):
            raise ValueError("Telefon numarası 10 ile 15 rakam arasında olmalıdır.")
        self._telefon = numara
