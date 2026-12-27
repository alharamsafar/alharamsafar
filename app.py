"""
Al Haram Safar Tour & Travels — Full-Stack Python Web Application
Zero external pip installs required to run (uses Python stdlib + Jinja2 if installed).
Run with:
    python app.py
Then open http://127.0.0.1:8000 in your browser.
"""

from __future__ import annotations

import json
import mimetypes
import os
import re
import sqlite3
import urllib.parse
from datetime import datetime, timezone
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

try:
    from jinja2 import Environment, FileSystemLoader, select_autoescape
    HAS_JINJA = True
except ImportError:
    HAS_JINJA = False

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"
TEMPLATES_DIR = BASE_DIR / "templates"
VIDEOS_DIR = STATIC_DIR / "videos"
DB_PATH = BASE_DIR / "inquiries.db"

HOST = os.environ.get("HOST", "127.0.0.1")
PORT = int(os.environ.get("PORT", "8000"))

SITE_DATA: dict[str, Any] = {
    "brand_name": "AL HARAM SAFAR TOUR & TRAVELS",
    "brand_short": "Al Haram Safar",
    "tagline": "Your Journey, Our Responsibility",
    "sub_tagline": "HAJJ • UMRAH • ZIYARAH • DOMESTIC & INTERNATIONAL TOURS",
    "closing_tagline": "Al Haram Safar Tour & Travels – Every Journey Begins with Trust.",
    "address": "Badi Mandi, Bhojpur, Moradabad, Uttar Pradesh, India – 244402.",
    "address_short": "Badi Mandi, Bhojpur, Moradabad, UP – 244402",
    "location": "Moradabad, Uttar Pradesh, India.",
    "phones": ["9759417786", "9761817785"],
    "primary_phone": "9759417786",
    "secondary_phone": "9761817785",
    "whatsapp": "9761817785",
    "whatsapp_intl": "919761817785",
    "email": "alharamsafar@gmail.com",
    "website": "www.alharamsafar.in",
    "website_url": "https://www.alharamsafar.in",
    "year": datetime.now().year,
    "about_text": (
        "Al Haram Safar Tour & Travels is a travel and pilgrimage service company dedicated to "
        "helping people fulfil their dreams of visiting the Holy Cities of Makkah and Madinah. "
        "Our aim is to make every journey comfortable, convenient, well-organised and memorable "
        "through reliable travel assistance and personalised services. We understand that Hajj "
        "and Umrah are among the most meaningful journeys in a Muslim's life, and we strive to "
        "support pilgrims throughout their travel preparations. Along with religious pilgrimage "
        "services, we also provide travel solutions for domestic and international destinations, "
        "helping individuals, families and groups plan their journeys with confidence."
    ),
    "why_choose_text": (
        "At Al Haram Safar Tour & Travels, we believe that every journey deserves proper "
        "attention, care and planning. We focus on customer satisfaction, transparent "
        "communication, personalised travel assistance and convenient arrangements. Whether "
        "you are planning your first Umrah, preparing for Hajj or organising an international "
        "holiday with your family, our goal is to make your travel experience smooth and "
        "stress-free. We aim to build long-term relationships with our customers through "
        "responsible service, honest guidance and dependable travel support."
    ),
    "mission_text": (
        "Our mission is to make Hajj, Umrah and other travel experiences accessible, organised "
        "and comfortable for everyone. We aim to serve our customers with honesty, dedication "
        "and responsibility while providing travel solutions that respect their needs, "
        "preferences and budgets."
    ),
    "vision_text": (
        "Our vision is to establish Al Haram Safar Tour & Travels as a trusted and recognised "
        "travel brand in India and beyond, known for its commitment to customer satisfaction, "
        "quality travel assistance and memorable pilgrimage experiences."
    ),
    "commitment_text": (
        "Every journey is special, especially the journey to the Holy Cities. At Al Haram Safar "
        "Tour & Travels, we understand the importance of trust, care and proper planning. We "
        "are committed to assisting our customers at every stage of their travel journey, from "
        "initial enquiries and package selection to travel arrangements and customer support."
    ),
    "footer_description": (
        "Al Haram Safar Tour & Travels offers Hajj, Umrah, Ziyarah, domestic and international "
        "travel assistance. We are dedicated to helping individuals, families and groups plan "
        "meaningful and comfortable journeys with reliable travel support."
    ),
}

