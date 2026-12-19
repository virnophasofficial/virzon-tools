import flet as ft


NAVY = "#0B1220"
NAVY_CARD = "#121E30"
BLUE = "#3987FF"
MUTED = "#9AA9BC"
WHITE = "#F4F7FB"


MODULES = [
    ("File Tools", "Kelola dan periksa file", ft.Icons.FOLDER_OPEN),
    ("Developer Tools", "Utilitas untuk kebutuhan teknis", ft.Icons.CODE),
    ("Device Tools", "Informasi perangkat Android", ft.Icons.SMARTPHONE),
    ("Text Tools", "Analisis dan pengolahan teks", ft.Icons.TEXT_FIELDS),
    ("Security Tools", "Utilitas keamanan dasar", ft.Icons.SHIELD),
    ("Project Tools", "Kelola konfigurasi proyek", ft.Icons.WORKSPACES),
]


def main(page: ft.Page):
    page.title = "Virzon Tools"
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = NAVY
    page.padding = 0
    page.scroll = ft.ScrollMode.AUTO

    current_page = {"name": "Home"}

    content = ft.Column(spacing=16, expand=True)
    page_body = ft.Container(
        content=content,
        padding=20,
        expand=True,
    )

    def heading(title, subtitle=""):
        items = [
            ft.Text(title, size=25, weight=ft.FontWeight.BOLD, color=WHITE)
        ]
        if subtitle:
            items.append(ft.Text(subtitle, size=13, color=MUTED))
        return ft.Column(controls=items, spacing=5)

    def module_card(name, description, icon):
        return ft.Container(
            content=ft.Row(
                controls=[
                    ft.Container(
                        content=ft.Icon(icon, color=BLUE, size=25),
                        width=48,
                        height=48,
                        bgcolor="#1B3150",
                        border_radius=14,
                        alignment=ft.Alignment.CENTER,
                    ),
                    ft.Column(
                        controls=[
                            ft.Text(name, size=15, weight=ft.FontWeight.BOLD),
                            ft.Text(description, size=12, color=MUTED),
                        ],
                        spacing=4,
                        expand=True,
                    ),
                    ft.Icon(ft.Icons.CHEVRON_RIGHT, color=MUTED),
                ],
                spacing=13,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            padding=14,
            bgcolor=NAVY_CARD,
            border_radius=16,
        )

    def show_home():
        content.controls = [
            ft.Row(
                controls=[
                    ft.Container(
                        content=ft.Text(
                            "V", size=27, weight=ft.FontWeight.BOLD,
                            color=WHITE,
                        ),
                        width=54, height=54, bgcolor="#1B3150",
                        border_radius=16, alignment=ft.Alignment.CENTER,
                        border=ft.Border.all(1, BLUE),
                    ),
                    ft.Column(
                        controls=[
                            ft.Text("VIRZON", size=23, weight=ft.FontWeight.BOLD),
                            ft.Text("TOOLS  •  v0.3.0", size=11, color=MUTED),
                        ],
                        spacing=2,
                    ),
                ],
                spacing=13,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            ft.Container(height=4),
            heading("Utility Toolkit", "Satu tempat untuk berbagai kebutuhan."),
            ft.Container(
                content=ft.Column(
                    controls=[
                        ft.Text("Selamat datang di Virzon Tools", size=17,
                                weight=ft.FontWeight.BOLD),
                        ft.Text(
                            "Pilih kategori untuk melihat kumpulan utilitas. "
                            "Fitur akan diaktifkan secara bertahap pada setiap modul.",
                            size=13, color=MUTED,
                        ),
                    ],
                    spacing=8,
                ),
                padding=18,
                bgcolor="#142B49",
                border_radius=18,
                border=ft.Border.all(1, "#244A78"),
            ),
            heading("Kategori Tools", "Ruang kerja utama Virzon Tools"),
        ]
        for name, description, icon in MODULES:
            content.controls.append(module_card(name, description, icon))
        page.update()

    def show_modules():
        content.controls = [
            heading("Semua Tools", "Kategori modul Virzon Tools")
        ]
        for name, description, icon in MODULES:
            content.controls.append(module_card(name, description, icon))
        page.update()

    def show_settings():
        content.controls = [
            heading("Settings", "Pengaturan aplikasi"),
            ft.Container(
                content=ft.Column(
                    controls=[
                        ft.Text("Tema aplikasi", weight=ft.FontWeight.BOLD),
                        ft.Text("Dark Navy", color=MUTED, size=13),
                        ft.Divider(color="#26364A"),
                        ft.Text("Versi aplikasi", weight=ft.FontWeight.BOLD),
                        ft.Text("Virzon Tools v0.3.0", color=MUTED, size=13),
                        ft.Divider(color="#26364A"),
                        ft.Text("Penyimpanan", weight=ft.FontWeight.BOLD),
                        ft.Text(
                            "Pengaturan dan data lokal akan menggunakan "
                            "penyimpanan privat aplikasi pada tahap implementasi.",
                            color=MUTED, size=13,
                        ),
                    ],
                    spacing=10,
                ),
                padding=18, bgcolor=NAVY_CARD, border_radius=16,
            ),
        ]
        page.update()

    def show_about():
        content.controls = [
            heading("Tentang Virzon", "Informasi produk"),
            ft.Container(
                content=ft.Column(
                    controls=[
                        ft.Text("VIRZON TOOLS", size=21,
                                weight=ft.FontWeight.BOLD),
                        ft.Text("Android Utility Toolkit", color=BLUE),
                        ft.Text(
                            "Virzon Tools adalah aplikasi utilitas Android "
                            "yang dikembangkan oleh brand Virzon. Aplikasi "
                            "dirancang modular agar fitur dapat ditambahkan "
                            "dan dikembangkan secara bertahap.",
                            color=MUTED, size=13,
                        ),
                        ft.Divider(color="#26364A"),
                        ft.Text("Version: 0.3.0", size=12),
                        ft.Text("Built with Python + Flet", size=12,
                                color=MUTED),
                    ],
                    spacing=10,
                ),
                padding=18, bgcolor=NAVY_CARD, border_radius=16,
            ),
        ]
        page.update()

    def navigate(name):
        current_page["name"] = name
        if name == "Home":
            show_home()
        elif name == "Tools":
            show_modules()
        elif name == "Settings":
            show_settings()
        else:
            show_about()

    def nav_button(label, icon, target):
        return ft.Button(
            content=ft.Column(
                controls=[
                    ft.Icon(icon, size=19),
                    ft.Text(label, size=10),
                ],
                spacing=2,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            on_click=lambda e: navigate(target),
            style=ft.ButtonStyle(
                bgcolor="#16263B",
                color=WHITE,
                padding=10,
                shape=ft.RoundedRectangleBorder(radius=12),
            ),
            expand=True,
        )

    bottom_nav = ft.Container(
        content=ft.Row(
            controls=[
                nav_button("Home", ft.Icons.HOME, "Home"),
                nav_button("Tools", ft.Icons.APPS, "Tools"),
                nav_button("Settings", ft.Icons.SETTINGS, "Settings"),
                nav_button("About", ft.Icons.INFO_OUTLINE, "About"),
            ],
            spacing=8,
        ),
        padding=12,
        bgcolor="#0E1929",
        border=ft.Border.only(top=ft.BorderSide(1, "#26364A")),
    )

    page.add(
        ft.Column(
            controls=[
                page_body,
                bottom_nav,
            ],
            spacing=0,
            expand=True,
        )
    )
    show_home()


ft.run(main)
