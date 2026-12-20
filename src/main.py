import base64
import difflib
import hashlib
import html
import hmac
import json
import re
import uuid
import unicodedata
from datetime import datetime, timezone
from urllib.parse import quote, unquote

import flet as ft

APP_VERSION = "0.5.2"
NAVY, PANEL, PANEL_ALT = "#0B1424", "#121F33", "#172943"
BLUE, TEXT, MUTED, BORDER = "#168BFF", "#F4F7FB", "#9AAAC0", "#26364A"

TEXT_TOOLS = [
    ("VIRZON TEXT STUDIO", "Editor teks advanced: format otomatis dan manual.", ft.Icons.EDIT_NOTE),
    ("Text Analyzer", "Analisis karakter, kata, baris, dan paragraf.", ft.Icons.ANALYTICS),
    ("Word Counter", "Hitung kata dan karakter.", ft.Icons.FORMAT_SIZE),
    ("Text Cleaner", "Rapikan spasi dan baris kosong.", ft.Icons.CLEANING_SERVICES),
    ("Case Converter", "Ubah kapitalisasi teks.", ft.Icons.TEXT_FIELDS),
    ("Text Comparator", "Bandingkan dua teks.", ft.Icons.COMPARE),
    ("Duplicate Line Remover", "Hapus baris yang berulang.", ft.Icons.FILTER_LIST),
    ("Line Sorter", "Urutkan baris A–Z atau Z–A.", ft.Icons.SORT_BY_ALPHA),
    ("Text Reverser", "Balik teks atau urutan setiap baris.", ft.Icons.SWAP_HORIZ),
    ("Link & Email Extractor", "Ambil tautan dan alamat email dari teks.", ft.Icons.LINK),
    ("Slug Generator", "Buat slug URL dari judul atau teks.", ft.Icons.TEXT_FIELDS),
]
DEV_TOOLS = [
    ("Hash Generator", "Buat hash MD5, SHA-1, SHA-256, dan SHA-512.", ft.Icons.FINGERPRINT),
    ("Hash Verification", "Cocokkan teks dengan hash pembanding.", ft.Icons.VERIFIED_USER),
    ("Base64 Encoder / Decoder", "Encode dan decode Base64.", ft.Icons.CODE),
    ("JSON Formatter", "Format dan validasi JSON.", ft.Icons.DATA_OBJECT),
    ("UUID Generator", "Buat UUID versi 4.", ft.Icons.TAG),
    ("URL Encoder / Decoder", "Encode dan decode karakter URL.", ft.Icons.LINK),
    ("HTML Encoder / Decoder", "Encode dan decode karakter HTML.", ft.Icons.CODE),
    ("Regex Tester", "Uji pola regular expression pada teks.", ft.Icons.FIND_IN_PAGE),
    ("Timestamp Converter", "Konversi Unix timestamp dan tanggal ISO.", ft.Icons.ACCESS_TIME),
    ("Color Converter", "Konversi kode warna HEX dan RGB.", ft.Icons.PALETTE),
]
CATEGORIES = [
    ("File Tools", "Informasi dan pengelolaan file.", ft.Icons.FOLDER_OPEN, "Segera hadir"),
    ("Developer Tools", "Utilitas teknis dan developer.", ft.Icons.CODE, "10 tools aktif"),
    ("Device Tools", "Informasi perangkat Android.", ft.Icons.SMARTPHONE, "Segera hadir"),
    ("Text Tools", "Analisis dan pengolahan teks.", ft.Icons.TEXT_FIELDS, "11 tools aktif"),
    ("Security Tools", "Utilitas keamanan dasar.", ft.Icons.SHIELD, "Segera hadir"),
    ("Project Tools", "Manajemen dan konfigurasi proyek.", ft.Icons.WORKSPACES, "Segera hadir"),
]