SERVICES: list[dict[str, str]] = [
    {
        "id": "hajj",
        "title": "Hajj Packages",
        "badge": "Sacred Pilgrimage",
        "image": "images/service_hajj.jpg",
        "icon": "kaaba",
        "short": (
            "We assist pilgrims with Hajj travel arrangements, including package guidance, "
            "accommodation coordination, transportation assistance and other essential travel "
            "services, according to the selected package and applicable regulations."
        ),
        "highlights": "Guidance • Accommodation • Transport",
    },
    {
        "id": "umrah",
        "title": "Umrah Packages",
        "badge": "Year-Round Departures",
        "image": "images/hero_kaaba_dawn.jpg",
        "icon": "mosque",
        "short": (
            "We offer Umrah travel packages designed to make your pilgrimage to Makkah and "
            "Madinah organised and comfortable. Our services can include visa assistance, "
            "flight arrangements, hotel accommodation, local transportation and travel guidance, "
            "depending on the selected package."
        ),
        "highlights": "Visa • Flights • Hotels • Guidance",
    },
    {
        "id": "ziyarah",
        "title": "Ziyarah Tours",
        "badge": "Historical Sites",
        "image": "images/service_ziyarah.jpg",
        "icon": "compass",
        "short": (
            "Explore important Islamic historical and religious sites in Makkah and Madinah "
            "with organised Ziyarah travel arrangements and guidance."
        ),
        "highlights": "Makkah & Madinah Guided Tours",
    },
    {
        "id": "international",
        "title": "International Tour Packages",
        "badge": "Worldwide Travel",
        "image": "images/service_international.jpg",
        "icon": "globe",
        "short": (
            "Discover destinations around the world with customised international travel "
            "packages for individuals, families and groups."
        ),
        "highlights": "Customised • Families • Groups",
    },
    {
        "id": "domestic",
        "title": "Domestic Tour Packages",
        "badge": "Incredible India",
        "image": "images/service_domestic.jpg",
        "icon": "mountain",
        "short": (
            "Explore beautiful destinations across India with convenient travel arrangements, "
            "accommodation assistance and customised tour planning."
        ),
        "highlights": "Comfort • Convenience • Custom Plans",
    },
    {
        "id": "flights",
        "title": "Flight Ticket Booking",
        "badge": "Best Connections",
        "image": "images/service_flight.jpg",
        "icon": "plane",
        "short": (
            "Assistance with domestic and international flight reservations according to your "
            "travel requirements and budget."
        ),
        "highlights": "Domestic & International Flights",
    },
    {
        "id": "hotels",
        "title": "Hotel Reservations",
        "badge": "Curated Stays",
        "image": "images/service_hotel.jpg",
        "icon": "hotel",
        "short": (
            "Hotel booking assistance for pilgrims, families and international travellers, "
            "with options based on location, comfort and budget."
        ),
        "highlights": "Near Haram & Global Cities",
    },
    {
        "id": "visa",
        "title": "Visa Assistance",
        "badge": "Documentation Help",
        "image": "images/service_visa.jpg",
        "icon": "passport",
        "short": (
            "Guidance and documentation assistance for eligible travel visa applications, "
            "subject to destination requirements and applicable regulations."
        ),
        "highlights": "Guided Documentation Support",
    },
]

CINEMA_SCENES: list[dict[str, str]] = [
    {
        "id": "kaaba-night",
        "title": "Masjid al-Haram & Holy Kaaba",
        "subtitle": "Twilight Tawaf in Makkah al-Mukarramah",
        "location": "MAKKAH, SAUDI ARABIA",
        "image": "images/hero_kaaba_night.jpg",
        "motion": "ken-zoom-in",
        "caption": "Experience peace beyond words around the sacred House of Allah.",
    },
    {
        "id": "madinah-dome",
        "title": "Al-Masjid an-Nabawi",
        "subtitle": "The Iconic Green Dome at Golden Hour",
        "location": "MADINAH AL-MUNAWWARAH",
        "image": "images/hero_madinah_dome.jpg",
        "motion": "ken-pan-right",
        "caption": "Calm breezes beneath the shade umbrellas and the serene Green Dome.",
    },
    {
        "id": "kaaba-dawn",
        "title": "Golden Dawn in Makkah",
        "subtitle": "Morning Prayers at the Grand Mosque",
        "location": "MAKKAH, SAUDI ARABIA",
        "image": "images/hero_kaaba_dawn.jpg",
        "motion": "ken-pan-left",
        "caption": "Warm sunrise rays reflecting across the white marble courtyard of the Haram.",
    },
    {
        "id": "madinah-night",
        "title": "Prophet's Mosque at Night",
        "subtitle": "Illuminated Minarets & Peaceful Courtyard",
        "location": "MADINAH AL-MUNAWWARAH",
        "image": "images/madinah_night.jpg",
        "motion": "ken-zoom-out",
        "caption": "A tranquil night ambience where hearts find solace and gratitude.",
    },
]

