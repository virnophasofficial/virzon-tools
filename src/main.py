import base64
import difflib
import hashlib
import json
import re
import uuid
from urllib.parse import quote, unquote

import flet as ft

NAVY = "#0B1424"
PANEL = "#121F33"
BLUE = "#168BFF"
TEXT = "#F4F7FB"
MUTED = "#9AAAC0"
APP_VERSION = "0.4.0"

TEXT_TOOLS = [
    ("Text Analyzer", "Analisis jumlah karakter, kata, dan baris.", ft.Icons.ANALYTICS),
    ("Word Counter", "Hitung kata dan karakter.", ft.Icons.FORMAT_SIZE),
    ("Text Cleaner", "Rapikan spasi dan baris kosong.", ft.Icons.CLEANING_SERVICES),
    ("Case Converter", "Ubah kapitalisasi teks.", ft.Icons.TEXT_FIELDS),
    ("Text Comparator", "Bandingkan dua teks.", ft.Icons.COMPARE),
    ("Duplicate Line Remover", "Hapus baris yang berulang.", ft.Icons.FILTER_LIST),
]

DEV_TOOLS = [
    ("Hash Generator", "Buat hash MD5, SHA-1, SHA-256, SHA-512.", ft.Icons.FINGERPRINT),
    ("Hash Verification", "Cocokkan teks dengan hash.", ft.Icons.VERIFIED_USER),
    ("Base64 Encoder / Decoder", "Encode dan decode Base64.", ft.Icons.CODE),
    ("JSON Formatter", "Format dan validasi JSON.", ft.Icons.DATA_OBJECT),
    ("UUID Generator", "Buat UUID versi 4.", ft.Icons.TAG),
    ("URL Encoder / Decoder", "Encode dan decode URL.", ft.Icons.LINK),
]

OTHER_MODULES = [
    ("File Tools", "Kelola dan periksa file.", ft.Icons.FOLDER_OPEN),
    ("Device Tools", "Informasi perangkat Android.", ft.Icons.SMARTPHONE),
    ("Security Tools", "Utilitas keamanan dasar.", ft.Icons.SHIELD),
    ("Project Tools", "Manajemen dan konfigurasi proyek.", ft.Icons.WORKSPACES),
]


