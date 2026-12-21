from datetime import date
from tkinter import ttk
import customtkinter as ctk


MEMBERSHIPS_TITLE = "Üyelik Takibi"

FILTRELER = {
    "Tümü": "tumu",
    "Aktif": "aktif",
    "Süresi Dolmuş": "suresi_dolmus",
    "Pasif": "pasif",
    "İptal": "iptal",
}
DURUM_ADLARI = {
    "aktif": "Aktif",
    "suresi_dolmus": "Süresi Dolmuş",
    "pasif": "Pasif",
    "iptal": "İptal",
}


def _etiket_bul(secenekler, kimlik):
    for etiket, deger in secenekler.items():
        if deger == kimlik:
            return etiket
    return next(iter(secenekler))


class MembershipsScreen(ctk.CTkFrame):
    def __init__(self, master, theme, uyelik_yonetimi, uye_yonetimi=None, paket_yoneticisi=None):
        super().__init__(master, fg_color="transparent")
        self._theme = theme
        self._uyelik_yonetimi = uyelik_yonetimi
        self._uye_yonetimi = uye_yonetimi
        self._paket_yoneticisi = paket_yoneticisi
        self._records_by_row = {}
        self._body_font = ctk.CTkFont(size=15)
        self._button_font = ctk.CTkFont(size=15, weight="bold")
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        self._build_toolbar()
        self._build_table()

        actions = ctk.CTkFrame(self, fg_color="transparent")
        actions.grid(row=2, column=0, sticky="ew", pady=(14, 0))
        actions.grid_columnconfigure(0, weight=1)

        self._status = self._status_label(actions, wraplength=230)
        self._status.grid(row=0, column=0, sticky="w")
        self._button(actions, "Yenile", self._open_renew_dialog).grid(row=0, column=1, padx=(0, 8))
        self._button(actions, "Güncelle", self._open_edit_dialog).grid(row=0, column=2, padx=(0, 8))
        self._button(actions, "Sil", self._open_delete_dialog).grid(row=0, column=3)

    def _build_toolbar(self):
        theme = self._theme
        toolbar = ctk.CTkFrame(self, fg_color="transparent")
        toolbar.grid(row=0, column=0, sticky="ew", pady=(0, 16))
        toolbar.grid_columnconfigure(0, weight=1)

        self._search = self._entry(toolbar, placeholder_text="Üye veya paket adı")
        self._search.grid(row=0, column=0, sticky="ew", padx=(0, 8))
        self._search.bind("<Return>", lambda event: self.refresh())

        self._filter = ctk.CTkOptionMenu(
            toolbar,
            values=list(FILTRELER),
            command=lambda secim: self.refresh(),
            width=140,
            height=40,
            corner_radius=8,
            font=self._body_font,
            dropdown_font=self._body_font,
            fg_color=theme["panel"],
            button_color=theme["panel"],
            button_hover_color=theme["sidebar"],
            text_color=theme["text"],
            dropdown_fg_color=theme["sidebar"],
            dropdown_text_color=theme["text"],
            dropdown_hover_color=theme["panel"],
        )
        self._filter.set("Tümü")
        self._filter.grid(row=0, column=1, padx=(0, 8))

        self._button(toolbar, "Ara", self.refresh).grid(row=0, column=2)
        self._button(toolbar, "Yeni Üyelik", self._open_membership_form, primary=True).grid(
            row=0, column=3, padx=(16, 0)
        )

    def _build_table(self):
        theme = self._theme
        panel = ctk.CTkFrame(self, fg_color=theme["sidebar"], corner_radius=12)
        panel.grid(row=1, column=0, sticky="nsew")
        panel.grid_rowconfigure(0, weight=1)
        panel.grid_columnconfigure(0, weight=1)

        style = ttk.Style(panel)
        style.configure(
            "Memberships.Treeview",
            background=theme["sidebar"],
            fieldbackground=theme["sidebar"],
            foreground=theme["text"],
            borderwidth=0,
            rowheight=34,
            font=self._body_font,
        )
        style.map("Memberships.Treeview", background=[("selected", theme["panel"])])
        style.configure(
            "Memberships.Treeview.Heading",
            background=theme["panel"],
            foreground=theme["text"],
            relief="flat",
            padding=(8, 8),
            font=self._button_font,
        )
        style.map("Memberships.Treeview.Heading", background=[("active", theme["panel"])])

        columns = ("ID", "Üye", "Paket", "Başlangıç", "Bitiş", "Kalan Gün", "Durum")
        self._table = ttk.Treeview(
            panel, columns=columns, show="headings", height=5,
            selectmode="browse", style="Memberships.Treeview",
        )
        widths = (46, 130, 110, 96, 96, 84, 108)
        min_widths = (40, 80, 70, 88, 88, 74, 90)
        for heading, width, min_width in zip(columns, widths, min_widths):
            self._table.heading(heading, text=heading, anchor="w")
            self._table.column(
                heading, width=width, minwidth=min_width, anchor="w",
                stretch=heading in ("Üye", "Paket"),
            )
        self._table.grid(row=0, column=0, sticky="nsew", padx=(8, 0), pady=8)

        scrollbar = ctk.CTkScrollbar(
            panel,
            command=self._table.yview,
            button_color=theme["secondary"],
            button_hover_color=theme["text"],
        )
        scrollbar.grid(row=0, column=1, sticky="ns", padx=(0, 4), pady=8)
        self._table.configure(yscrollcommand=scrollbar.set)

        self._empty_state = ctk.CTkLabel(
            panel,
            fg_color=theme["sidebar"],
            text_color=theme["secondary"],
            font=self._body_font,
        )

    def refresh(self):
        search_text = self._search.get().strip()
        filtre = FILTRELER[self._filter.get()]
        try:
            kayitlar = self._uyelik_yonetimi.uyelikleri_listele(filtre, search_text)
        except (ValueError, LookupError, RuntimeError) as hata:
            self._show_records([], "Üyelik listesi yüklenemedi.")
            self._status.configure(text=str(hata))
            return

        if search_text or filtre != "tumu":
            empty_message = "Aramanıza uygun üyelik bulunamadı."
        else:
            empty_message = "Görüntülenecek üyelik kaydı yok."
        self._show_records(kayitlar, empty_message)
        self._status.configure(text="")

    def _show_records(self, kayitlar, empty_message):
        self._table.delete(*self._table.get_children())
        self._records_by_row.clear()
        for kayit in kayitlar:
            uyelik = kayit["uyelik"]
            etkin = kayit["etkin_durum"]
            kalan = kayit["kalan_gun"] if etkin == "aktif" else "-"
            row = self._table.insert(
                "", "end",
                values=(
                    uyelik.uyelik_id, kayit["uye_ad_soyad"], kayit["paket_adi"],
                    uyelik.baslangic_tarihi, uyelik.bitis_tarihi, kalan, DURUM_ADLARI[etkin],
                ),
            )
            self._records_by_row[row] = kayit

        if self._records_by_row:
            self._empty_state.place_forget()
        else:
            self._empty_state.configure(text=empty_message)
            self._empty_state.place(relx=0.5, rely=0.54, anchor="center")

    def _selected_membership(self):
        selection = self._table.selection()
        if not selection:
            self._status.configure(text="Önce tablodan bir üyelik seçin.")
            return None
        return self._records_by_row[selection[0]]

    def _open_edit_dialog(self):
        kayit = self._selected_membership()
        if kayit is not None:
            self._open_membership_form(kayit)

    def _open_membership_form(self, kayit=None):
        if self._uye_yonetimi is None or self._paket_yoneticisi is None:
            self._status.configure(text="Üye ve paket bilgisi yüklenemedi.")
            return
        try:
            uyeler = self._uye_yonetimi.uyeleri_listele()
            paketler = self._paket_yoneticisi.paketleri_listele()
        except (ValueError, LookupError, RuntimeError) as hata:
            self._status.configure(text=str(hata))
            return
        if not uyeler or not paketler:
            self._status.configure(text="Önce en az bir üye ve bir paket ekleyin.")
            return

        uye_secenekleri = {f"{u.ad_soyad} (#{u.uye_id})": u.uye_id for u in uyeler}
        paket_secenekleri = {f"{p.paket_adi} ({p.sure_gun} gün)": p.paket_id for p in paketler}

        if kayit is None:
            title, action = "Yeni Üyelik", "Kaydet"
            uye_etiketi = next(iter(uye_secenekleri))
            paket_etiketi = next(iter(paket_secenekleri))
            baslangic, bitis, durum = date.today().isoformat(), "", "aktif"
        else:
            title, action = "Üyelik Güncelle", "Güncelle"
            uyelik = kayit["uyelik"]
            uye_etiketi = _etiket_bul(uye_secenekleri, uyelik.uye_id)
            paket_etiketi = _etiket_bul(paket_secenekleri, uyelik.paket_id)
            baslangic, bitis, durum = uyelik.baslangic_tarihi, uyelik.bitis_tarihi, uyelik.durum

        dialog, content = self._create_dialog(title)

        ctk.CTkLabel(content, text="Üye", text_color=self._theme["text"], font=self._body_font).pack(anchor="w")
        uye_kutusu = self._combo(content, list(uye_secenekleri), uye_etiketi)
        uye_kutusu.pack(fill="x", pady=(2, 9))

        ctk.CTkLabel(content, text="Paket", text_color=self._theme["text"], font=self._body_font).pack(anchor="w")
        paket_kutusu = self._combo(content, list(paket_secenekleri), paket_etiketi)
        paket_kutusu.pack(fill="x", pady=(2, 9))

        girdiler = []
        for label, value in (
            ("Başlangıç Tarihi (YYYY-AA-GG)", baslangic),
            ("Bitiş Tarihi (boşsa paket süresine göre)", bitis),
        ):
            ctk.CTkLabel(content, text=label, text_color=self._theme["text"], font=self._body_font).pack(anchor="w")
            entry = self._entry(content, width=350)
            entry.pack(fill="x", pady=(2, 9))
            entry.insert(0, value)
            girdiler.append(entry)

        ctk.CTkLabel(content, text="Durum", text_color=self._theme["text"], font=self._body_font).pack(anchor="w")
        durum_kutusu = self._combo(content, ["aktif", "pasif", "iptal"], durum)
        durum_kutusu.pack(fill="x", pady=(2, 9))

        def save():
            uye_id = uye_secenekleri[uye_kutusu.get()]
            paket_id = paket_secenekleri[paket_kutusu.get()]
            if kayit is None:
                self._uyelik_yonetimi.uyelik_tanimla(
                    uye_id, paket_id, girdiler[0].get(), girdiler[1].get(), durum_kutusu.get()
                )
            else:
                self._uyelik_yonetimi.uyelik_guncelle(
                    kayit["uyelik"].uyelik_id, uye_id, paket_id,
                    girdiler[0].get(), girdiler[1].get(), durum_kutusu.get(),
                )

        self._add_dialog_actions(dialog, content, action, save)
        dialog.wait_visibility()
        dialog.grab_set()
        girdiler[0].focus_set()

    def _open_renew_dialog(self):
        kayit = self._selected_membership()
        if kayit is None:
            return
        dialog, content = self._create_dialog("Üyelik Yenile")
        ctk.CTkLabel(
            content,
            text=f"{kayit['uye_ad_soyad']} için {kayit['paket_adi']} üyeliği yenilensin mi?",
            width=350,
            wraplength=350,
            anchor="w",
            justify="left",
            text_color=self._theme["text"],
            font=self._body_font,
        ).pack(fill="x", pady=(0, 10))
        ctk.CTkLabel(
            content, text="Ek gün (boşsa paket süresi)",
            text_color=self._theme["text"], font=self._body_font,
        ).pack(anchor="w")
        ek_gun = self._entry(content, width=350)
        ek_gun.pack(fill="x", pady=(2, 9))

        def renew():
            metin = ek_gun.get().strip()
            if metin and not metin.isdigit():
                raise ValueError("Ek gün pozitif bir tam sayı olmalıdır.")
            gun = int(metin) if metin else None
            self._uyelik_yonetimi.uyelik_yenile(kayit["uyelik"].uyelik_id, gun)

        self._add_dialog_actions(dialog, content, "Yenile", renew)
        dialog.wait_visibility()
        dialog.grab_set()
        ek_gun.focus_set()

    def _open_delete_dialog(self):
        kayit = self._selected_membership()
        if kayit is None:
            return
        dialog, content = self._create_dialog("Üyelik Silme Onayı")
        ctk.CTkLabel(
            content,
            text=f"{kayit['uye_ad_soyad']} adlı üyenin {kayit['paket_adi']} üyeliğini silmek istiyor musunuz?",
            width=350,
            wraplength=350,
            anchor="w",
            justify="left",
            text_color=self._theme["text"],
            font=self._body_font,
        ).pack(fill="x")
        cancel = self._add_dialog_actions(
            dialog, content, "Sil",
            lambda: self._uyelik_yonetimi.uyelik_sil(kayit["uyelik"].uyelik_id),
        )
        dialog.wait_visibility()
        dialog.grab_set()
        cancel.focus_set()

    def _create_dialog(self, title):
        window = self.winfo_toplevel()
        dialog = ctk.CTkToplevel(window, fg_color=self._theme["background"])
        dialog.title(title)
        dialog.transient(window)
        dialog.resizable(False, False)
        dialog.bind("<Escape>", lambda event: dialog.destroy())

        content = ctk.CTkFrame(dialog, fg_color="transparent")
        content.pack(fill="both", expand=True, padx=24, pady=22)
        ctk.CTkLabel(
            content,
            text=title,
            font=ctk.CTkFont(size=23, weight="bold"),
            text_color=self._theme["text"],
        ).pack(anchor="w", pady=(0, 12))
        return dialog, content

    def _add_dialog_actions(self, dialog, content, action, command):
        status = self._status_label(content, wraplength=350)
        status.pack(anchor="w", pady=(4, 8))

        def submit():
            try:
                command()
            except (ValueError, LookupError, RuntimeError) as hata:
                status.configure(text=str(hata))
                return
            dialog.destroy()
            self.refresh()

        actions = ctk.CTkFrame(content, fg_color="transparent")
        actions.pack(fill="x")
        self._button(actions, action, submit, primary=True).pack(side="right")
        cancel = self._button(actions, "İptal", dialog.destroy)
        cancel.pack(side="right", padx=(0, 8))
        return cancel

    def _status_label(self, parent, wraplength):
        return ctk.CTkLabel(
            parent,
            text="",
            font=ctk.CTkFont(size=13),
            text_color=self._theme["secondary"],
            wraplength=wraplength,
            justify="left",
        )

    def _entry(self, parent, **options):
        theme = self._theme
        return ctk.CTkEntry(
            parent,
            height=40,
            corner_radius=8,
            fg_color=theme["sidebar"],
            border_color=theme["panel"],
            text_color=theme["text"],
            placeholder_text_color=theme["secondary"],
            font=self._body_font,
            **options,
        )

    def _combo(self, parent, values, current):
        theme = self._theme
        combo = ctk.CTkComboBox(
            parent,
            values=values,
            state="readonly",
            width=350,
            height=40,
            corner_radius=8,
            font=self._body_font,
            dropdown_font=self._body_font,
            fg_color=theme["sidebar"],
            border_color=theme["panel"],
            button_color=theme["panel"],
            button_hover_color=theme["accent"],
            text_color=theme["text"],
            dropdown_fg_color=theme["sidebar"],
            dropdown_text_color=theme["text"],
            dropdown_hover_color=theme["panel"],
        )
        combo.set(current)
        return combo

    def _button(self, parent, text, command, *, primary=False):
        theme = self._theme
        return ctk.CTkButton(
            parent,
            text=text,
            command=command,
            width=96,
            height=40,
            corner_radius=8,
            font=self._button_font,
            fg_color=theme["accent"] if primary else theme["panel"],
            hover_color=theme["accent"] if primary else theme["sidebar"],
            text_color=theme["background"] if primary else theme["text"],
        )