WHY_PILLARS: list[dict[str, str]] = [
    {
        "number": "01",
        "title": "Transparent Communication",
        "desc": "Clear guidance on package inclusions, documentation requirements, and travel schedules from day one.",
    },
    {
        "number": "02",
        "title": "Personalised Travel Care",
        "desc": "Tailored solutions for individuals, senior citizens, families, and group departures.",
    },
    {
        "number": "03",
        "title": "Responsible Service",
        "desc": "Honest recommendations aligned with your comfort preferences, travel dates, and budget.",
    },
    {
        "number": "04",
        "title": "End-to-End Support",
        "desc": "Dependable assistance from initial enquiry and visa guidance to hotel, flight, and journey support.",
    },
]

FAQS: list[dict[str, str]] = [
    {
        "q": "How can I enquire about Hajj or Umrah packages?",
        "a": "You can call us directly on 9759417786 or 9761817785, message us on WhatsApp (9761817785), or submit the enquiry form on this website. Our team will guide you with suitable options.",
    },
    {
        "q": "What is usually included in an Umrah package?",
        "a": "Depending on your selected package, services can include visa assistance, flight arrangements, hotel accommodation in Makkah and Madinah, local transportation, Ziyarah arrangements, and travel guidance.",
    },
    {
        "q": "Do you assist with domestic and international holidays too?",
        "a": "Yes! Along with Hajj, Umrah, and Ziyarah, we plan customised domestic tours across India and international travel packages for individuals, families, and groups.",
    },
    {
        "q": "Can I book only flights, hotels, or visa assistance?",
        "a": "Certainly. We provide standalone assistance for domestic and international flight tickets, hotel reservations, and eligible visa documentation guidance.",
    },
    {
        "q": "Where is your office located?",
        "a": "Our office is at Badi Mandi, Bhojpur, Moradabad, Uttar Pradesh, India – 244402. You are welcome to visit or reach out by phone, WhatsApp, or email.",
    },
]


def init_db() -> None:
    """Create the SQLite table for customer inquiries if it does not exist."""
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS inquiries (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                full_name TEXT NOT NULL,
                phone TEXT NOT NULL,
                email TEXT,
                service TEXT NOT NULL,
                travelers TEXT,
                travel_date TEXT,
                message TEXT,
                created_at TEXT NOT NULL
            )
            """
        )
        conn.commit()


def detect_local_videos() -> list[dict[str, str]]:
    """Auto-detect optional MP4/WebM videos placed in static/videos/."""
    found: list[dict[str, str]] = []
    if not VIDEOS_DIR.exists():
        return found
    for path in sorted(VIDEOS_DIR.iterdir()):
        if path.suffix.lower() in {".mp4", ".webm"} and path.is_file() and path.stat().st_size > 1000:
            mime = "video/webm" if path.suffix.lower() == ".webm" else "video/mp4"
            label = path.stem.replace("-", " ").replace("_", " ").title()
            found.append({
                "src": f"videos/{path.name}",
                "mime": mime,
                "label": label,
            })
    return found


def build_whatsapp_url(message: str) -> str:
    return f"https://wa.me/{SITE_DATA['whatsapp_intl']}?text={urllib.parse.quote(message)}"


def get_jinja_env() -> Environment:
    env = Environment(
        loader=FileSystemLoader(str(TEMPLATES_DIR)),
        autoescape=select_autoescape(["html", "xml"]),
    )
    env.globals["site"] = SITE_DATA
    env.globals["wa_url"] = build_whatsapp_url
    return env


def clean_text(value: Any, max_len: int = 500) -> str:
    text = str(value or "").strip()
    text = re.sub(r"\s+", " ", text)
    return text[:max_len]


def save_inquiry(payload: dict[str, Any]) -> tuple[bool, dict[str, Any]]:
    full_name = clean_text(payload.get("name"), 120)
    phone = clean_text(payload.get("phone"), 40)
    email = clean_text(payload.get("email"), 120)
    service = clean_text(payload.get("service") or "Umrah Packages", 100)
    travelers = clean_text(payload.get("travelers"), 40)
    travel_date = clean_text(payload.get("travel_date"), 60)
    message = clean_text(payload.get("message"), 1200)

    if len(full_name) < 2:
        return False, {"error": "Please enter your full name."}
    digits = re.sub(r"\D", "", phone)
    if len(digits) < 8 or len(digits) > 15:
        return False, {"error": "Please enter a valid contact / WhatsApp number."}
    if email and "@" not in email:
        return False, {"error": "Please enter a valid email address or leave it blank."}

    created_at = datetime.now(timezone.utc).isoformat(timespec="seconds")
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.execute(
            """
            INSERT INTO inquiries (full_name, phone, email, service, travelers, travel_date, message, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (full_name, phone, email, service, travelers, travel_date, message, created_at),
        )
        inquiry_id = cursor.lastrowid
        conn.commit()

    wa_lines = [
        f"Assalamu Alaikum {SITE_DATA['brand_name']},",
        f"I would like to enquire about: *{service}*",
        f"Name: {full_name}",
        f"Phone: {phone}",
    ]
    if email:
        wa_lines.append(f"Email: {email}")
    if travelers:
        wa_lines.append(f"Travelers: {travelers}")
    if travel_date:
        wa_lines.append(f"Preferred Month/Date: {travel_date}")
    if message:
        wa_lines.append(f"Details: {message}")
    wa_lines.append(f"(Ref #{inquiry_id})")

    return True, {
        "ok": True,
        "id": inquiry_id,
        "message": (
            f"Thank you, {full_name}! Your enquiry (#{inquiry_id}) has been saved. "
            f"Our team will contact you shortly on {phone}."
        ),
        "whatsapp_url": build_whatsapp_url("\n".join(wa_lines)),
    }