def main(page: ft.Page):
    page.title = "Virzon Tools"
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = NAVY
    page.padding = 0
    page.scroll = ft.ScrollMode.AUTO

    body = ft.Column(spacing=16, expand=True, scroll=ft.ScrollMode.AUTO)

    def logo(size=52):
        return ft.Image(src="assets/virzon-symbol.png", width=size, height=size)

    def heading(title, subtitle=None):
        items = [ft.Text(title, size=23, weight=ft.FontWeight.BOLD, color=TEXT)]
        if subtitle:
            items.append(ft.Text(subtitle, size=13, color=MUTED))
        return ft.Column(items, spacing=4)

    def set_body(controls):
        body.controls = controls
        page.update()

    def panel(content, padding=16):
        return ft.Container(content=content, padding=padding, bgcolor=PANEL, border_radius=16)

    def make_button(label, callback, icon=None):
        return ft.Button(
            content=ft.Row(
                [ft.Icon(icon, size=17), ft.Text(label)] if icon else [ft.Text(label)],
                tight=True, spacing=7
            ),
            on_click=lambda e: callback(),
            style=ft.ButtonStyle(
                bgcolor=BLUE, color="white", padding=12,
                shape=ft.RoundedRectangleBorder(radius=10)
            )
        )

    def text_field(label, multiline=False, min_lines=1, hint=None):
        return ft.TextField(
            label=label, multiline=multiline, min_lines=min_lines,
            max_lines=None if multiline else 1,
            hint_text=hint, text_size=13, border_radius=10,
            border_color="#30435D", focused_border_color=BLUE,
        )

    def show_result(result_box, value):
        result_box.value = str(value)
        page.update()

    def tool_screen(title, description, fields, action_label, action, output_label="Hasil"):
        result = ft.TextField(
            label=output_label, multiline=True, min_lines=4, read_only=True,
            text_size=12, border_radius=10, border_color="#30435D",
        )
        def run():
            try:
                value = action()
                show_result(result, value)
            except Exception as exc:
                show_result(result, f"Terjadi kesalahan: {exc}")
        controls = [
            ft.Row([
                ft.IconButton(icon=ft.Icons.ARROW_BACK, icon_color=TEXT,
                              on_click=lambda e: show_tools()),
                heading(title, description),
            ], vertical_alignment=ft.CrossAxisAlignment.CENTER),
            *fields,
            make_button(action_label, run, ft.Icons.PLAY_ARROW),
            result,
            ft.Text("Pemrosesan dilakukan secara lokal di perangkat.", size=11, color=MUTED),
        ]
        set_body(controls)

    def text_analyzer():
        source = text_field("Masukkan teks", True, 5)
        def action():
            value = source.value or ""
            words = re.findall(r"\S+", value)
            lines = value.splitlines()
            return (
                f"Karakter (termasuk spasi): {len(value)}\n"
                f"Karakter (tanpa spasi): {len(re.sub(r'\\s', '', value))}\n"
                f"Kata: {len(words)}\n"
                f"Baris: {len(lines) if value else 0}\n"
                f"Paragraf: {len([p for p in re.split(r'\\n\\s*\\n', value.strip()) if p]) if value.strip() else 0}"
            )
        tool_screen("Text Analyzer", "Statistik lengkap teks.", [source], "Analisis Teks", action)

    def word_counter():
        source = text_field("Masukkan teks", True, 5)
        def action():
            value = source.value or ""
            return f"Kata: {len(re.findall(r'\\S+', value))}\nKarakter: {len(value)}\nKarakter tanpa spasi: {len(re.sub(r'\\s', '', value))}"
        tool_screen("Word Counter", "Hitung kata dan karakter.", [source], "Hitung", action)

    def text_cleaner():
        source = text_field("Masukkan teks", True, 5)
        def action():
            lines = [re.sub(r"[ \t]+", " ", line).strip() for line in (source.value or "").splitlines()]
            cleaned = "\n".join(line for line in lines if line)
            return cleaned
        tool_screen("Text Cleaner", "Hapus spasi berlebih dan baris kosong.", [source], "Bersihkan Teks", action)

    def case_converter():
        source = text_field("Masukkan teks", True, 5)
        mode = ft.Dropdown(
            label="Jenis konversi", value="UPPERCASE",
            options=[ft.dropdown.Option(x) for x in
                     ["UPPERCASE", "lowercase", "Title Case", "Sentence case", "Inversi"]]
        )
        def action():
            value = source.value or ""
            choices = {
                "UPPERCASE": value.upper(),
                "lowercase": value.lower(),
                "Title Case": value.title(),
                "Sentence case": value.capitalize(),
                "Inversi": value.swapcase(),
            }
            return choices[mode.value]
        tool_screen("Case Converter", "Ubah format huruf.", [source, mode], "Konversi", action)

    def text_comparator():
        first = text_field("Teks pertama", True, 4)
        second = text_field("Teks kedua", True, 4)
        def action():
            a, b = (first.value or "").splitlines(), (second.value or "").splitlines()
            diff = list(difflib.unified_diff(a, b, fromfile="Teks 1", tofile="Teks 2", lineterm=""))
            return "\n".join(diff) if diff else "Tidak ada perbedaan. Kedua teks identik."
        tool_screen("Text Comparator", "Bandingkan dua teks baris demi baris.", [first, second], "Bandingkan", action)

    def duplicate_remover():
        source = text_field("Masukkan teks", True, 5)
        keep_case = ft.Checkbox(label="Bedakan huruf besar dan kecil", value=False)
        def action():
            seen, result = set(), []
            for line in (source.value or "").splitlines():
                key = line if keep_case.value else line.casefold()
                if key not in seen:
                    seen.add(key)
                    result.append(line)
            return "\n".join(result)
        tool_screen("Duplicate Line Remover", "Hapus baris duplikat dengan urutan asli tetap terjaga.",
                    [source, keep_case], "Hapus Duplikat", action)

    def hash_generator():
        source = text_field("Teks yang akan di-hash", True, 3)
        algorithm = ft.Dropdown(label="Algoritma", value="sha256",
                                options=[ft.dropdown.Option(x) for x in ["md5", "sha1", "sha256", "sha512"]])
        def action():
            raw = (source.value or "").encode("utf-8")
            return f"{algorithm.value.upper()}\n{hashlib.new(algorithm.value, raw).hexdigest()}"
        tool_screen("Hash Generator", "Buat nilai hash dari teks.", [source, algorithm], "Generate Hash", action)

    def hash_verification():
        source = text_field("Teks asli", True, 3)
        expected = text_field("Hash pembanding")
        algorithm = ft.Dropdown(label="Algoritma", value="sha256",
                                options=[ft.dropdown.Option(x) for x in ["md5", "sha1", "sha256", "sha512"]])
        def action():
            actual = hashlib.new(algorithm.value, (source.value or "").encode()).hexdigest()
            target = (expected.value or "").strip().lower()
            return f"Hash hasil: {actual}\n\n" + ("COCOK — hash sesuai." if target and actual.lower() == target else "TIDAK COCOK — hash berbeda atau kolom pembanding kosong.")
        tool_screen("Hash Verification", "Verifikasi hash teks.", [source, expected, algorithm], "Verifikasi", action)

    def base64_tool():
        source = text_field("Teks / Base64", True, 4)
        mode = ft.Dropdown(label="Mode", value="Encode",
                           options=[ft.dropdown.Option("Encode"), ft.dropdown.Option("Decode")])
        def action():
            raw = source.value or ""
            if mode.value == "Encode":
                return base64.b64encode(raw.encode("utf-8")).decode("ascii")
            return base64.b64decode(raw.encode("ascii"), validate=True).decode("utf-8")
        tool_screen("Base64 Encoder / Decoder", "Konversi teks dan Base64.", [source, mode], "Proses", action)

    def json_formatter():
        source = text_field("JSON", True, 6)
        compact = ft.Checkbox(label="Compact JSON (satu baris)", value=False)
        def action():
            data = json.loads(source.value or "")
            return json.dumps(data, ensure_ascii=False, separators=(",", ":") if compact.value else None,
                              indent=None if compact.value else 4)
        tool_screen("JSON Formatter", "Format dan validasi struktur JSON.", [source, compact], "Format JSON", action)

    def uuid_generator():
        count = ft.Dropdown(label="Jumlah UUID", value="1",
                            options=[ft.dropdown.Option(str(x)) for x in range(1, 21)])
        def action():
            return "\n".join(str(uuid.uuid4()) for _ in range(int(count.value)))
        tool_screen("UUID Generator", "Buat UUID versi 4 secara acak.", [count], "Generate UUID", action)

    def url_tool():
        source = text_field("Teks / URL", True, 4)
        mode = ft.Dropdown(label="Mode", value="Encode",
                           options=[ft.dropdown.Option("Encode"), ft.dropdown.Option("Decode")])
        def action():
            raw = source.value or ""
            return quote(raw, safe="") if mode.value == "Encode" else unquote(raw)
        tool_screen("URL Encoder / Decoder", "Encode atau decode karakter URL.", [source, mode], "Proses", action)

    TOOL_ACTIONS = {
        "Text Analyzer": text_analyzer,
        "Word Counter": word_counter,
        "Text Cleaner": text_cleaner,
        "Case Converter": case_converter,
        "Text Comparator": text_comparator,
        "Duplicate Line Remover": duplicate_remover,
        "Hash Generator": hash_generator,
        "Hash Verification": hash_verification,
        "Base64 Encoder / Decoder": base64_tool,
        "JSON Formatter": json_formatter,
        "UUID Generator": uuid_generator,
        "URL Encoder / Decoder": url_tool,
    }

    def module_card(item):
        name, description, icon = item
        return ft.Container(
            content=ft.Row([
                ft.Container(content=ft.Icon(icon, color=BLUE, size=23),
                             width=46, height=46, bgcolor="#172943",
                             border_radius=13, alignment=ft.Alignment.CENTER),
                ft.Column([
                    ft.Text(name, size=14, weight=ft.FontWeight.BOLD, color=TEXT),
                    ft.Text(description, size=11, color=MUTED),
                ], spacing=3, expand=True),
                ft.Icon(ft.Icons.CHEVRON_RIGHT, color=MUTED),
            ], spacing=12, vertical_alignment=ft.CrossAxisAlignment.CENTER),
            padding=12, bgcolor=PANEL, border_radius=15, ink=True,
            on_click=lambda e, n=name: TOOL_ACTIONS[n]() if n in TOOL_ACTIONS else
                module_placeholder(n, description, icon)
        )

    def module_placeholder(name, description, icon):
        set_body([
            ft.Row([ft.IconButton(icon=ft.Icons.ARROW_BACK, on_click=lambda e: show_tools()),
                    heading(name, "Virzon Tools")], vertical_alignment=ft.CrossAxisAlignment.CENTER),
            panel(ft.Column([
                ft.Icon(icon, size=42, color=BLUE),
                ft.Text(name, size=18, weight=ft.FontWeight.BOLD),
                ft.Text(description, color=MUTED),
                ft.Divider(color="#2A3A50"),
                ft.Text("Modul ini dijadwalkan untuk tahap pengembangan berikutnya.", color=MUTED)
            ], spacing=12))
        ])

    def show_tools():
        set_body([heading("Semua Tools", "Pilih utilitas yang ingin digunakan."),
                  heading("Text Tools", "Pengolahan teks"), *[module_card(x) for x in TEXT_TOOLS],
                  heading("Developer Tools", "Utilitas teknis"), *[module_card(x) for x in DEV_TOOLS],
                  heading("Modul berikutnya", "Dalam roadmap"), *[module_card(x) for x in OTHER_MODULES]])

    def show_home():
        set_body([
            ft.Row([logo(), ft.Column([
                ft.Text("VIRZON", size=23, weight=ft.FontWeight.BOLD, color=TEXT),
                ft.Text(f"TOOLS  •  v{APP_VERSION}", size=11, color=BLUE, weight=ft.FontWeight.BOLD),
            ], spacing=2)], spacing=12, vertical_alignment=ft.CrossAxisAlignment.CENTER),
            heading("Smart Tools. All-in-One.", "Your everyday utility toolkit."),
            panel(ft.Column([
                ft.Text("Welcome to Virzon Tools", size=17, weight=ft.FontWeight.BOLD),
                ft.Text("Kumpulan utilitas praktis dalam satu aplikasi. Proses dilakukan secara lokal.",
                        size=13, color=MUTED),
            ], spacing=8), 18),
            heading("Text Tools", "Pengolahan teks"),
            *[module_card(x) for x in TEXT_TOOLS[:3]],
            heading("Developer Tools", "Utilitas teknis"),
            *[module_card(x) for x in DEV_TOOLS[:3]],
            make_button("Lihat Semua Tools", show_tools, ft.Icons.APPS),
        ])

    def show_settings():
        set_body([heading("Settings", "Pengaturan aplikasi"),
                  panel(ft.Column([
                      ft.Text("Tampilan", weight=ft.FontWeight.BOLD),
                      ft.Text("Dark Navy Premium", color=MUTED, size=13),
                      ft.Divider(color="#2A3A50"),
                      ft.Text("Versi aplikasi", weight=ft.FontWeight.BOLD),
                      ft.Text(f"Virzon Tools v{APP_VERSION}", color=MUTED, size=13),
                      ft.Divider(color="#2A3A50"),
                      ft.Text("Privasi", weight=ft.FontWeight.BOLD),
                      ft.Text("Fitur Text Tools dan Developer Tools memproses data secara lokal. "
                              "Teks yang dimasukkan tidak dikirim ke server.", color=MUTED, size=13),
                  ], spacing=10))])

    def show_about():
        set_body([
            ft.Container(content=logo(88), alignment=ft.Alignment.CENTER),
            ft.Text("VIRZON TOOLS", size=23, weight=ft.FontWeight.BOLD,
                    color=TEXT, text_align=ft.TextAlign.CENTER),
            ft.Text("Smart Tools. All-in-One.", color=BLUE, text_align=ft.TextAlign.CENTER),
            panel(ft.Column([
                ft.Text("Tentang Virzon", size=17, weight=ft.FontWeight.BOLD),
                ft.Text("Virzon adalah brand teknologi yang mengembangkan berbagai utilitas digital. "
                        "Virzon Tools merupakan aplikasi Android utility toolkit modular.",
                        size=13, color=MUTED),
                ft.Divider(color="#2A3A50"),
                ft.Text("Founder / Developer", weight=ft.FontWeight.BOLD),
                ft.Text("Malgath Cargeiros", color=MUTED, size=13),
                ft.Text("Website resmi", weight=ft.FontWeight.BOLD),
                ft.Text("https://virnophas.netlify.app/", color=BLUE, size=13),
                ft.Text(f"Version {APP_VERSION}", color=MUTED, size=12),
            ], spacing=9))
        ])

    def nav(label, icon, callback):
        return ft.Button(
            content=ft.Column([ft.Icon(icon, size=19), ft.Text(label, size=10)],
                              spacing=2, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
            on_click=lambda e: callback(), expand=True,
            style=ft.ButtonStyle(bgcolor="#172943", color=TEXT, padding=9,
                                 shape=ft.RoundedRectangleBorder(radius=12))
        )

    bottom = ft.Container(content=ft.Row([
        nav("Home", ft.Icons.HOME, show_home),
        nav("Tools", ft.Icons.APPS, show_tools),
        nav("Settings", ft.Icons.SETTINGS, show_settings),
        nav("About", ft.Icons.INFO_OUTLINE, show_about),
    ], spacing=7), padding=12, bgcolor="#0A1220",
        border=ft.Border.only(top=ft.BorderSide(1, "#26364A")))

    page.add(ft.Column([ft.Container(body, padding=20, expand=True), bottom],
                       spacing=0, expand=True))
    show_home()


ft.run(main)
