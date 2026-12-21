import customtkinter as ctk

from gui_members import MEMBERS_TITLE, MembersScreen
from uye_yonetimi import UyeYonetimi
from gui_memberships import MEMBERSHIPS_TITLE, MembershipsScreen
from gui_packages import PACKAGES_TITLE, PackagesScreen
from paket import PaketYoneticisi
from uyelik_yonetimi import UyelikYonetimi

BACKGROUND = "#181A1D"
SIDEBAR = "#25282D"
PANEL = "#33373D"
ACCENT = "#F28C28"
TEXT = "#F3F4F6"
MUTED_TEXT = "#9CA3AF"

HOME = "Ana Sayfa"
SECTIONS = (MEMBERS_TITLE, PACKAGES_TITLE, MEMBERSHIPS_TITLE)


class GymApp(ctk.CTk):
    def __init__(self, veri_tabani=None):
        ctk.set_appearance_mode("dark")
        super().__init__(fg_color=BACKGROUND)

        self.title("Spor Salonu Yönetim Sistemi")
        self.geometry("1060x640")
        self.minsize(740, 520)
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)

        self._build_sidebar()
        self._build_content(veri_tabani)
        self._show_section(HOME)

    def _build_sidebar(self):
        sidebar = ctk.CTkFrame(self, width=218, fg_color=SIDEBAR, corner_radius=0)
        sidebar.grid(row=0, column=0, sticky="ns")
        sidebar.grid_propagate(False)
        sidebar.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            sidebar,
            text="Spor Salonu",
            font=ctk.CTkFont(size=22, weight="bold"),
            text_color=TEXT,
        ).grid(row=0, column=0, sticky="w", padx=22, pady=(28, 0))

        ctk.CTkLabel(
            sidebar,
            text="Yönetim Sistemi",
            font=ctk.CTkFont(size=13),
            text_color=MUTED_TEXT,
        ).grid(row=1, column=0, sticky="w", padx=22, pady=(0, 24))

        self._navigation_buttons = {}
        navigation_font = ctk.CTkFont(size=15, weight="bold")
        for row, section in enumerate((HOME, *SECTIONS), start=2):
            button = ctk.CTkButton(
                sidebar,
                text=section,
                height=44,
                anchor="w",
                border_spacing=12,
                corner_radius=8,
                font=navigation_font,
                command=lambda destination=section: self._show_section(destination),
            )
            button.grid(row=row, column=0, sticky="ew", padx=14, pady=4)
            self._navigation_buttons[section] = button

    def _build_content(self, veri_tabani):
        content = ctk.CTkFrame(self, fg_color="transparent")
        content.grid(row=0, column=1, sticky="nsew", padx=28, pady=28)
        content.grid_columnconfigure(0, weight=1)
        content.grid_rowconfigure(1, weight=1)

        self._heading = ctk.CTkLabel(
            content,
            text=HOME,
            font=ctk.CTkFont(size=32, weight="bold"),
            text_color=TEXT,
        )
        self._heading.grid(row=0, column=0, sticky="w", pady=(0, 22))

        self._homepage = ctk.CTkFrame(content, fg_color="transparent")
        self._homepage.grid_columnconfigure(0, weight=1)
        theme = {
            "background": BACKGROUND,
            "sidebar": SIDEBAR,
            "panel": PANEL,
            "accent": ACCENT,
            "text": TEXT,
            "secondary": MUTED_TEXT,
        }
        uye_yonetimi = UyeYonetimi(veri_tabani)
        paket_yoneticisi = PaketYoneticisi(veri_tabani)
        self._members = MembersScreen(content, uye_yonetimi=uye_yonetimi, theme=theme)
        self._packages = PackagesScreen(content, theme=theme, paket_yoneticisi=paket_yoneticisi)
        self._memberships = MembershipsScreen(
            content,
            theme=theme,
            uyelik_yonetimi=UyelikYonetimi(veri_tabani),
            uye_yonetimi=uye_yonetimi,
            paket_yoneticisi=paket_yoneticisi,
        )
        self._placeholder = ctk.CTkFrame(content, fg_color=PANEL, corner_radius=12)
        self._build_homepage(self._homepage)

    def _build_homepage(self, homepage):
        welcome = ctk.CTkFrame(homepage, fg_color=PANEL, corner_radius=12)
        welcome.grid(row=0, column=0, sticky="ew")
        welcome.grid_columnconfigure(1, weight=1)

        ctk.CTkFrame(welcome, width=4, height=1, fg_color=ACCENT, corner_radius=2).grid(
            row=0, column=0, rowspan=2, sticky="ns", padx=(20, 14), pady=22
        )

        ctk.CTkLabel(
            welcome,
            text="Hoş geldiniz",
            font=ctk.CTkFont(size=26, weight="bold"),
            text_color=TEXT,
        ).grid(row=0, column=1, sticky="w", padx=(0, 22), pady=(22, 4))

        ctk.CTkLabel(
            welcome,
            text=(
                "Üniversite spor salonunun üye kayıtlarını, üyelik paketlerini "
                "ve üyelik sürelerini tek yerden yönetin."
            ),
            font=ctk.CTkFont(size=15),
            text_color=MUTED_TEXT,
            anchor="w",
            justify="left",
            wraplength=390,
        ).grid(row=1, column=1, sticky="w", padx=(0, 22), pady=(0, 22))

        ctk.CTkLabel(
            homepage,
            text="Kısayollar",
            font=ctk.CTkFont(size=18, weight="bold"),
            text_color=TEXT,
        ).grid(row=1, column=0, sticky="w", pady=(24, 10))

        shortcuts = ctk.CTkFrame(homepage, fg_color="transparent")
        shortcuts.grid(row=2, column=0, sticky="ew")
        for column in range(len(SECTIONS)):
            shortcuts.grid_columnconfigure(column, weight=1, uniform="shortcuts")

        self._shortcut_buttons = []
        shortcut_font = ctk.CTkFont(size=15, weight="bold")
        for section in SECTIONS:
            button = ctk.CTkButton(
                shortcuts,
                text=section,
                width=158,
                height=58,
                anchor="w",
                border_spacing=14,
                corner_radius=10,
                fg_color=PANEL,
                hover_color=SIDEBAR,
                text_color=TEXT,
                font=shortcut_font,
                command=lambda destination=section: self._show_section(destination),
            )
            self._shortcut_buttons.append(button)

        self._shortcuts_in_row = None
        self._layout_shortcuts(0)
        shortcuts.bind("<Configure>", lambda event: self._layout_shortcuts(event.width), add="+")

    def _layout_shortcuts(self, available_width):
        button_count = len(self._shortcut_buttons)
        button_width = max(button.winfo_reqwidth() for button in self._shortcut_buttons)
        in_row = available_width >= button_count * (button_width + 12)
        if in_row == self._shortcuts_in_row:
            return

        self._shortcuts_in_row = in_row
        for index, button in enumerate(self._shortcut_buttons):
            if in_row:
                button.grid(
                    row=0,
                    column=index,
                    columnspan=1,
                    sticky="ew",
                    padx=(0, 12 if index < button_count - 1 else 0),
                    pady=0,
                )
            else:
                button.grid(
                    row=index,
                    column=0,
                    columnspan=button_count,
                    sticky="ew",
                    padx=0,
                    pady=(0, 8 if index < button_count - 1 else 0),
                )

    def _show_section(self, section):
        self._heading.configure(text=section)
        pages = {
            HOME: self._homepage,
            MEMBERS_TITLE: self._members,
            PACKAGES_TITLE: self._packages,
            MEMBERSHIPS_TITLE: self._memberships,
        }
        for page in (*pages.values(), self._placeholder):
            page.grid_forget()
        pages.get(section, self._placeholder).grid(row=1, column=0, sticky="nsew")
        if section != HOME:
            pages[section].refresh()

        for destination, button in self._navigation_buttons.items():
            selected = destination == section
            button.configure(
                fg_color=ACCENT if selected else "transparent",
                hover_color=ACCENT if selected else PANEL,
                text_color=BACKGROUND if selected else TEXT,
            )