def list_recent_inquiries(limit: int = 50) -> list[dict[str, Any]]:
    with sqlite3.connect(DB_PATH) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            """
            SELECT id, full_name, phone, email, service, travelers, travel_date, message, created_at
            FROM inquiries
            ORDER BY id DESC
            LIMIT ?
            """,
            (limit,),
        ).fetchall()
    return [dict(r) for r in rows]


class AlHaramHandler(BaseHTTPRequestHandler):
    server_version = "AlHaramSafarWeb/1.0"
    jinja_env: Environment | None = get_jinja_env() if HAS_JINJA else None

    def log_message(self, format: str, *args: Any) -> None:
        timestamp = datetime.now().strftime("%H:%M:%S")
        print(f"[{timestamp}] {self.address_string()} - {format % args}")

    def send_bytes(
        self,
        data: bytes,
        content_type: str,
        status: int = HTTPStatus.OK,
        extra_headers: dict[str, str] | None = None,
    ) -> None:
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("X-Content-Type-Options", "nosniff")
        if extra_headers:
            for k, v in extra_headers.items():
                self.send_header(k, v)
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(data)

    def send_json(self, obj: Any, status: int = HTTPStatus.OK) -> None:
        body = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_bytes(body, "application/json; charset=utf-8", status=status)

    def render_page(self, template_name: str, context: dict[str, Any], status: int = HTTPStatus.OK) -> None:
        if not self.jinja_env:
            self.send_bytes(
                b"<h1>Jinja2 is required to render templates.</h1>",
                "text/html; charset=utf-8",
                status=HTTPStatus.INTERNAL_SERVER_ERROR,
            )
            return
        html = self.jinja_env.get_template(template_name).render(**context)
        self.send_bytes(html.encode("utf-8"), "text/html; charset=utf-8", status=status)

    def serve_static(self, rel_path: str) -> None:
        safe_rel = Path(urllib.parse.unquote(rel_path).lstrip("/"))
        try:
            target = (STATIC_DIR / safe_rel).resolve()
            target.relative_to(STATIC_DIR.resolve())
        except (ValueError, RuntimeError):
            self.send_bytes(b"Forbidden", "text/plain; charset=utf-8", status=HTTPStatus.FORBIDDEN)
            return

        if not target.is_file():
            self.send_bytes(b"Not Found", "text/plain; charset=utf-8", status=HTTPStatus.NOT_FOUND)
            return

        mime, _ = mimetypes.guess_type(str(target))
        if not mime:
            mime = "application/octet-stream"

        file_size = target.stat().st_size
        range_header = self.headers.get("Range")
        cache_header = "public, max-age=604800" if mime.startswith(("image/", "video/")) else "public, max-age=3600"

        # Support HTTP Range requests so MP4/WebM videos seek smoothly
        if range_header and range_header.startswith("bytes="):
            m = re.match(r"bytes=(\d*)-(\d*)", range_header)
            if m:
                start = int(m.group(1)) if m.group(1) else 0
                end = int(m.group(2)) if m.group(2) else file_size - 1
                end = min(end, file_size - 1)
                if 0 <= start <= end:
                    length = end - start + 1
                    with target.open("rb") as f:
                        f.seek(start)
                        chunk = f.read(length)
                    self.send_bytes(
                        chunk,
                        mime,
                        status=HTTPStatus.PARTIAL_CONTENT,
                        extra_headers={
                            "Content-Range": f"bytes {start}-{end}/{file_size}",
                            "Accept-Ranges": "bytes",
                            "Cache-Control": cache_header,
                        },
                    )
                    return

        data = target.read_bytes()
        self.send_bytes(
            data,
            mime,
            status=HTTPStatus.OK,
            extra_headers={
                "Accept-Ranges": "bytes",
                "Cache-Control": cache_header,
            },
        )

    def do_HEAD(self) -> None:
        self.do_GET()

    def do_GET(self) -> None:
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path

        if path == "/favicon.ico":
            self.serve_static("images/favicon.png")
            return

        if path.startswith("/static/"):
            self.serve_static(path[len("/static/"):])
            return

        if path == "/LOGO.png":
            self.serve_static("images/logo.png")
            return

        if path == "/health":
            self.send_json({"status": "ok", "service": SITE_DATA["brand_name"]})
            return

        if path == "/api/services":
            self.send_json({"services": SERVICES})
            return

        if path == "/api/inquiries":
            # Only accessible cleanly on localhost or with matching ADMIN_KEY if configured
            admin_key = os.environ.get("ADMIN_KEY", "")
            qs = urllib.parse.parse_qs(parsed.query)
            if admin_key and qs.get("key", [""])[0] != admin_key:
                self.send_json({"error": "Unauthorized"}, status=HTTPStatus.UNAUTHORIZED)
                return
            self.send_json({"inquiries": list_recent_inquiries()})
            return

        if path in {"/", "/index.html", "/about", "/services", "/contact"}:
            self.render_page(
                "index.html",
                {
                    "services": SERVICES,
                    "scenes": CINEMA_SCENES,
                    "pillars": WHY_PILLARS,
                    "faqs": FAQS,
                    "videos": detect_local_videos(),
                    "active_section": path.strip("/") or "home",
                },
            )
            return

        if path == "/inquiries":
            admin_key = os.environ.get("ADMIN_KEY", "")
            qs = urllib.parse.parse_qs(parsed.query)
            authorized = (not admin_key) or (qs.get("key", [""])[0] == admin_key)
            self.render_page(
                "inquiries.html",
                {
                    "inquiries": list_recent_inquiries(100) if authorized else [],
                    "authorized": authorized,
                },
                status=HTTPStatus.OK if authorized else HTTPStatus.UNAUTHORIZED,
            )
            return

        self.send_bytes(
            b"<html><body style='font-family:sans-serif;text-align:center;padding:80px;'>"
            b"<h1>404 - Page Not Found</h1>"
            b"<p><a href='/'>Return to Al Haram Safar Tour &amp; Travels</a></p></body></html>",
            "text/html; charset=utf-8",
            status=HTTPStatus.NOT_FOUND,
        )

    def do_POST(self) -> None:
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path != "/api/inquire":
            self.send_json({"error": "Not found"}, status=HTTPStatus.NOT_FOUND)
            return

        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            length = 0

        if length <= 0 or length > 65536:
            self.send_json({"error": "Invalid request body."}, status=HTTPStatus.BAD_REQUEST)
            return

        raw = self.rfile.read(length)
        content_type = self.headers.get("Content-Type", "")
        payload: dict[str, Any]
        if "application/json" in content_type:
            try:
                payload = json.loads(raw.decode("utf-8"))
            except (UnicodeDecodeError, json.JSONDecodeError):
                self.send_json({"error": "Malformed JSON payload."}, status=HTTPStatus.BAD_REQUEST)
                return
        else:
            parsed_form = urllib.parse.parse_qs(raw.decode("utf-8", errors="ignore"))
            payload = {k: v[0] for k, v in parsed_form.items()}

        ok, result = save_inquiry(payload)
        self.send_json(result, status=HTTPStatus.OK if ok else HTTPStatus.BAD_REQUEST)


def main() -> None:
    init_db()
    server = ThreadingHTTPServer((HOST, PORT), AlHaramHandler)
    print("=" * 64)
    print(f"  {SITE_DATA['brand_name']}")
    print(f"  {SITE_DATA['tagline']}")
    print("-" * 64)
    print(f"  Local Website URL : http://{HOST}:{PORT}")
    print(f"  Saved Inquiries   : http://{HOST}:{PORT}/inquiries")
    print(f"  Local Video Slot  : {VIDEOS_DIR}")
    print("  Drop any .mp4/.webm file into static/videos/ to auto-play it!")
    print("  Press Ctrl+C to stop the server.")
    print("=" * 64)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down server...")
        server.server_close()


if __name__ == "__main__":
    main()
