import base64, difflib, hashlib, json, re, uuid
from urllib.parse import quote, unquote
import flet as ft

NAVY, PANEL, BLUE = "#0B1424", "#121F33", "#168BFF"
TEXT, MUTED = "#F4F7FB", "#9AAAC0"
APP_VERSION = "0.4.1"

TEXT_TOOLS = [
    ("Text Analyzer", "Analisis karakter, kata, baris, dan paragraf.", ft.Icons.ANALYTICS),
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
OTHER = [
    ("File Tools", "Kelola dan periksa file.", ft.Icons.FOLDER_OPEN),
    ("Device Tools", "Informasi perangkat Android.", ft.Icons.SMARTPHONE),
    ("Security Tools", "Utilitas keamanan dasar.", ft.Icons.SHIELD),
    ("Project Tools", "Manajemen dan konfigurasi proyek.", ft.Icons.WORKSPACES),
]

def main(page: ft.Page):
    page.title = f"Virzon Tools v{APP_VERSION}"
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor, page.padding = NAVY, 0
    body = ft.Column(spacing=16, expand=True, scroll=ft.ScrollMode.AUTO)

    def set_body(items):
        body.controls = items
        page.update()

    def heading(title, sub=None):
        c = [ft.Text(title, size=23, weight=ft.FontWeight.BOLD, color=TEXT)]
        if sub:
            c.append(ft.Text(sub, size=13, color=MUTED))
        return ft.Column(c, spacing=4)

    def panel(content):
        return ft.Container(content=content, padding=16, bgcolor=PANEL, border_radius=16)

    def logo(size=52):
        return ft.Image(src="assets/virzon-symbol.png", width=size, height=size)

    def field(label, multi=False, lines=1):
        return ft.TextField(label=label, multiline=multi, min_lines=lines,
                            max_lines=None if multi else 1, text_size=13,
                            border_radius=10, border_color="#30435D",
                            focused_border_color=BLUE)

    def button(label, callback, icon=None):
        controls = ([ft.Icon(icon, size=17)] if icon else []) + [ft.Text(label)]
        return ft.Button(content=ft.Row(controls, tight=True, spacing=7),
                         on_click=lambda e: callback(),
                         style=ft.ButtonStyle(bgcolor=BLUE, color="white", padding=12,
                             shape=ft.RoundedRectangleBorder(radius=10)))

    def tool(title, desc, inputs, action):
        output = ft.TextField(label="Hasil", multiline=True, min_lines=4,
                              read_only=True, text_size=12)
        def execute():
            try:
                output.value = str(action())
            except Exception as exc:
                output.value = f"Terjadi kesalahan: {exc}"
            page.update()
        set_body([
            ft.Row([ft.IconButton(icon=ft.Icons.ARROW_BACK,
                                  on_click=lambda e: show_tools()),
                    heading(title, desc)],
                   vertical_alignment=ft.CrossAxisAlignment.CENTER),
            *inputs, button("Proses", execute, ft.Icons.PLAY_ARROW), output,
            ft.Text("Diproses secara lokal di perangkat.", size=11, color=MUTED)
        ])

    def text_analyzer():
        x = field("Masukkan teks", True, 5)
        def run():
            s = x.value or ""
            return (f"Karakter: {len(s)}\nTanpa spasi: {len(re.sub(r'\\s', '', s))}\n"
                    f"Kata: {len(re.findall(r'\\S+', s))}\nBaris: {len(s.splitlines())}\n"
                    f"Paragraf: {len([p for p in re.split(r'\\n\\s*\\n', s.strip()) if p]) if s.strip() else 0}")
        tool("Text Analyzer", "Statistik teks.", [x], run)

    def word_counter():
        x = field("Masukkan teks", True, 5)
        def run():
            s = x.value or ""
            return f"Kata: {len(re.findall(r'\\S+', s))}\nKarakter: {len(s)}\nTanpa spasi: {len(re.sub(r'\\s', '', s))}"
        tool("Word Counter", "Hitung kata dan karakter.", [x], run)

    def text_cleaner():
        x = field("Masukkan teks", True, 5)
        def run():
            lines = [re.sub(r"[ \t]+", " ", z).strip() for z in (x.value or "").splitlines()]
            return "\n".join(z for z in lines if z)
        tool("Text Cleaner", "Rapikan spasi dan baris kosong.", [x], run)

    def case_converter():
        x = field("Masukkan teks", True, 5)
        m = ft.Dropdown(label="Jenis konversi", value="UPPERCASE",
            options=[ft.dropdown.Option(v) for v in
                     ["UPPERCASE", "lowercase", "Title Case", "Sentence case", "Inversi"]])
        def run():
            s = x.value or ""
            return {"UPPERCASE": s.upper(), "lowercase": s.lower(),
                    "Title Case": s.title(), "Sentence case": s.capitalize(),
                    "Inversi": s.swapcase()}[m.value]
        tool("Case Converter", "Ubah kapitalisasi teks.", [x, m], run)

    def comparator():
        a, b = field("Teks pertama", True, 4), field("Teks kedua", True, 4)
        def run():
            d = difflib.unified_diff((a.value or "").splitlines(),
                (b.value or "").splitlines(), fromfile="Teks 1", tofile="Teks 2", lineterm="")
            result = "\n".join(d)
            return result or "Tidak ada perbedaan. Kedua teks identik."
        tool("Text Comparator", "Bandingkan dua teks.", [a, b], run)

    def duplicate_remover():
        x = field("Masukkan teks", True, 5)
        case = ft.Checkbox(label="Bedakan huruf besar dan kecil", value=False)
        def run():
            seen, out = set(), []
            for line in (x.value or "").splitlines():
                key = line if case.value else line.casefold()
                if key not in seen:
                    seen.add(key)
                    out.append(line)
            return "\n".join(out)
        tool("Duplicate Line Remover", "Hapus baris duplikat.", [x, case], run)

    def hash_generator():
        x = field("Teks yang akan di-hash", True, 3)
        m = ft.Dropdown(label="Algoritma", value="sha256",
            options=[ft.dropdown.Option(v) for v in ["md5", "sha1", "sha256", "sha512"]])
        def run():
            return f"{m.value.upper()}\n{hashlib.new(m.value, (x.value or '').encode()).hexdigest()}"
        tool("Hash Generator", "Buat nilai hash.", [x, m], run)

    def hash_verify():
        x, expected = field("Teks asli", True, 3), field("Hash pembanding")
        m = ft.Dropdown(label="Algoritma", value="sha256",
            options=[ft.dropdown.Option(v) for v in ["md5", "sha1", "sha256", "sha512"]])
        def run():
            actual = hashlib.new(m.value, (x.value or "").encode()).hexdigest()
            return f"Hash: {actual}\n" + ("COCOK" if expected.value and actual == expected.value.strip().lower() else "TIDAK COCOK")
        tool("Hash Verification", "Verifikasi hash teks.", [x, expected, m], run)

    def base64_tool():
        x = field("Teks / Base64", True, 4)
        m = ft.Dropdown(label="Mode", value="Encode",
                        options=[ft.dropdown.Option("Encode"), ft.dropdown.Option("Decode")])
        def run():
            s = x.value or ""
            return base64.b64encode(s.encode()).decode() if m.value == "Encode" else base64.b64decode(s.encode("ascii"), validate=True).decode("utf-8")
        tool("Base64 Encoder / Decoder", "Konversi Base64.", [x, m], run)

    def json_tool():
        x = field("JSON", True, 6)
        compact = ft.Checkbox(label="Compact JSON", value=False)
        def run():
            data = json.loads(x.value or "")
            return json.dumps(data, ensure_ascii=False,
                separators=(",", ":") if compact.value else None,
                indent=None if compact.value else 4)
        tool("JSON Formatter", "Format dan validasi JSON.", [x, compact], run)

    def uuid_tool():
        count = ft.Dropdown(label="Jumlah UUID", value="1",
            options=[ft.dropdown.Option(str(i)) for i in range(1, 21)])
        tool("UUID Generator", "Buat UUID versi 4.", [count],
             lambda: "\n".join(str(uuid.uuid4()) for _ in range(int(count.value))))

    def url_tool():
        x = field("Teks / URL", True, 4)
        m = ft.Dropdown(label="Mode", value="Encode",
                        options=[ft.dropdown.Option("Encode"), ft.dropdown.Option("Decode")])
        tool("URL Encoder / Decoder", "Encode atau decode URL.", [x, m],
             lambda: quote(x.value or "", safe="") if m.value == "Encode" else unquote(x.value or ""))

    actions = {
        "Text Analyzer": text_analyzer, "Word Counter": word_counter,
        "Text Cleaner": text_cleaner, "Case Converter": case_converter,
        "Text Comparator": comparator, "Duplicate Line Remover": duplicate_remover,
        "Hash Generator": hash_generator, "Hash Verification": hash_verify,
        "Base64 Encoder / Decoder": base64_tool, "JSON Formatter": json_tool,
        "UUID Generator": uuid_tool, "URL Encoder / Decoder": url_tool,
    }

    def card(item):
        name, desc, ico = item
        def open_item():
            actions[name]() if name in actions else placeholder(name, desc, ico)
        return ft.Container(
            content=ft.Row([
                ft.Container(ft.Icon(ico, color=BLUE, size=23), width=46, height=46,
                             bgcolor="#172943", border_radius=13,
                             alignment=ft.Alignment.CENTER),
                ft.Column([ft.Text(name, size=14, weight=ft.FontWeight.BOLD, color=TEXT),
                           ft.Text(desc, size=11, color=MUTED)], spacing=3, expand=True),
                ft.Icon(ft.Icons.CHEVRON_RIGHT, color=MUTED)
            ], spacing=12, vertical_alignment=ft.CrossAxisAlignment.CENTER),
            padding=12, bgcolor=PANEL, border_radius=15, ink=True,
            on_click=lambda e: open_item())

    def placeholder(name, desc, ico):
        set_body([ft.Row([ft.IconButton(icon=ft.Icons.ARROW_BACK,
                    on_click=lambda e: show_tools()), heading(name, "Virzon Tools")]),
                  panel(ft.Column([ft.Icon(ico, size=42, color=BLUE),
                    ft.Text(name, size=18, weight=ft.FontWeight.BOLD),
                    ft.Text(desc, color=MUTED),
                    ft.Text("Modul ini masuk roadmap pengembangan berikutnya.", color=MUTED)]))])

    def show_tools():
        set_body([heading("Semua Tools", "Pilih utilitas."),
                  heading("Text Tools"), *[card(x) for x in TEXT_TOOLS],
                  heading("Developer Tools"), *[card(x) for x in DEV_TOOLS],
                  heading("Modul berikutnya"), *[card(x) for x in OTHER]])

    def show_home():
        set_body([
            ft.Row([logo(), ft.Column([
                ft.Text("VIRZON", size=23, weight=ft.FontWeight.BOLD, color=TEXT),
                ft.Text(f"TOOLS • v{APP_VERSION}", size=11, color=BLUE,
                        weight=ft.FontWeight.BOLD)], spacing=2)],
                spacing=12, vertical_alignment=ft.CrossAxisAlignment.CENTER),
            heading("Smart Tools. All-in-One.", "Your everyday utility toolkit."),
            panel(ft.Column([ft.Text("Welcome to Virzon Tools", size=17, weight=ft.FontWeight.BOLD),
                ft.Text("Kumpulan utilitas praktis dalam satu aplikasi. Proses dilakukan secara lokal.",
                        size=13, color=MUTED)])),
            heading("Text Tools"), *[card(x) for x in TEXT_TOOLS[:3]],
            heading("Developer Tools"), *[card(x) for x in DEV_TOOLS[:3]],
            button("Lihat Semua Tools", show_tools, ft.Icons.APPS)])

    def show_settings():
        set_body([heading("Settings", "Pengaturan aplikasi"),
                  panel(ft.Column([ft.Text("Tampilan", weight=ft.FontWeight.BOLD),
                    ft.Text("Dark Navy Premium", color=MUTED),
                    ft.Divider(color="#2A3A50"),
                    ft.Text("Versi aplikasi", weight=ft.FontWeight.BOLD),
                    ft.Text(f"Virzon Tools v{APP_VERSION}", color=MUTED),
                    ft.Divider(color="#2A3A50"),
                    ft.Text("Privasi", weight=ft.FontWeight.BOLD),
                    ft.Text("Text Tools dan Developer Tools memproses data secara lokal.",
                            color=MUTED, size=13)]))])

    def show_about():
        set_body([ft.Container(content=logo(88), alignment=ft.Alignment.CENTER),
            ft.Text("VIRZON TOOLS", size=23, weight=ft.FontWeight.BOLD,
                    color=TEXT, text_align=ft.TextAlign.CENTER),
            ft.Text("Smart Tools. All-in-One.", color=BLUE, text_align=ft.TextAlign.CENTER),
            panel(ft.Column([ft.Text("Tentang Virzon", size=17, weight=ft.FontWeight.BOLD),
                ft.Text("Virzon Tools merupakan aplikasi Android utility toolkit modular.",
                        size=13, color=MUTED),
                ft.Divider(color="#2A3A50"),
                ft.Text("Founder / Developer", weight=ft.FontWeight.BOLD),
                ft.Text("Malgath Cargeiros", color=MUTED, size=13),
                ft.Text("Website resmi", weight=ft.FontWeight.BOLD),
                ft.Text("https://virnophas.netlify.app/", color=BLUE, size=13),
                ft.Text(f"Version {APP_VERSION}", color=MUTED, size=12)]))])

    def nav(label, ico, callback):
        return ft.Button(content=ft.Column([ft.Icon(ico, size=19), ft.Text(label, size=10)],
            spacing=2, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
            on_click=lambda e: callback(), expand=True,
            style=ft.ButtonStyle(bgcolor="#172943", color=TEXT, padding=9,
                shape=ft.RoundedRectangleBorder(radius=12)))

    bottom = ft.Container(ft.Row([
        nav("Home", ft.Icons.HOME, show_home),
        nav("Tools", ft.Icons.APPS, show_tools),
        nav("Settings", ft.Icons.SETTINGS, show_settings),
        nav("About", ft.Icons.INFO_OUTLINE, show_about)], spacing=7),
        padding=12, bgcolor="#0A1220",
        border=ft.Border.only(top=ft.BorderSide(1, "#26364A")))
    page.add(ft.Column([ft.Container(body, padding=20, expand=True), bottom],
                       spacing=0, expand=True))
    show_home()

ft.run(main)
