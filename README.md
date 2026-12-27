# Al Haram Safar Tour & Travels — Website

**Your Journey, Our Responsibility**  
*HAJJ • UMRAH • ZIYARAH • DOMESTIC & INTERNATIONAL TOURS*

A full-width, mobile- and laptop-responsive Python website built for **AL HARAM SAFAR TOUR & TRAVELS** (Badi Mandi, Bhojpur, Moradabad, Uttar Pradesh, India – 244402).

## Quick Start

1. Make sure Python 3.10+ is installed (already checked: Python 3.11 + Jinja2 installed).
2. Run the server from this folder:
   ```powershell
   python app.py
   ```
3. Open your browser at:
   - **Website:** `http://127.0.0.1:8000`
   - **Saved Customer Enquiries:** `http://127.0.0.1:8000/inquiries`

## Key Features

- **Animated Company Logo** (`LOGO.png` optimized into `static/images/logo.png` & `logo-nav.png`) with golden shimmer sweep, rotating crest halo, gentle floating animation, and splash entrance.
- **Full-Width Edge-to-Edge Laptop Layout** (no extra blank left/right side margins) + crisp responsive mobile layout.
- **Kaaba & Madinah Animated Cinema Showcase**: smooth Ken Burns video-style motion across 4 HD scenes (Kaaba Twilight, Madinah Green Dome Sunset, Kaaba Golden Dawn, Madinah Night Courtyard) with play/pause, scene switching, progress bar, and golden light particles.
- **Optional Real MP4 / WebM Video Support**: Drop any `.mp4` or `.webm` clip of Makkah/Madinah into `static/videos/` and refresh the page — the site automatically detects and plays it with video streaming/seek support!
- **All 8 Services** with bespoke imagery and one-click WhatsApp & form prefill enquiry buttons.
- **Live Inquiry Form Backend (Python + SQLite)**: stores customer requests in `inquiries.db` and generates a prefilled WhatsApp message directly to **9761817785**.
- **Contact & Google Map**, click-to-call (`9759417786`, `9761817785`), click-to-email (`alharamsafar@gmail.com`), floating WhatsApp widget, FAQ accordion, and smooth scroll reveals.

## Folder Structure

```text
D:\ALHARAM\WEBSITE\
├── app.py                  # Python web server, routes, SQLite inquiry API & MP4 Range streaming
├── LOGO.png                # Original company logo
├── requirements.txt        # Python dependencies (Jinja2, Pillow)
├── inquiries.db            # Auto-created SQLite database storing customer enquiries
├── templates/
│   ├── index.html          # Main full-width responsive website
│   └── inquiries.html      # Local enquiry dashboard
└── static/
    ├── css/style.css       # Edge-to-edge emerald & gold design system + animations
    ├── js/main.js          # Animated cinema player, scroll reveal, form & FAQ logic
    ├── images/             # Optimized logo, favicons, Kaaba/Madinah & service photos
    └── videos/             # Optional folder: drop kaaba.mp4 / madinah.mp4 here
```

## Optional: Hosting Online

To share the website publicly with your domain `www.alharamsafar.in`, set `HOST=0.0.0.0` (and optionally `PORT=8000` and `ADMIN_KEY=your-secret-key` to protect `/inquiries`) behind Nginx or a Python host (Render, Railway, VPS, PythonAnywhere).