def main(page: ft.Page):
    page.title = "Virzon Tools"
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = NAVY
    page.padding = 0
    body = ft.Column(spacing=13, expand=True, scroll=ft.ScrollMode.AUTO)
    favorites, history = set(), []

    def all_tools():
        return TEXT_TOOLS + DEV_TOOLS

    def get_tool(name):
        return next((x for x in all_tools() if x[0] == name), None)

    def logo(size=43):
        # Pastikan file tersedia di src/assets/virzon-symbol.png
        return ft.Image(src="assets/virzon-symbol.png", width=size, height=size)

    def heading(title, subtitle=None):
        controls = [ft.Text(title, size=20, weight=ft.FontWeight.BOLD, color=TEXT)]
        if subtitle:
            controls.append(ft.Text(subtitle, size=11, color=MUTED))
        return ft.Column(controls, spacing=3)

    def set_body(items):
        body.controls = items
        page.update()

    def panel(content, padding=13):
        return ft.Container(content=content, padding=padding, bgcolor=PANEL, border_radius=14)

    def action_button(label, callback, icon=None):
        children = ([ft.Icon(icon, size=17)] if icon else []) + [ft.Text(label, size=12)]
        return ft.Button(
            content=ft.Row(children, tight=True, spacing=6),
            on_click=lambda e: callback(),
            style=ft.ButtonStyle(
                bgcolor=BLUE, color="white", padding=12,
                shape=ft.RoundedRectangleBorder(radius=10),
            ),
        )

    def field(label, multiline=False, lines=1):
        return ft.TextField(
            label=label, multiline=multiline, min_lines=lines,
            max_lines=None if multiline else 1, text_size=13,
            border_radius=10, border_color="#30435D",
            focused_border_color=BLUE,
        )

    def record(name):
        if name in history:
            history.remove(name)
        history.insert(0, name)
        del history[20:]

    def tool_screen(name, description, fields, action):
        record(name)
        result = ft.TextField(
            label="Hasil", multiline=True, min_lines=4, read_only=True,
            text_size=12, border_radius=10, border_color="#30435D",
        )

        def run():
            try:
                result.value = str(action())
            except Exception as exc:
                result.value = f"Input tidak dapat diproses.\nDetail: {exc}"
            page.update()

        def toggle():
            if name in favorites:
                favorites.remove(name)
            else:
                favorites.add(name)
            open_tool(name)

        set_body([
            ft.Row([
                ft.IconButton(icon=ft.Icons.ARROW_BACK, icon_color=TEXT,
                              on_click=lambda e: show_tools()),
                ft.Column([
                    ft.Text(name, size=16, weight=ft.FontWeight.BOLD, color=TEXT),
                    ft.Text(description, size=10, color=MUTED),
                ], spacing=2, expand=True),
                ft.IconButton(
                    icon=ft.Icons.STAR if name in favorites else ft.Icons.STAR_BORDER,
                    icon_color="#FFC857" if name in favorites else MUTED,
                    tooltip="Favorit", on_click=lambda e: toggle(),
                ),
            ], vertical_alignment=ft.CrossAxisAlignment.CENTER),
            *fields,
            action_button("Proses", run, ft.Icons.PLAY_ARROW),
            result,
            ft.Text("Pemrosesan dilakukan secara lokal di perangkat.", size=10, color=MUTED),
        ])

    # Text Tools
    def text_analyzer():
        x = field("Masukkan teks", True, 5)
        def run():
            s = x.value or ""
            paragraphs = [p for p in re.split(r"\n\s*\n", s.strip()) if p] if s.strip() else []
            return (f"Karakter termasuk spasi: {len(s)}\nKarakter tanpa spasi: {len(re.sub(r'\s', '', s))}\n"
                    f"Kata: {len(re.findall(r'\S+', s))}\nBaris: {len(s.splitlines()) if s else 0}\n"
                    f"Paragraf: {len(paragraphs)}")
        tool_screen("Text Analyzer", "Statistik lengkap teks.", [x], run)

    def word_counter():
        x = field("Masukkan teks", True, 5)
        def run():
            s = x.value or ""
            return f"Kata: {len(re.findall(r'\S+', s))}\nKarakter: {len(s)}\nTanpa spasi: {len(re.sub(r'\s', '', s))}"
        tool_screen("Word Counter", "Hitung kata dan karakter.", [x], run)

    def text_cleaner():
        x = field("Masukkan teks", True, 5)
        remove_empty = ft.Checkbox(label="Hapus baris kosong", value=True)
        def run():
            lines = [re.sub(r"[ \t]+", " ", line).strip() for line in (x.value or "").splitlines()]
            if remove_empty.value:
                lines = [line for line in lines if line]
            return "\n".join(lines)
        tool_screen("Text Cleaner", "Rapikan spasi dan baris kosong.", [x, remove_empty], run)

    def case_converter():
        x = field("Masukkan teks", True, 5)
        mode = ft.Dropdown(label="Jenis konversi", value="UPPERCASE",
            options=[ft.dropdown.Option(v) for v in ["UPPERCASE", "lowercase", "Title Case", "Sentence case", "Inversi"]])
        def run():
            s = x.value or ""
            return {"UPPERCASE": s.upper(), "lowercase": s.lower(), "Title Case": s.title(),
                    "Sentence case": s.capitalize(), "Inversi": s.swapcase()}.get(mode.value, s)
        tool_screen("Case Converter", "Ubah format huruf.", [x, mode], run)

    def text_comparator():
        a, b = field("Teks pertama", True, 4), field("Teks kedua", True, 4)
        def run():
            diff = list(difflib.unified_diff((a.value or "").splitlines(), (b.value or "").splitlines(),
                                             fromfile="Teks 1", tofile="Teks 2", lineterm=""))
            return "\n".join(diff) if diff else "Tidak ada perbedaan. Kedua teks identik."
        tool_screen("Text Comparator", "Bandingkan dua teks baris demi baris.", [a, b], run)

    def duplicate_remover():
        x = field("Masukkan teks", True, 5)
        sensitive = ft.Checkbox(label="Bedakan huruf besar dan kecil", value=False)
        def run():
            seen, output = set(), []
            for line in (x.value or "").splitlines():
                key = line if sensitive.value else line.casefold()
                if key not in seen:
                    seen.add(key)
                    output.append(line)
            return "\n".join(output)
        tool_screen("Duplicate Line Remover", "Hapus baris duplikat.", [x, sensitive], run)

    # VIRZON TEXT STUDIO — automatic presets and manual mixed formatting.
    def text_studio():
        source = field("Tulis atau tempel teks di sini", True, 6)
        preset = ft.Dropdown(label="Format otomatis (seluruh teks)", value="Normal", options=[
            ft.dropdown.Option(v) for v in ["Normal", "Bold", "Italic", "Bold Italic", "Monospace", "Strikethrough"]
        ])
        start = ft.TextField(label="Mulai (indeks)", value="0", expand=True)
        end = ft.TextField(label="Akhir (indeks, tidak termasuk)", value="0", expand=True)
        target_text = field("Teks/kata tertentu yang ingin diformat")
        manual_style = ft.Dropdown(label="Format manual", value="Bold", options=[
            ft.dropdown.Option(v) for v in ["Bold", "Italic", "Bold Italic", "Monospace", "Strikethrough", "Normal"]
        ])
        output_unicode = ft.TextField(label="Hasil Unicode", multiline=True, min_lines=4, read_only=True, text_size=12)
        output_markup = ft.TextField(label="Hasil markup WhatsApp / Telegram", multiline=True, min_lines=4, read_only=True, text_size=12)
        status = ft.Text("Masukkan teks untuk memulai. Indeks dimulai dari 0.", size=10, color=MUTED)
        current = {"unicode": "", "markup": "", "spans": []}

        def stylize_char(ch, style):
            def mapped(chars, offset):
                alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
                return dict(zip(alphabet, chars))
            bold = mapped("𝐀𝐁𝐂𝐃𝐄𝐅𝐆𝐇𝐈𝐉𝐊𝐋𝐌𝐍𝐎𝐏𝐐𝐑𝐒𝐓𝐔𝐕𝐖𝐗𝐘𝐙𝐚𝐛𝐜𝐝𝐞𝐟𝐠𝐡𝐢𝐣𝐤𝐥𝐦𝐧𝐨𝐩𝐪𝐫𝐬𝐭𝐮𝐯𝐰𝐱𝐲𝐳𝟎𝟏𝟐𝟑𝟒𝟓𝟔𝟕𝟖𝟗", 0)
            italic = mapped("𝐴𝐵𝐶𝐷𝐸𝐹𝐺𝐻𝐼𝐽𝐾𝐿𝑀𝑁𝑂𝑃𝑄𝑅𝑆𝑇𝑈𝑉𝑊𝑋𝑌𝑍𝑎𝑏𝑐𝑑𝑒𝑓𝑔ℎ𝑖𝑗𝑘𝑙𝑚𝑛𝑜𝑝𝑞𝑟𝑠𝑡𝑢𝑣𝑤𝑥𝑦𝑧0123456789", 0)
            bolditalic = mapped("𝑨𝑩𝑪𝑫𝑬𝑭𝑮𝑯𝑰𝑱𝑲𝑳𝑴𝑵𝑶𝑷𝑸𝑹𝑺𝑻𝑼𝑽𝑾𝑿𝒀𝒁𝒂𝒃𝒄𝒅𝒆𝒇𝒈𝒉𝒊𝒋𝒌𝒍𝒎𝒏𝒐𝒑𝒒𝒓𝒔𝒕𝒖𝒗𝒘𝒙𝒚𝒛0123456789", 0)
            mono = mapped("𝙰𝙱𝙲𝙳𝙴𝙵𝙶𝙷𝙸𝙹𝙺𝙻𝙼𝙽𝙾𝙿𝚀𝚁𝚂𝚃𝚄𝚅𝚆𝚇𝚈𝚉𝚊𝚋𝚌𝚍𝚎𝚏𝚐𝚑𝚒𝚓𝚔𝚕𝚖𝚗𝚘𝚙𝚚𝚛𝚜𝚝𝚞𝚟𝚠𝚡𝚢𝚣0123456789", 0)
            table = {"Bold": bold, "Italic": italic, "Bold Italic": bolditalic, "Monospace": mono}
            if style == "Strikethrough": return ch + "\u0336" if ch != "\n" else ch
            return table.get(style, {}).get(ch, ch)

        def markup_wrap(value, style):
            if style == "Bold": return f"*{value}*"
            if style == "Italic": return f"_{value}_"
            if style == "Bold Italic": return f"_*{value}*_"
            if style == "Monospace": return f"`{value}`"
            if style == "Strikethrough": return f"~{value}~"
            return value

        def render():
            raw = source.value or ""
            spans = sorted(current["spans"], key=lambda x: x[0])
            u_parts, m_parts, pos = [], [], 0
            for a, b, style in spans:
                a, b = max(pos, a), min(len(raw), b)
                if a > pos:
                    u_parts.append(raw[pos:a]); m_parts.append(raw[pos:a])
                chunk = raw[a:b]
                u_parts.append("".join(stylize_char(c, style) for c in chunk))
                m_parts.append(markup_wrap(chunk, style))
                pos = b
            if pos < len(raw):
                u_parts.append(raw[pos:]); m_parts.append(raw[pos:])
            current["unicode"] = "".join(u_parts)
            current["markup"] = "".join(m_parts)
            output_unicode.value = current["unicode"]
            output_markup.value = current["markup"]
            page.update()

        def automatic():
            raw = source.value or ""
            current["spans"] = [] if preset.value == "Normal" or not raw else [(0, len(raw), preset.value)]
            render()
            status.value = f"Format otomatis diterapkan: {preset.value}. Kamu masih bisa menambahkan format manual."
            page.update()

        def manual():
            raw = source.value or ""
            try:
                a, b = int(start.value or "0"), int(end.value or "0")
                if a < 0 or b > len(raw) or a >= b:
                    raise ValueError
            except ValueError:
                status.value = f"Rentang tidak valid. Gunakan 0 sampai {len(raw)} dan pastikan indeks mulai lebih kecil dari akhir."
                page.update(); return
            # Replace overlapping spans to keep formatting predictable.
            kept = []
            for x, y, st in current["spans"]:
                if y <= a or x >= b: kept.append((x, y, st))
                else:
                    if x < a: kept.append((x, a, st))
                    if y > b: kept.append((b, y, st))
            if manual_style.value != "Normal": kept.append((a, b, manual_style.value))
            current["spans"] = sorted(kept, key=lambda x: x[0])
            render()
            status.value = f"Format {manual_style.value} diterapkan pada indeks {a}–{b}. Format bagian lain tetap dipertahankan."
            page.update()

        def select_by_text():
            raw = source.value or ""
            needle = target_text.value or ""
            if not needle:
                status.value = "Isi teks/kata yang ingin diformat terlebih dahulu."
                page.update()
                return
            a = raw.find(needle)
            if a < 0:
                status.value = "Teks yang dicari tidak ditemukan. Periksa kembali ejaan dan spasi."
                page.update()
                return
            start.value, end.value = str(a), str(a + len(needle))
            manual()

        def reset():
            current["spans"] = []
            render()
            status.value = "Semua format dihapus."
            page.update()

        set_body([
            ft.Row([ft.IconButton(icon=ft.Icons.ARROW_BACK, icon_color=TEXT, on_click=lambda e: show_category("Text Tools")),
                    heading("VIRZON TEXT STUDIO", "Advanced text formatting · Automatic + Manual")], vertical_alignment=ft.CrossAxisAlignment.CENTER),
            panel(ft.Column([
                ft.Text("1. Editor teks", weight=ft.FontWeight.BOLD, size=12), source,
                ft.Text("2. Format otomatis", weight=ft.FontWeight.BOLD, size=12), preset,
                action_button("Terapkan ke seluruh teks", automatic, ft.Icons.AUTO_FIX_HIGH),
                ft.Divider(color=BORDER),
                ft.Text("3. Format manual pada bagian tertentu", weight=ft.FontWeight.BOLD, size=12),
                ft.Text("Cara mudah: masukkan kata atau kalimat yang ingin diformat. Cara presisi: gunakan indeks karakter di bawah.", size=10, color=MUTED),
                target_text,
                ft.Row([manual_style, action_button("Format teks yang dicari", select_by_text, ft.Icons.FORMAT_BOLD)], spacing=8, vertical_alignment=ft.CrossAxisAlignment.CENTER),
                ft.Text("Atau tentukan rentang karakter secara manual (indeks akhir tidak termasuk).", size=9, color=MUTED),
                ft.Row([start, end], spacing=8),
                action_button("Terapkan ke bagian terpilih", manual, ft.Icons.FORMAT_BOLD),
                ft.Text("4. Preview hasil", weight=ft.FontWeight.BOLD, size=12), output_unicode,
                output_markup,
                ft.Row([action_button("Reset format", reset, ft.Icons.RESTART_ALT)], wrap=True),
                status,
                ft.Text("Unicode menampilkan gaya huruf secara langsung. Markup menggunakan penanda yang diproses aplikasi tujuan. Dukungan karakter dan markup dapat berbeda antarplatform.", size=9, color=MUTED),
            ], spacing=9), 12),
        ])

    def line_sorter():
        x = field("Masukkan daftar/baris teks", True, 5)
        order = ft.Dropdown(label="Urutan", value="A–Z", options=[ft.dropdown.Option("A–Z"), ft.dropdown.Option("Z–A")])
        unique = ft.Checkbox(label="Hapus baris duplikat", value=False)
        def run():
            lines = (x.value or "").splitlines()
            if unique.value:
                seen, clean = set(), []
                for line in lines:
                    key = line.casefold()
                    if key not in seen:
                        seen.add(key); clean.append(line)
                lines = clean
            lines = sorted(lines, key=str.casefold, reverse=(order.value == "Z–A"))
            return "\n".join(lines)
        tool_screen("Line Sorter", "Urutkan baris teks secara alfabetis.", [x, order, unique], run)

    def text_reverser():
        x = field("Masukkan teks", True, 5)
        mode = ft.Dropdown(label="Mode", value="Balik seluruh teks", options=[ft.dropdown.Option("Balik seluruh teks"), ft.dropdown.Option("Balik setiap baris")])
        def run():
            raw = x.value or ""
            if mode.value == "Balik setiap baris":
                return "\n".join(line[::-1] for line in raw.splitlines())
            return raw[::-1]
        tool_screen("Text Reverser", "Balik urutan karakter teks.", [x, mode], run)

    def link_email_extractor():
        x = field("Tempel teks sumber", True, 6)
        def run():
            raw = x.value or ""
            urls = re.findall(r"https?://[^\s<>\"']+|www\.[^\s<>\"']+", raw, flags=re.I)
            emails = re.findall(r"[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}", raw, flags=re.I)
            urls = list(dict.fromkeys(urls)); emails = list(dict.fromkeys(emails))
            return "LINK:\n" + ("\n".join(urls) if urls else "Tidak ditemukan") + "\n\nEMAIL:\n" + ("\n".join(emails) if emails else "Tidak ditemukan")
        tool_screen("Link & Email Extractor", "Ekstrak URL dan email dari teks.", [x], run)

    def slug_generator():
        x = field("Judul atau teks")
        def run():
            raw = unicodedata.normalize("NFKD", x.value or "").encode("ascii", "ignore").decode("ascii")
            raw = re.sub(r"[^a-zA-Z0-9]+", "-", raw.lower()).strip("-")
            return raw or "Slug kosong: masukkan teks terlebih dahulu."
        tool_screen("Slug Generator", "Buat slug yang ramah URL.", [x], run)

    # Developer Tools
    def hash_generator():
        x = field("Teks yang akan di-hash", True, 3)
        alg = ft.Dropdown(label="Algoritma", value="sha256",
            options=[ft.dropdown.Option(v) for v in ["md5", "sha1", "sha256", "sha512"]])
        def run():
            digest = hashlib.new(alg.value, (x.value or "").encode("utf-8")).hexdigest()
            return f"{alg.value.upper()}\n{digest}"
        tool_screen("Hash Generator", "Buat nilai hash dari teks.", [x, alg], run)

    def hash_verification():
        x, expected = field("Teks asli", True, 3), field("Hash pembanding")
        alg = ft.Dropdown(label="Algoritma", value="sha256",
            options=[ft.dropdown.Option(v) for v in ["md5", "sha1", "sha256", "sha512"]])
        def run():
            actual = hashlib.new(alg.value, (x.value or "").encode("utf-8")).hexdigest()
            target = (expected.value or "").strip().lower()
            if not target:
                return "Masukkan hash pembanding terlebih dahulu."
            status = "COCOK — hash sesuai." if hmac.compare_digest(actual, target) else "TIDAK COCOK — hash berbeda."
            return f"Hash hasil:\n{actual}\n\n{status}"
        tool_screen("Hash Verification", "Verifikasi hash teks.", [x, expected, alg], run)

    def base64_tool():
        x = field("Teks / Base64", True, 4)
        mode = ft.Dropdown(label="Mode", value="Encode",
            options=[ft.dropdown.Option("Encode"), ft.dropdown.Option("Decode")])
        def run():
            s = x.value or ""
            if mode.value == "Encode":
                return base64.b64encode(s.encode("utf-8")).decode("ascii")
            return base64.b64decode(s.encode("ascii"), validate=True).decode("utf-8")
        tool_screen("Base64 Encoder / Decoder", "Konversi teks dan Base64.", [x, mode], run)

    def json_formatter():
        x = field("JSON", True, 6)
        compact = ft.Checkbox(label="Compact JSON (satu baris)", value=False)
        def run():
            data = json.loads(x.value or "")
            return json.dumps(data, ensure_ascii=False,
                              separators=(",", ":") if compact.value else None,
                              indent=None if compact.value else 4)
        tool_screen("JSON Formatter", "Format dan validasi JSON.", [x, compact], run)

    def uuid_generator():
        count = ft.Dropdown(label="Jumlah UUID", value="1",
            options=[ft.dropdown.Option(str(v)) for v in range(1, 21)])
        def run():
            return "\n".join(str(uuid.uuid4()) for _ in range(int(count.value)))
        tool_screen("UUID Generator", "Buat UUID versi 4.", [count], run)

    def url_tool():
        x = field("Teks / URL", True, 4)
        mode = ft.Dropdown(label="Mode", value="Encode",
            options=[ft.dropdown.Option("Encode"), ft.dropdown.Option("Decode")])
        def run():
            s = x.value or ""
            return quote(s, safe="") if mode.value == "Encode" else unquote(s)
        tool_screen("URL Encoder / Decoder", "Encode atau decode karakter URL.", [x, mode], run)

    def html_tool():
        x = field("Teks / HTML", True, 5)
        mode = ft.Dropdown(label="Mode", value="Encode", options=[ft.dropdown.Option("Encode"), ft.dropdown.Option("Decode")])
        def run():
            return html.escape(x.value or "", quote=True) if mode.value == "Encode" else html.unescape(x.value or "")
        tool_screen("HTML Encoder / Decoder", "Encode dan decode entitas HTML.", [x, mode], run)

    def regex_tester():
        pattern = field("Pola regex")
        sample = field("Teks yang diuji", True, 5)
        ignore_case = ft.Checkbox(label="Abaikan huruf besar/kecil", value=False)
        def run():
            if not (pattern.value or "").strip():
                return "Masukkan pola regex terlebih dahulu."
            flags = re.IGNORECASE if ignore_case.value else 0
            matches = list(re.finditer(pattern.value, sample.value or "", flags))
            if not matches:
                return "Tidak ada kecocokan. Pola valid, tetapi tidak menemukan hasil."
            return "\n".join(f"{i}. {m.group(0)} (indeks {m.start()}–{m.end()})" for i, m in enumerate(matches, 1))
        tool_screen("Regex Tester", "Uji pola regex dan lihat posisi kecocokan.", [pattern, sample, ignore_case], run)

    def timestamp_converter():
        x = field("Unix timestamp atau tanggal ISO 8601", True, 2)
        mode = ft.Dropdown(label="Konversi", value="Timestamp → Tanggal UTC", options=[ft.dropdown.Option("Timestamp → Tanggal UTC"), ft.dropdown.Option("Tanggal ISO → Timestamp")])
        def run():
            value = (x.value or "").strip()
            if not value: return "Masukkan nilai terlebih dahulu."
            if mode.value == "Timestamp → Tanggal UTC":
                number = float(value)
                if abs(number) >= 1e12: number /= 1000
                return datetime.fromtimestamp(number, timezone.utc).isoformat()
            dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
            if dt.tzinfo is None: dt = dt.replace(tzinfo=timezone.utc)
            return str(int(dt.timestamp()))
        tool_screen("Timestamp Converter", "Konversi timestamp detik/milidetik dan ISO 8601.", [x, mode], run)

    def color_converter():
        x = field("Kode warna HEX atau RGB", False)
        mode = ft.Dropdown(label="Input", value="HEX", options=[ft.dropdown.Option("HEX"), ft.dropdown.Option("RGB")])
        def run():
            value = (x.value or "").strip()
            if mode.value == "HEX":
                value = value.lstrip("#")
                if len(value) == 3: value = "".join(c * 2 for c in value)
                if not re.fullmatch(r"[0-9a-fA-F]{6}", value): return "Format HEX tidak valid. Contoh: #168BFF"
                r, g, b = (int(value[i:i+2], 16) for i in (0, 2, 4))
                return f"HEX: #{value.upper()}\nRGB: {r}, {g}, {b}\nCSS: rgb({r}, {g}, {b})"
            nums = [int(v.strip()) for v in value.replace("rgb(", "").replace(")", "").split(",")]
            if len(nums) != 3 or any(v < 0 or v > 255 for v in nums): return "RGB harus berisi tiga angka 0–255."
            return f"RGB: {nums[0]}, {nums[1]}, {nums[2]}\nHEX: #{''.join(f'{v:02X}' for v in nums)}"
        tool_screen("Color Converter", "Konversi warna HEX dan RGB.", [x, mode], run)

    ACTIONS = {
        "VIRZON TEXT STUDIO": text_studio,
        "Text Analyzer": text_analyzer, "Word Counter": word_counter,
        "Text Cleaner": text_cleaner, "Case Converter": case_converter,
        "Text Comparator": text_comparator, "Duplicate Line Remover": duplicate_remover,
        "Line Sorter": line_sorter, "Text Reverser": text_reverser,
        "Link & Email Extractor": link_email_extractor, "Slug Generator": slug_generator,
        "Hash Generator": hash_generator, "Hash Verification": hash_verification,
        "Base64 Encoder / Decoder": base64_tool, "JSON Formatter": json_formatter,
        "UUID Generator": uuid_generator, "URL Encoder / Decoder": url_tool,
        "HTML Encoder / Decoder": html_tool, "Regex Tester": regex_tester,
        "Timestamp Converter": timestamp_converter, "Color Converter": color_converter,
    }

    def open_tool(name):
        item = get_tool(name)
        if item and name in ACTIONS:
            ACTIONS[name]()
        else:
            placeholder(name)

    def tool_row(item):
        name, description, icon = item
        def star():
            favorites.discard(name) if name in favorites else favorites.add(name)
            show_tools()
        return ft.Container(
            content=ft.Row([
                ft.Container(ft.Icon(icon, color=BLUE, size=20), width=39, height=39,
                             bgcolor=PANEL_ALT, border_radius=10, alignment=ft.Alignment.CENTER),
                ft.Column([
                    ft.Text(name, size=12, weight=ft.FontWeight.BOLD, color=TEXT),
                    ft.Text(description, size=10, color=MUTED),
                ], spacing=2, expand=True),
                ft.IconButton(icon=ft.Icons.STAR if name in favorites else ft.Icons.STAR_BORDER,
                              icon_color="#FFC857" if name in favorites else MUTED,
                              icon_size=18, on_click=lambda e: star()),
                ft.Icon(ft.Icons.CHEVRON_RIGHT, color=MUTED, size=17),
            ], spacing=8, vertical_alignment=ft.CrossAxisAlignment.CENTER),
            padding=8, bgcolor=PANEL, border_radius=12, ink=True,
            on_click=lambda e, n=name: open_tool(n),
        )

    def category_card(item):
        name, description, icon, status = item
        return ft.Container(
            content=ft.Column([
                ft.Row([ft.Icon(icon, color=BLUE, size=21),
                        ft.Icon(ft.Icons.CHEVRON_RIGHT, color=MUTED, size=16)],
                       alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                ft.Text(name, size=12, weight=ft.FontWeight.BOLD, color=TEXT),
                ft.Text(description, size=9, color=MUTED),
                ft.Text(status, size=9, color=BLUE),
            ], spacing=5),
            padding=11, bgcolor=PANEL, border_radius=13, expand=True, ink=True,
            on_click=lambda e, n=name: show_category(n),
        )

    def category_grid():
        # Full-width cards avoid nested Row/expand layout issues on narrow Android screens.
        return ft.Column([category_card(x) for x in CATEGORIES], spacing=8)

    def show_category(name):
        items = TEXT_TOOLS if name == "Text Tools" else DEV_TOOLS if name == "Developer Tools" else None
        if items is None:
            placeholder(name)
            return
        set_body([
            ft.Row([ft.IconButton(icon=ft.Icons.ARROW_BACK, icon_color=TEXT,
                                  on_click=lambda e: show_home()),
                    heading(name, "Pilih utilitas yang ingin digunakan.")],
                   vertical_alignment=ft.CrossAxisAlignment.CENTER),
            *[tool_row(x) for x in items],
        ])

    def placeholder(name):
        item = next((x for x in CATEGORIES if x[0] == name), None)
        icon = item[2] if item else ft.Icons.CONSTRUCTION
        description = item[1] if item else "Modul Virzon Tools"
        set_body([
            ft.Row([ft.IconButton(icon=ft.Icons.ARROW_BACK, icon_color=TEXT,
                                  on_click=lambda e: show_home()),
                    heading(name, "Virzon Tools")],
                   vertical_alignment=ft.CrossAxisAlignment.CENTER),
            panel(ft.Column([
                ft.Icon(icon, size=38, color=BLUE),
                ft.Text(name, size=16, weight=ft.FontWeight.BOLD),
                ft.Text(description, size=11, color=MUTED),
                ft.Divider(color=BORDER),
                ft.Text("Modul ini belum tersedia pada versi 0.5.2.", size=11, weight=ft.FontWeight.BOLD),
                ft.Text("Fitur akan ditambahkan setelah implementasi dan pengujian selesai.",
                        size=10, color=MUTED),
            ], spacing=9)),
        ])

    def show_search(query):
        q = query.casefold().strip()
        matches = [x for x in all_tools() if q in x[0].casefold() or q in x[1].casefold()]
        controls = [heading("Hasil Pencarian", f'{len(matches)} hasil untuk "{query}"')]
        controls.extend(tool_row(x) for x in matches)
        if not matches:
            controls.append(panel(ft.Text("Tidak ada tools yang cocok.", color=MUTED, size=11)))
        set_body(controls)

    def show_home():
        search = ft.TextField(
            hint_text="Cari tools...", prefix_icon=ft.Icons.SEARCH,
            text_size=12, height=44, border_radius=11,
            border_color="#30435D", focused_border_color=BLUE,
            on_submit=lambda e: show_search((e.control.value or "").strip())
            if (e.control.value or "").strip() else show_home(),
        )
        favs = [x for x in all_tools() if x[0] in favorites]
        recent = [get_tool(n) for n in history[:2]]
        recent = [x for x in recent if x]
        controls = [
            ft.Row([
                logo(43),
                ft.Column([
                    ft.Text("VIRZON TOOLS", size=17, weight=ft.FontWeight.BOLD, color=TEXT),
                    ft.Text(f"SMART TOOLS  •  v{APP_VERSION}", size=9, color=BLUE,
                            weight=ft.FontWeight.BOLD),
                ], spacing=1, expand=True),
                ft.IconButton(icon=ft.Icons.SETTINGS_OUTLINED, icon_color=MUTED,
                              on_click=lambda e: show_settings()),
            ], vertical_alignment=ft.CrossAxisAlignment.CENTER),
            ft.Text("Smart Tools. All-in-One.", size=17, weight=ft.FontWeight.BOLD, color=TEXT),
            ft.Text("Utilitas praktis dalam satu aplikasi.", size=10, color=MUTED),
            search,
            ft.Container(content=ft.Row([
                ft.Container(ft.Icon(ft.Icons.EDIT_NOTE, color=BLUE, size=25), width=42, height=42,
                             bgcolor=PANEL_ALT, border_radius=11, alignment=ft.Alignment.CENTER),
                ft.Column([ft.Text("VIRZON TEXT STUDIO", size=12, weight=ft.FontWeight.BOLD),
                           ft.Text("Buat teks dengan format campuran otomatis dan manual.", size=9, color=MUTED)],
                          spacing=2, expand=True),
                ft.Icon(ft.Icons.CHEVRON_RIGHT, color=MUTED),
            ], spacing=9), padding=11, bgcolor=PANEL, border_radius=14, ink=True,
               on_click=lambda e: open_tool("VIRZON TEXT STUDIO")),
            ft.Row([heading("Favorites", "Akses cepat ke tools pilihanmu"),
                    ft.TextButton("Lihat semua", on_click=lambda e: show_favorites())],
                   alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                   vertical_alignment=ft.CrossAxisAlignment.CENTER),
        ]
        if favs:
            controls.extend(tool_row(x) for x in favs[:3])
        else:
            controls.append(panel(ft.Row([
                ft.Icon(ft.Icons.STAR_BORDER, color=BLUE, size=22),
                ft.Column([
                    ft.Text("Belum ada favorit", size=11, weight=ft.FontWeight.BOLD),
                    ft.Text("Tekan ikon bintang pada tools untuk menyimpannya di sini.",
                            size=9, color=MUTED),
                ], spacing=2, expand=True),
            ], spacing=9), 11))
        controls += [heading("Kategori Tools", "Jelajahi utilitas berdasarkan kategori"), category_grid(),
                     ft.Row([heading("Baru digunakan", "Riwayat sesi ini"),
                             ft.TextButton("Lihat semua", on_click=lambda e: show_history())],
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER)]
        controls.extend(tool_row(x) for x in recent)
        if not recent:
            controls.append(ft.Text("Belum ada aktivitas.", size=10, color=MUTED))
        set_body(controls)

    def show_tools():
        controls = [heading("Semua Tools", "Pilih kategori atau langsung buka utilitas."),
                    heading("Kategori", "Buka kelompok tools yang kamu butuhkan."), category_grid(),
                    heading("Text Tools", f"{len(TEXT_TOOLS)} utilitas pengolahan teks")]
        controls.extend(tool_row(x) for x in TEXT_TOOLS)
        controls.append(heading("Developer Tools", f"{len(DEV_TOOLS)} utilitas developer"))
        controls.extend(tool_row(x) for x in DEV_TOOLS)
        set_body(controls)

    def show_favorites():
        items = [x for x in all_tools() if x[0] in favorites]
        controls = [heading("Favorites", "Tools yang kamu tandai sebagai favorit.")]
        if items:
            controls.extend(tool_row(x) for x in items)
        else:
            controls.append(panel(ft.Column([
                ft.Icon(ft.Icons.STAR_BORDER, size=32, color=BLUE),
                ft.Text("Belum ada tools favorit.", weight=ft.FontWeight.BOLD, size=12),
                ft.Text("Buka kategori Tools lalu tekan ikon bintang.",
                        size=10, color=MUTED),
            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=7)))
        set_body(controls)

    def show_history():
        items = [get_tool(n) for n in history]
        items = [x for x in items if x]
        controls = [ft.Row([
            heading("History", "Tools yang dibuka selama sesi ini."),
            ft.TextButton("Hapus", on_click=lambda e: clear_history()),
        ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
           vertical_alignment=ft.CrossAxisAlignment.CENTER)]
        controls.extend(tool_row(x) for x in items)
        if not items:
            controls.append(ft.Text("Riwayat masih kosong.", size=10, color=MUTED))
        set_body(controls)

    def clear_history():
        history.clear()
        show_history()

    def show_settings():
        set_body([
            heading("Settings", "Pengaturan aplikasi"),
            panel(ft.Column([
                ft.Text("Tampilan", weight=ft.FontWeight.BOLD, size=12),
                ft.Text("Dark Navy Premium · Hybrid · Balanced", color=MUTED, size=10),
                ft.Divider(color=BORDER),
                ft.Text("Versi aplikasi", weight=ft.FontWeight.BOLD, size=12),
                ft.Text(f"Virzon Tools v{APP_VERSION}", color=MUTED, size=10),
                ft.Divider(color=BORDER),
                ft.Text("Tentang Virzon", weight=ft.FontWeight.BOLD, size=12),
                ft.Text("Founder / Developer: Malgath Cargeiros", color=MUTED, size=10),
                ft.Text("Smart Tools. All-in-One.", color=BLUE, size=10),
                ft.Text("https://virnophas.netlify.app/", color=MUTED, size=10),
                ft.Divider(color=BORDER),
                ft.Text("Catatan", weight=ft.FontWeight.BOLD, size=12),
                ft.Text("Favorites dan History pada v0.4.2 masih tersimpan selama aplikasi berjalan. "
                        "Data kembali kosong setelah aplikasi ditutup.", color=MUTED, size=10),
            ], spacing=8)),
        ])

    def nav(label, icon, callback):
        return ft.Button(
            content=ft.Column([ft.Icon(icon, size=17), ft.Text(label, size=8)],
                              spacing=2, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
            on_click=lambda e: callback(), expand=True,
            style=ft.ButtonStyle(
                bgcolor=PANEL_ALT, color=TEXT,
                padding=ft.Padding.symmetric(horizontal=2, vertical=7),
                shape=ft.RoundedRectangleBorder(radius=10),
            ),
        )

    bottom = ft.Container(
        content=ft.Row([
            nav("Home", ft.Icons.HOME, show_home),
            nav("Tools", ft.Icons.APPS, show_tools),
            nav("Favorites", ft.Icons.STAR, show_favorites),
            nav("History", ft.Icons.HISTORY, show_history),
            nav("Settings", ft.Icons.SETTINGS, show_settings),
        ], spacing=5),
        padding=ft.Padding.symmetric(horizontal=8, vertical=7),
        bgcolor="#0A1220",
        border=ft.Border.only(top=ft.BorderSide(1, BORDER)),
    )
    page.add(ft.Column([
        ft.Container(body, padding=ft.Padding.only(left=14, right=14, top=12, bottom=8), expand=True),
        bottom,
    ], spacing=0, expand=True))
    show_home()


ft.run(main)
