from tkinter import ttk

import customtkinter as ctk


MEMBERS_TITLE = "Üye Yönetimi"


class MembersScreen(ctk.CTkFrame):
    def __init__(self, master, theme, uye_yonetimi):
        super().__init__(master, fg_color="transparent")
        self._theme = theme
        self._uye_yonetimi = uye_yonetimi
        self._members_by_row = {}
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
        self._button(actions, "Güncelle", self._open_edit_dialog).grid(
            row=0, column=1, padx=(0, 8)
        )
        self._button(actions, "Sil", self._open_delete_dialog).grid(row=0, column=2)

    def _build_toolbar(self):
        toolbar = ctk.CTkFrame(self, fg_color="transparent")
        toolbar.grid(row=0, column=0, sticky="ew", pady=(0, 16))
        toolbar.grid_columnconfigure(0, weight=1)

        self._search = self._entry(toolbar, placeholder_text="Ad, soyad, telefon veya e-posta")
        self._search.grid(row=0, column=0, sticky="ew", padx=(0, 8))
        self._search.bind("<Return>", lambda event: self.refresh())
        self._button(toolbar, "Ara", self.refresh).grid(row=0, column=1)
        self._button(toolbar, "Yeni Üye", self._open_member_form, primary=True).grid(
            row=0, column=2, padx=(16, 0)
        )

    def _build_table(self):
        theme = self._theme
        panel = ctk.CTkFrame(self, fg_color=theme["sidebar"], corner_radius=12)
        panel.grid(row=1, column=0, sticky="nsew")
        panel.grid_rowconfigure(0, weight=1)
        panel.grid_columnconfigure(0, weight=1)

        style = ttk.Style(panel)
        style.configure(
            "Members.Treeview",
            background=theme["sidebar"],
            fieldbackground=theme["sidebar"],
            foreground=theme["text"],
            borderwidth=0,
            rowheight=34,
            font=self._body_font,
        )
        style.map("Members.Treeview", background=[("selected", theme["panel"])])
        style.configure(
            "Members.Treeview.Heading",
            background=theme["panel"],
            foreground=theme["text"],
            relief="flat",
            padding=(8, 8),
            font=self._button_font,
        )
        style.map("Members.Treeview.Heading", background=[("active", theme["panel"])])

        columns = ("ID", "Ad Soyad", "Telefon", "E-posta")
        self._table = ttk.Treeview(
            panel, columns=columns, show="headings", height=5,
            selectmode="browse", style="Members.Treeview",
        )
        for heading, width, min_width in zip(columns, (52, 148, 118, 168), (44, 94, 82, 94)):
            self._table.heading(heading, text=heading, anchor="w")
            self._table.column(
                heading, width=width, minwidth=min_width, anchor="w", stretch=heading != "ID"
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
        try:
            uyeler = self._uye_yonetimi.uye_ara(search_text)
        except (ValueError, LookupError, RuntimeError) as hata:
            self._show_members([], "Üye listesi yüklenemedi.")
            self._status.configure(text=str(hata))
            return

        if search_text:
            empty_message = "Aramanıza uygun üye bulunamadı."
        else:
            empty_message = "Görüntülenecek üye kaydı yok."
        self._show_members(uyeler, empty_message)
        self._status.configure(text="")

    def _show_members(self, uyeler, empty_message):
        self._table.delete(*self._table.get_children())
        self._members_by_row.clear()
        for uye in uyeler:
            row = self._table.insert(
                "", "end", values=(uye.uye_id, uye.ad_soyad, uye.telefon, uye.eposta)
            )
            self._members_by_row[row] = uye

        if self._members_by_row:
            self._empty_state.place_forget()
        else:
            self._empty_state.configure(text=empty_message)
            self._empty_state.place(relx=0.5, rely=0.54, anchor="center")

    def _selected_member(self):
        selection = self._table.selection()
        if not selection:
            self._status.configure(text="Önce tablodan bir üye seçin.")
            return None
        return self._members_by_row[selection[0]]

    def _open_edit_dialog(self):
        uye = self._selected_member()
        if uye is not None:
            self._open_member_form(uye)

    def _open_member_form(self, uye=None):
        if uye is None:
            title, action = "Yeni Üye", "Kaydet"
            values = ("", "", "", "")
        else:
            title, action = "Üye Güncelle", "Güncelle"
            values = (uye.ad, uye.soyad, uye.telefon, uye.eposta)

        dialog, content = self._create_dialog(title)
        entries = []
        for label, value in zip(("Ad", "Soyad", "Telefon", "E-posta (isteğe bağlı)"), values):
            ctk.CTkLabel(
                content, text=label, text_color=self._theme["text"], font=self._body_font
            ).pack(anchor="w")
            entry = self._entry(content, width=350)
            entry.pack(fill="x", pady=(2, 9))
            entry.insert(0, value)
            entries.append(entry)

        def save():
            fields = [entry.get() for entry in entries]
            if uye is None:
                self._uye_yonetimi.uye_ekle(*fields)
            else:
                self._uye_yonetimi.uye_guncelle(uye.uye_id, *fields)

        self._add_dialog_actions(dialog, content, action, save)
        dialog.wait_visibility()
        dialog.grab_set()
        entries[0].focus_set()

    def _open_delete_dialog(self):
        uye = self._selected_member()
        if uye is None:
            return
        dialog, content = self._create_dialog("Üye Silme Onayı")
        ctk.CTkLabel(
            content,
            text=f"{uye.ad_soyad} adlı üyeyi silmek istiyor musunuz?",
            width=350,
            wraplength=350,
            anchor="w",
            justify="left",
            text_color=self._theme["text"],
            font=self._body_font,
        ).pack(fill="x")
        cancel = self._add_dialog_actions(
            dialog, content, "Sil", lambda: self._uye_yonetimi.uye_sil(uye.uye_id)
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
