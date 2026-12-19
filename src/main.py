
import flet as ft

NAVY = "#0B1424"
PANEL = "#121F33"
BLUE = "#168BFF"
TEXT = "#F4F7FB"
MUTED = "#9AAAC0"

APP_VERSION = "0.3.2"

MODULES = [
    ("File Tools", "Kelola dan periksa file.", ft.Icons.FOLDER_OPEN),
    ("Developer Tools", "Utilitas kebutuhan teknis.", ft.Icons.CODE),
    ("Device Tools", "Informasi perangkat Android.", ft.Icons.SMARTPHONE),
    ("Text Tools", "Analisis dan pengolahan teks.", ft.Icons.TEXT_FIELDS),
    ("Security Tools", "Utilitas keamanan dasar.", ft.Icons.SHIELD),
    ("Project Tools", "Manajemen dan konfigurasi proyek.", ft.Icons.WORKSPACES),
]


def main(page: ft.Page):
    page.title = "Virzon Tools"
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = NAVY
    page.padding = 0
    page.scroll = ft.ScrollMode.AUTO

    body = ft.Column(
        spacing=16,
        expand=True,
        scroll=ft.ScrollMode.AUTO
    )

    # BRAND LOGO
    def logo(size=52):
        return ft.Image(
            src="assets/virzon-symbol.png",
            width=size,
            height=size,
        )

    # PAGE HEADING
    def heading(title, subtitle=None):
        controls = [
            ft.Text(
                title,
                size=24,
                weight=ft.FontWeight.BOLD,
                color=TEXT
            )
        ]

        if subtitle:
            controls.append(
                ft.Text(subtitle, size=13, color=MUTED)
            )

        return ft.Column(controls=controls, spacing=4)

    # UPDATE PAGE CONTENT
    def set_body(controls):
        body.controls = controls
        page.update()

    # HOME PAGE
    def show_home():
        controls = [
            ft.Row(
                [
                    logo(),
                    ft.Column(
                        [
                            ft.Text(
                                "VIRZON",
                                size=23,
                                weight=ft.FontWeight.BOLD,
                                color=TEXT
                            ),
                            ft.Text(
                                f"TOOLS  •  v{APP_VERSION}",
                                size=11,
                                color=BLUE,
                                weight=ft.FontWeight.BOLD
                            ),
                        ],
                        spacing=2
                    ),
                ],
                spacing=12,
                vertical_alignment=ft.CrossAxisAlignment.CENTER
            ),

            heading(
                "Smart Tools. All-in-One.",
                "Your everyday utility toolkit."
            ),

            ft.Container(
                content=ft.Column(
                    [
                        ft.Text(
                            "Welcome to Virzon Tools",
                            size=17,
                            weight=ft.FontWeight.BOLD
                        ),
                        ft.Text(
                            "Berbagai utilitas dalam satu aplikasi. "
                            "Pilih kategori untuk melihat modul yang tersedia.",
                            size=13,
                            color=MUTED
                        ),
                    ],
                    spacing=8
                ),
                padding=18,
                bgcolor="#172943",
                border_radius=18
            ),

            heading(
                "Kategori Tools",
                "Pilih kategori untuk melanjutkan"
            ),
        ]

        controls += [module_card(*m) for m in MODULES]
        set_body(controls)

    # MODULE PAGE
    def module_page(name, description, icon):
        set_body(
            [
                ft.Row(
                    [
                        ft.IconButton(
                            icon=ft.Icons.ARROW_BACK,
                            icon_color=TEXT,
                            on_click=lambda e: show_tools()
                        ),
                        heading(name, "Modul Virzon Tools"),
                    ],
                    vertical_alignment=ft.CrossAxisAlignment.CENTER
                ),

                ft.Container(
                    content=ft.Column(
                        [
                            ft.Icon(icon, size=42, color=BLUE),

                            ft.Text(
                                name,
                                size=19,
                                weight=ft.FontWeight.BOLD
                            ),

                            ft.Text(
                                description,
                                color=MUTED,
                                size=13
                            ),

                            ft.Divider(color="#2A3A50"),

                            ft.Text(
                                "Modul sedang dalam tahap pengembangan.",
                                weight=ft.FontWeight.BOLD
                            ),

                            ft.Text(
                                "Halaman kategori sudah terhubung. "
                                "Fungsi utilitas akan ditambahkan dan diuji "
                                "pada tahap implementasi modul.",
                                color=MUTED,
                                size=13
                            ),
                        ],
                        spacing=12
                    ),
                    padding=20,
                    bgcolor=PANEL,
                    border_radius=18
                )
            ]
        )

    # MODULE CARD
    def module_card(name, description, icon):
        return ft.Container(
            content=ft.Row(
                [
                    ft.Container(
                        content=ft.Icon(
                            icon,
                            color=BLUE,
                            size=24
                        ),
                        width=48,
                        height=48,
                        bgcolor="#172943",
                        border_radius=14,
                        alignment=ft.Alignment.CENTER
                    ),

                    ft.Column(
                        [
                            ft.Text(
                                name,
                                size=15,
                                weight=ft.FontWeight.BOLD,
                                color=TEXT
                            ),
                            ft.Text(
                                description,
                                size=12,
                                color=MUTED
                            ),
                        ],
                        spacing=4,
                        expand=True
                    ),

                    ft.Icon(
                        ft.Icons.CHEVRON_RIGHT,
                        color=MUTED
                    ),
                ],
                spacing=13,
                vertical_alignment=ft.CrossAxisAlignment.CENTER
            ),
            padding=13,
            bgcolor=PANEL,
            border_radius=16,
            ink=True,
            on_click=lambda e: module_page(
                name, description, icon
            )
        )

    # TOOLS PAGE
    def show_tools():
        set_body(
            [
                heading(
                    "Semua Tools",
                    "Kategori modul Virzon Tools"
                )
            ] + [
                module_card(*m) for m in MODULES
            ]
        )

    # SETTINGS PAGE
    def show_settings():
        set_body(
            [
                heading(
                    "Settings",
                    "Pengaturan aplikasi"
                ),

                ft.Container(
                    content=ft.Column(
                        [
                            ft.Text(
                                "Tampilan",
                                weight=ft.FontWeight.BOLD
                            ),
                            ft.Text(
                                "Dark Navy Premium",
                                color=MUTED,
                                size=13
                            ),

                            ft.Divider(color="#2A3A50"),

                            ft.Text(
                                "Versi aplikasi",
                                weight=ft.FontWeight.BOLD
                            ),
                            ft.Text(
                                f"Virzon Tools v{APP_VERSION}",
                                color=MUTED,
                                size=13
                            ),

                            ft.Divider(color="#2A3A50"),

                            ft.Text(
                                "Penyimpanan",
                                weight=ft.FontWeight.BOLD
                            ),
                            ft.Text(
                                "Pengaturan dan data lokal akan menggunakan "
                                "penyimpanan privat aplikasi.",
                                color=MUTED,
                                size=13
                            ),
                        ],
                        spacing=10
                    ),
                    padding=18,
                    bgcolor=PANEL,
                    border_radius=16
                )
            ]
        )

    # ABOUT PAGE
    def show_about():
        set_body(
            [
                ft.Container(
                    content=logo(88),
                    alignment=ft.Alignment.CENTER
                ),

                ft.Text(
                    "VIRZON TOOLS",
                    size=23,
                    weight=ft.FontWeight.BOLD,
                    color=TEXT,
                    text_align=ft.TextAlign.CENTER
                ),

                ft.Text(
                    "Smart Tools. All-in-One.",
                    color=BLUE,
                    text_align=ft.TextAlign.CENTER
                ),

                ft.Container(
                    content=ft.Column(
                        [
                            ft.Text(
                                "Tentang Virzon",
                                size=17,
                                weight=ft.FontWeight.BOLD
                            ),

                            ft.Text(
                                "Virzon adalah brand teknologi yang "
                                "mengembangkan berbagai utilitas digital. "
                                "Virzon Tools merupakan aplikasi Android "
                                "utility toolkit modular.",
                                size=13,
                                color=MUTED
                            ),

                            ft.Divider(color="#2A3A50"),

                            ft.Text(
                                "Founder / Developer",
                                weight=ft.FontWeight.BOLD
                            ),
                            ft.Text(
                                "Malgath Cargeiros",
                                color=MUTED,
                                size=13
                            ),

                            ft.Text(
                                "Website resmi",
                                weight=ft.FontWeight.BOLD
                            ),
                            ft.Text(
                                "https://virnophas.netlify.app/",
                                color=BLUE,
                                size=13
                            ),

                            ft.Text(
                                f"Version {APP_VERSION}",
                                color=MUTED,
                                size=12
                            ),
                        ],
                        spacing=9
                    ),
                    padding=18,
                    bgcolor=PANEL,
                    border_radius=16
                )
            ]
        )

    # BOTTOM NAVIGATION
    def nav(label, icon, callback):
        return ft.Button(
            content=ft.Column(
                [
                    ft.Icon(icon, size=19),
                    ft.Text(label, size=10)
                ],
                spacing=2,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER
            ),
            on_click=lambda e: callback(),
            expand=True,
            style=ft.ButtonStyle(
                bgcolor="#172943",
                color=TEXT,
                padding=9,
                shape=ft.RoundedRectangleBorder(radius=12)
            )
        )

    bottom = ft.Container(
        content=ft.Row(
            [
                nav("Home", ft.Icons.HOME, show_home),
                nav("Tools", ft.Icons.APPS, show_tools),
                nav("Settings", ft.Icons.SETTINGS, show_settings),
                nav("About", ft.Icons.INFO_OUTLINE, show_about),
            ],
            spacing=7
        ),
        padding=12,
        bgcolor="#0A1220",
        border=ft.Border.only(
            top=ft.BorderSide(1, "#26364A")
        )
    )

    # APP LAYOUT
    page.add(
        ft.Column(
            [
                ft.Container(
                    body,
                    padding=20,
                    expand=True
                ),
                bottom
            ],
            spacing=0,
            expand=True
        )
    )

    show_home()


ft.run(main)
