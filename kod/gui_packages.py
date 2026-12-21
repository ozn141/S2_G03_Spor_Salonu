from tkinter import ttk

import customtkinter as ctk

from paket import Paket


PACKAGES_TITLE = "Üyelik Paketleri"


def _tam_sayi(metin, ad):
    try:
        return int(metin.strip())
    except ValueError:
        raise ValueError(f"{ad} tam sayı olmalıdır.")


def _ondalik(metin, ad):
    try:
        return float(metin.strip().replace(",", "."))
    except ValueError:
        raise ValueError(f"{ad} sayı olmalıdır.")


class PackagesScreen(ctk.CTkFrame):
    def __init__(self, master, theme, paket_yoneticisi):
        super().__init__(master, fg_color="transparent")
        self._theme = theme
        self._paket_yoneticisi = paket_yoneticisi
        self._packages_by_row = {}
        self._body_font = ctk.CTkFont(size=15)
        self._button_font = ctk.CTkFont(size=15, weight="bold")
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        toolbar = ctk.CTkFrame(self, fg_color="transparent")
        toolbar.grid(row=0, column=0, sticky="ew", pady=(0, 16))
        toolbar.grid_columnconfigure(0, weight=1)
        self._button(toolbar, "Yeni Paket", self._open_package_form, primary=True).grid(row=0, column=1)

        self._build_table()

        actions = ctk.CTkFrame(self, fg_color="transparent")
        actions.grid(row=2, column=0, sticky="ew", pady=(14, 0))
        actions.grid_columnconfigure(0, weight=1)

        self._status = self._status_label(actions, wraplength=230)
        self._status.grid(row=0, column=0, sticky="w")
        self._button(actions, "Güncelle", self._open_edit_dialog).grid(row=0, column=1, padx=(0, 8))
        self._button(actions, "Sil", self._open_delete_dialog).grid(row=0, column=2)

    def _build_table(self):
        theme = self._theme
        panel = ctk.CTkFrame(self, fg_color=theme["sidebar"], corner_radius=12)
        panel.grid(row=1, column=0, sticky="nsew")
        panel.grid_rowconfigure(0, weight=1)
        panel.grid_columnconfigure(0, weight=1)

        style = ttk.Style(panel)
        style.configure(
            "Packages.Treeview",
            background=theme["sidebar"],
            fieldbackground=theme["sidebar"],
            foreground=theme["text"],
            borderwidth=0,
            rowheight=34,
            font=self._body_font,
        )
        style.map("Packages.Treeview", background=[("selected", theme["panel"])])
        style.configure(
            "Packages.Treeview.Heading",
            background=theme["panel"],
            foreground=theme["text"],
            relief="flat",
            padding=(8, 8),
            font=self._button_font,
        )
        style.map("Packages.Treeview.Heading", background=[("active", theme["panel"])])

        columns = ("ID", "Paket", "Süre (Gün)", "Ücret", "Tip", "PT")
        self._table = ttk.Treeview(
            panel, columns=columns, show="headings", height=5,
            selectmode="browse", style="Packages.Treeview",
        )
        for heading, width, min_width in zip(columns, (46, 170, 96, 100, 90, 60), (40, 100, 80, 80, 70, 50)):
            self._table.heading(heading, text=heading, anchor="w")
            self._table.column(
                heading, width=width, minwidth=min_width, anchor="w", stretch=heading == "Paket"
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
            text="Görüntülenecek paket kaydı yok.",
            fg_color=theme["sidebar"],
            text_color=theme["secondary"],
            font=self._body_font,
        )

    def refresh(self):
        try:
            paketler = self._paket_yoneticisi.paketleri_listele()
        except (ValueError, LookupError, RuntimeError) as hata:
            self._show_packages([])
            self._status.configure(text=str(hata))
            return
        self._show_packages(paketler)
        self._status.configure(text="")

    def _show_packages(self, paketler):
        self._table.delete(*self._table.get_children())
        self._packages_by_row.clear()
        for paket in paketler:
            row = self._table.insert(
                "", "end",
                values=(
                    paket.paket_id, paket.paket_adi, paket.sure_gun, f"{paket.ucret:g} TL",
                    paket.paket_tipi.upper() if paket.paket_tipi == "vip" else "Standart",
                    "Var" if paket.pt_dahil else "Yok",
                ),
            )
            self._packages_by_row[row] = paket

        if self._packages_by_row:
            self._empty_state.place_forget()
        else:
            self._empty_state.place(relx=0.5, rely=0.54, anchor="center")

    def _selected_package(self):
        selection = self._table.selection()
        if not selection:
            self._status.configure(text="Önce tablodan bir paket seçin.")
            return None
        return self._packages_by_row[selection[0]]

    def _open_edit_dialog(self):
        paket = self._selected_package()
        if paket is not None:
            self._open_package_form(paket)

    def _open_package_form(self, paket=None):
        if paket is None:
            title, action = "Yeni Paket", "Kaydet"
            values = ("", "", "", "")
            tip, pt = "standart", False
        else:
            title, action = "Paket Güncelle", "Güncelle"
            values = (paket.paket_adi, str(paket.sure_gun), f"{paket.ucret:g}", paket.aciklama)
            tip, pt = paket.paket_tipi, bool(paket.pt_dahil)

        theme = self._theme
        dialog, content = self._create_dialog(title)
        entries = []
        for label, value in zip(("Paket Adı", "Süre (gün)", "Ücret (TL)", "Açıklama (isteğe bağlı)"), values):
            ctk.CTkLabel(content, text=label, text_color=theme["text"], font=self._body_font).pack(anchor="w")
            entry = self._entry(content, width=350)
            entry.pack(fill="x", pady=(2, 9))
            entry.insert(0, value)
            entries.append(entry)

        ctk.CTkLabel(content, text="Paket Tipi", text_color=theme["text"], font=self._body_font).pack(anchor="w")
        tip_kutusu = ctk.CTkComboBox(
            content,
            values=["standart", "vip"],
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
        tip_kutusu.set(tip)
        tip_kutusu.pack(fill="x", pady=(2, 9))

        pt_degisken = ctk.BooleanVar(value=pt)
        ctk.CTkCheckBox(
            content,
            text="Kişisel antrenör dahil",
            variable=pt_degisken,
            font=self._body_font,
            text_color=theme["text"],
            fg_color=theme["accent"],
            hover_color=theme["accent"],
            border_color=theme["secondary"],
            checkmark_color=theme["background"],
        ).pack(anchor="w", pady=(2, 6))

        def save():
            ad, sure, ucret, aciklama = [entry.get() for entry in entries]
            yeni = Paket(
                ad,
                _tam_sayi(sure, "Süre"),
                _ondalik(ucret, "Ücret"),
                aciklama.strip(),
                tip_kutusu.get(),
                int(pt_degisken.get()),
                paket_id=None if paket is None else paket.paket_id,
            )
            if paket is None:
                self._paket_yoneticisi.paket_ekle(yeni)
            else:
                self._paket_yoneticisi.paket_guncelle(yeni)

        self._add_dialog_actions(dialog, content, action, save)
        dialog.wait_visibility()
        dialog.grab_set()
        entries[0].focus_set()

    def _open_delete_dialog(self):
        paket = self._selected_package()
        if paket is None:
            return
        dialog, content = self._create_dialog("Paket Silme Onayı")
        ctk.CTkLabel(
            content,
            text=f"{paket.paket_adi} paketini silmek istiyor musunuz?",
            width=350,
            wraplength=350,
            anchor="w",
            justify="left",
            text_color=self._theme["text"],
            font=self._body_font,
        ).pack(fill="x")
        cancel = self._add_dialog_actions(
            dialog, content, "Sil", lambda: self._paket_yoneticisi.paket_sil(paket.paket_id)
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
