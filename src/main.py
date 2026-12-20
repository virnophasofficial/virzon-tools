import base64
import difflib
import hashlib
import hmac
import json
import re
import uuid
from urllib.parse import quote, unquote

import flet as ft

APP_VERSION = "0.5.0"
NAVY, PANEL, PANEL_ALT = "#0B1424", "#121F33", "#172943"
BLUE, TEXT, MUTED, BORDER = "#168BFF", "#F4F7FB", "#9AAAC0", "#26364A"

TEXT_TOOLS = [
    ("Text Analyzer", "Analisis karakter, kata, baris, dan paragraf.", ft.Icons.ANALYTICS),
    ("Word Counter", "Hitung kata dan karakter.", ft.Icons.FORMAT_SIZE),
    ("Text Cleaner", "Rapikan spasi dan baris kosong.", ft.Icons.CLEANING_SERVICES),
    ("Case Converter", "Ubah kapitalisasi teks.", ft.Icons.TEXT_FIELDS),
    ("Text Comparator", "Bandingkan dua teks.", ft.Icons.COMPARE),
    ("Duplicate Line Remover", "Hapus baris yang berulang.", ft.Icons.FILTER_LIST),
]
DEV_TOOLS = [
    ("Hash Generator", "Buat hash MD5, SHA-1, SHA-256, dan SHA-512.", ft.Icons.FINGERPRINT),
    ("Hash Verification", "Cocokkan teks dengan hash pembanding.", ft.Icons.VERIFIED_USER),
    ("Base64 Encoder / Decoder", "Encode dan decode Base64.", ft.Icons.CODE),
    ("JSON Formatter", "Format dan validasi JSON.", ft.Icons.DATA_OBJECT),
    ("UUID Generator", "Buat UUID versi 4.", ft.Icons.TAG),
    ("URL Encoder / Decoder", "Encode dan decode karakter URL.", ft.Icons.LINK),
]
CATEGORIES = [
    ("File Tools", "Informasi dan pengelolaan file.", ft.Icons.FOLDER_OPEN, "Segera hadir"),
    ("Developer Tools", "Utilitas teknis dan developer.", ft.Icons.CODE, "6 tools aktif"),
    ("Device Tools", "Informasi perangkat Android.", ft.Icons.SMARTPHONE, "Segera hadir"),
    ("Text Studio", "Editor sosial media, caption, thread, dan formatter.", ft.Icons.EDIT_NOTE, "Modul baru"),
    ("Text Tools", "Analisis dan pengolahan teks.", ft.Icons.TEXT_FIELDS, "6 tools aktif"),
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

    STUDIO_ITEM = ("VIRZON TEXT STUDIO", "Editor lanjutan untuk caption, thread, story, dan format teks.", ft.Icons.EDIT_NOTE)

    def all_tools():
        return [STUDIO_ITEM] + TEXT_TOOLS + DEV_TOOLS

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


    # VIRZON TEXT STUDIO — local editor, Unicode + native markup
    studio_drafts = []

    def unicode_style(value, style):
        maps = {
            "Bold": (0x1D400, 0x1D41A),
            "Italic": (0x1D434, 0x1D44E),
            "Bold Italic": (0x1D468, 0x1D482),
            "Monospace": (0x1D670, 0x1D68A),
        }
        if style == "Normal":
            return value
        if style == "Small Caps":
            small = str.maketrans({
                "a":"ᴀ","b":"ʙ","c":"ᴄ","d":"ᴅ","e":"ᴇ","f":"ꜰ","g":"ɢ","h":"ʜ",
                "i":"ɪ","j":"ᴊ","k":"ᴋ","l":"ʟ","m":"ᴍ","n":"ɴ","o":"ᴏ","p":"ᴘ",
                "q":"ǫ","r":"ʀ","s":"ꜱ","t":"ᴛ","u":"ᴜ","v":"ᴠ","w":"ᴡ","x":"x","y":"ʏ","z":"ᴢ"
            })
            return value.lower().translate(small)
        if style == "Strikethrough":
            return "".join(ch + ("\u0336" if ch.strip() else "") for ch in value)
        if style in maps:
            upper, lower = maps[style]
            out = []
            for ch in value:
                if "A" <= ch <= "Z":
                    out.append(chr(upper + ord(ch) - 65))
                elif "a" <= ch <= "z":
                    out.append(chr(lower + ord(ch) - 97))
                elif "0" <= ch <= "9" and style in ("Bold", "Bold Italic", "Monospace"):
                    starts = {"Bold": 0x1D7CE, "Bold Italic": 0x1D7CE, "Monospace": 0x1D7F6}
                    out.append(chr(starts[style] + ord(ch) - 48))
                else:
                    out.append(ch)
            return "".join(out)
        return value

    def split_thread(text, limit):
        text = text.strip()
        if not text:
            return []
        parts, current = [], ""
        for paragraph in text.splitlines():
            words = paragraph.split()
            for word in words:
                if len(word) > limit:
                    # Keep oversized tokens intact rather than corrupting URLs/hashtags.
                    if current:
                        parts.append(current)
                        current = ""
                    parts.append(word)
                    continue
                candidate = word if not current else current + " " + word
                if len(candidate) <= limit:
                    current = candidate
                else:
                    if current:
                        parts.append(current)
                    current = word
            if current:
                parts.append(current)
                current = ""
        if current:
            parts.append(current)
        total = len(parts)
        return [f"{i}/{total}\n{part}" for i, part in enumerate(parts, 1)]

    def show_text_studio(initial_output=""):
        record("VIRZON TEXT STUDIO")
        editor = field("Tulis atau tempel teks di sini", True, 7)
        mode = ft.Dropdown(
            label="Jenis format",
            value="Unicode Bold",
            options=[ft.dropdown.Option(v) for v in [
                "Unicode Bold", "Unicode Italic", "Unicode Bold Italic",
                "Unicode Monospace", "Unicode Small Caps", "Unicode Strikethrough",
                "WhatsApp / Telegram Bold", "WhatsApp / Telegram Italic",
                "WhatsApp Strikethrough", "WhatsApp Monospace",
                "Telegram Markdown Bold", "Telegram Markdown Italic",
                "Normal (tanpa format)"
            ]]
        )
        platform = ft.Dropdown(
            label="Tujuan / template",
            value="General",
            options=[ft.dropdown.Option(v) for v in [
                "General", "Instagram Caption", "Facebook Post", "TikTok Caption",
                "X Post", "WhatsApp Message", "Telegram Post", "Story",
                "Announcement", "Promotional Post"
            ]]
        )
        thread_limit = ft.Dropdown(
            label="Batas karakter per bagian thread",
            value="280",
            options=[ft.dropdown.Option(str(v)) for v in [140, 200, 280, 500, 1000]]
        )
        output = ft.TextField(
            label="Hasil / Preview teks", multiline=True, min_lines=7,
            read_only=True, value=initial_output, text_size=12,
            border_radius=10, border_color="#30435D"
        )
        status = ft.Text("Editor lokal • Unicode dan markup platform", size=10, color=MUTED)

        def formatted_text():
            raw = editor.value or ""
            selected = mode.value or "Normal (tanpa format)"
            if selected.startswith("Unicode "):
                return unicode_style(raw, selected.replace("Unicode ", ""))
            if selected == "WhatsApp / Telegram Bold":
                return "*" + raw + "*"
            if selected == "WhatsApp / Telegram Italic":
                return "_" + raw + "_"
            if selected == "WhatsApp Strikethrough":
                return "~" + raw + "~"
            if selected == "WhatsApp Monospace":
                return "```" + raw + "```"
            if selected == "Telegram Markdown Bold":
                return "**" + raw + "**"
            if selected == "Telegram Markdown Italic":
                return "__" + raw + "__"
            return raw

        def template_text():
            raw = (editor.value or "").strip()
            target = platform.value or "General"
            if target == "Instagram Caption":
                return raw + ("\n\n" if raw else "") + "📌 Simpan postingan ini jika bermanfaat.\n\n#Inspiration #DailyPost"
            if target == "Facebook Post":
                return raw + ("\n\n" if raw else "") + "Bagaimana menurut kalian? Tulis pendapat di komentar."
            if target == "TikTok Caption":
                return raw + ("\n\n" if raw else "") + "✨ Jangan lupa follow untuk konten berikutnya!"
            if target == "X Post":
                return raw
            if target == "WhatsApp Message":
                return raw
            if target == "Telegram Post":
                return raw
            if target == "Story":
                return "✨ CERITA HARI INI\n\n" + raw + "\n\n—"
            if target == "Announcement":
                return "📢 PENGUMUMAN\n\n" + raw + "\n\nTerima kasih atas perhatiannya."
            if target == "Promotional Post":
                return "🔥 INFORMASI / PROMO\n\n" + raw + "\n\n📩 Hubungi kami untuk informasi lebih lanjut."
            return raw

        def generate():
            raw = template_text()
            selected = mode.value or ""
            # For native formatting, wrap content after template creation only when editor is raw.
            if selected.startswith("Unicode "):
                output.value = unicode_style(raw, selected.replace("Unicode ", ""))
            elif selected == "WhatsApp / Telegram Bold":
                output.value = "*" + raw + "*"
            elif selected == "WhatsApp / Telegram Italic":
                output.value = "_" + raw + "_"
            elif selected == "WhatsApp Strikethrough":
                output.value = "~" + raw + "~"
            elif selected == "WhatsApp Monospace":
                output.value = "```" + raw + "```"
            elif selected == "Telegram Markdown Bold":
                output.value = "**" + raw + "**"
            elif selected == "Telegram Markdown Italic":
                output.value = "__" + raw + "__"
            else:
                output.value = raw
            status.value = f"Selesai • {len(output.value)} karakter"
            page.update()

        def generate_thread():
            chunks = split_thread(editor.value or "", int(thread_limit.value or "280"))
            output.value = "\n\n".join(chunks) if chunks else "Masukkan teks terlebih dahulu."
            status.value = f"Thread • {len(chunks)} bagian"
            page.update()

        def save_draft():
            value = output.value or ""
            if not value.strip():
                status.value = "Buat hasil terlebih dahulu sebelum menyimpan draft."
            else:
                studio_drafts.insert(0, {"title": (platform.value or "Draft")[:40], "text": value})
                del studio_drafts[20:]
                status.value = f"Draft tersimpan di sesi ini ({len(studio_drafts)} draft)."
            page.update()

        def show_drafts():
            controls = [ft.Row([
                ft.IconButton(icon=ft.Icons.ARROW_BACK, on_click=lambda e: show_text_studio()),
                heading("Draft Studio", "Draft tersimpan selama aplikasi berjalan.")
            ], vertical_alignment=ft.CrossAxisAlignment.CENTER)]
            if not studio_drafts:
                controls.append(panel(ft.Text("Belum ada draft tersimpan.", color=MUTED, size=11)))
            for idx, draft in enumerate(studio_drafts):
                def load_draft(e, value=draft["text"]):
                    show_text_studio(value)
                controls.append(panel(ft.Column([
                    ft.Text(draft["title"], weight=ft.FontWeight.BOLD, size=12),
                    ft.Text(draft["text"], color=MUTED, size=10, max_lines=3),
                    ft.Button("Muat ke editor", on_click=load_draft)
                ], spacing=6)))
            set_body(controls)

        set_body([
            ft.Row([
                ft.IconButton(icon=ft.Icons.ARROW_BACK, icon_color=TEXT,
                              on_click=lambda e: show_tools()),
                heading("VIRZON TEXT STUDIO", "Advanced social text editor"),
                ft.IconButton(icon=ft.Icons.FOLDER_OPEN, tooltip="Draft",
                              on_click=lambda e: show_drafts())
            ], vertical_alignment=ft.CrossAxisAlignment.CENTER),
            panel(ft.Column([
                ft.Text("Editor", size=13, weight=ft.FontWeight.BOLD),
                editor,
                platform,
                mode,
                ft.Row([
                    action_button("Format / Buat", generate, ft.Icons.AUTO_FIX_HIGH),
                    action_button("Buat Thread", generate_thread, ft.Icons.FORMAT_LIST_NUMBERED),
                ], wrap=True, spacing=7),
                output,
                ft.Row([
                    action_button("Salin Hasil", lambda: (GenCopy(output.value or ""), setattr(status, "value", "Hasil disalin."), page.update()), ft.Icons.CONTENT_COPY),
                    action_button("Simpan Draft", save_draft, ft.Icons.SAVE_OUTLINED),
                ], wrap=True, spacing=7),
                status,
                ft.Text("Catatan: Unicode font adalah karakter khusus, bukan font asli. Dukungan tampilan dapat berbeda antarperangkat. Markup *bold*, _italic_, ~strike~ dan ```monospace``` hanya dirender oleh aplikasi yang mendukung sintaks tersebut.", size=9, color=MUTED),
            ], spacing=10), 12),
        ])

    def GenCopy(value):
        # Clipboard API is provided by Flet; failures are shown by the host.
        page.set_clipboard(value)


    ACTIONS = {
        "Text Analyzer": text_analyzer, "Word Counter": word_counter,
        "Text Cleaner": text_cleaner, "Case Converter": case_converter,
        "Text Comparator": text_comparator, "Duplicate Line Remover": duplicate_remover,
        "Hash Generator": hash_generator, "Hash Verification": hash_verification,
        "Base64 Encoder / Decoder": base64_tool, "JSON Formatter": json_formatter,
        "UUID Generator": uuid_generator, "URL Encoder / Decoder": url_tool,
    }

    def open_tool(name):
        item = get_tool(name)
        if name == "VIRZON TEXT STUDIO":
            show_text_studio()
        elif item and name in ACTIONS:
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
        cards = [category_card(x) for x in CATEGORIES]
        return ft.Column([
            ft.Row(cards[i:i+2], spacing=8,
                   vertical_alignment=ft.CrossAxisAlignment.STRETCH)
            for i in range(0, len(cards), 2)
        ], spacing=8)

    def show_category(name):
        if name == "Text Studio":
            show_text_studio()
            return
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
                ft.Text("Modul ini belum tersedia pada versi 0.5.0.", size=11, weight=ft.FontWeight.BOLD),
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
        controls += [heading("Featured", "Editor sosial media"),
                     tool_row(STUDIO_ITEM),
                     heading("Kategori Tools", "Jelajahi utilitas berdasarkan kategori"), category_grid(),
                     ft.Row([heading("Baru digunakan", "Riwayat sesi ini"),
                             ft.TextButton("Lihat semua", on_click=lambda e: show_history())],
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER)]
        controls.extend(tool_row(x) for x in recent)
        if not recent:
            controls.append(ft.Text("Belum ada aktivitas.", size=10, color=MUTED))
        set_body(controls)

    def show_tools():
        set_body([
            heading("Semua Tools", "Pilih kategori atau langsung buka utilitas."),
            category_grid(),
            heading("VIRZON TEXT STUDIO", "Editor sosial media dan pengelolaan draft"),
            tool_row(STUDIO_ITEM),
            heading("Text Tools", "Pengolahan teks"),
            *[tool_row(x) for x in TEXT_TOOLS],
            heading("Developer Tools", "Utilitas teknis"),
            *[tool_row(x) for x in DEV_TOOLS],
        ])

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
                ft.Text("Favorites, History, dan Draft Studio pada v0.5.0 masih tersimpan selama aplikasi berjalan. "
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
