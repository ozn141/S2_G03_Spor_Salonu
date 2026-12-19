from tkinter import ttk

import customtkinter as ctk


MEMBERS_TITLE = "Üye Yönetimi"
BACKEND_NOTICE = "Arka uç henüz bağlı değil."


class MembersScreen(ctk.CTkFrame):
    def __init__(self, master, theme):
        super().__init__(master, fg_color="transparent")
        self._theme = theme
        self._body_font = ctk.CTkFont(size=15)
        self._button_font = ctk.CTkFont(size=15, weight="bold")
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        self._build_toolbar()
        self._build_table()

        actions = ctk.CTkFrame(self, fg_color="transparent")
        actions.grid(row=2, column=0, sticky="ew", pady=(14, 0))
        actions.grid_columnconfigure(0, weight=1)

        self._search_status = self._status_label(actions)
        self._search_status.grid(row=0, column=0, sticky="w")
        self._button(
            actions, "Güncelle", lambda: self._open_member_form("Üye Güncelle", "Güncelle")
        ).grid(row=0, column=1, padx=(0, 8))
        self._button(actions, "Sil", self._open_delete_dialog).grid(row=0, column=2)

    def _build_toolbar(self):
        toolbar = ctk.CTkFrame(self, fg_color="transparent")
        toolbar.grid(row=0, column=0, sticky="ew", pady=(0, 16))
        toolbar.grid_columnconfigure(0, weight=1)

        search = self._entry(toolbar, placeholder_text="Ad, soyad, telefon veya e-posta")
        search.grid(row=0, column=0, sticky="ew", padx=(0, 8))
        search.bind("<Return>", lambda event: self._show_search_notice())
        self._button(toolbar, "Ara", self._show_search_notice).grid(row=0, column=1)
        self._button(
            toolbar, "Yeni Üye", lambda: self._open_member_form("Yeni Üye", "Kaydet"), primary=True
        ).grid(row=0, column=2, padx=(16, 0))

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
        table = ttk.Treeview(
            panel, columns=columns, show="headings", height=5, style="Members.Treeview"
        )
        for heading, width, min_width in zip(columns, (52, 148, 118, 168), (44, 94, 82, 94)):
            table.heading(heading, text=heading, anchor="w")
            table.column(
                heading, width=width, minwidth=min_width, anchor="w", stretch=heading != "ID"
            )
        table.grid(row=0, column=0, sticky="nsew", padx=(8, 0), pady=8)

        scrollbar = ctk.CTkScrollbar(
            panel,
            command=table.yview,
            button_color=theme["secondary"],
            button_hover_color=theme["text"],
        )
        scrollbar.grid(row=0, column=1, sticky="ns", padx=(0, 4), pady=8)
        table.configure(yscrollcommand=scrollbar.set)

        ctk.CTkLabel(
            panel,
            text="Görüntülenecek üye kaydı yok.",
            fg_color=theme["sidebar"],
            text_color=theme["secondary"],
            font=self._body_font,
        ).place(relx=0.5, rely=0.54, anchor="center")

    def _open_member_form(self, title, action):
        dialog, content = self._create_dialog(title)
        entries = []
        for label in ("Ad", "Soyad", "Telefon", "E-posta"):
            ctk.CTkLabel(
                content, text=label, text_color=self._theme["text"], font=self._body_font
            ).pack(anchor="w")
            entry = self._entry(content, width=350)
            entry.pack(fill="x", pady=(2, 9))
            entries.append(entry)

        self._add_dialog_actions(dialog, content, action)
        dialog.wait_visibility()
        dialog.grab_set()
        entries[0].focus_set()

    def _open_delete_dialog(self):
        dialog, content = self._create_dialog("Üye Silme Onayı")
        ctk.CTkLabel(
            content,
            text="Üye silme işlemini onaylıyor musunuz?",
            width=350,
            anchor="w",
            text_color=self._theme["text"],
            font=self._body_font,
        ).pack(fill="x")
        cancel = self._add_dialog_actions(dialog, content, "Sil")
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

    def _add_dialog_actions(self, dialog, content, action):
        status = self._status_label(content)
        status.pack(anchor="w", pady=(4, 8))

        actions = ctk.CTkFrame(content, fg_color="transparent")
        actions.pack(fill="x")
        self._button(
            actions, action, lambda: status.configure(text=BACKEND_NOTICE), primary=True
        ).pack(side="right")
        cancel = self._button(actions, "İptal", dialog.destroy)
        cancel.pack(side="right", padx=(0, 8))
        return cancel

    def _show_search_notice(self):
        self._search_status.configure(text=BACKEND_NOTICE)

    def _status_label(self, parent):
        return ctk.CTkLabel(
            parent, text="", font=ctk.CTkFont(size=13), text_color=self._theme["secondary"]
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
