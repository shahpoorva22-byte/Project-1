"""
pages/layout.py — Elevated PashuMitra Design System (100% inside Python).
Glassmorphism top header, subtle warm ambient background, crisp SVG icons,
smooth micro-animations & cohesive teal/sage/terracotta palette.
"""

from flask import render_template_string, session, get_flashed_messages

PAW_SVG = """
<svg width="22" height="22" viewBox="0 0 32 32" fill="none" aria-hidden="true">
  <circle cx="8" cy="12" r="3" fill="currentColor"/>
  <circle cx="13.5" cy="7.5" r="2.8" fill="currentColor"/>
  <circle cx="19.5" cy="7.5" r="2.8" fill="currentColor"/>
  <circle cx="24.5" cy="12" r="3" fill="currentColor"/>
  <path d="M16 12.5c-4.2 0-8 4.4-8 8.2 0 2.5 2 4.3 4.3 4.3 1.4 0 2.6-.5 3.7-.5s2.3.5 3.7.5c2.3 0 4.3-1.8 4.3-4.3 0-3.8-3.8-8.2-8-8.2Z" fill="currentColor"/>
  <path d="M16 16.5v5M13.5 19h5" stroke="#0F5C5C" stroke-width="2" stroke-linecap="round"/>
</svg>
"""

ICON_HOME = '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 10.5 12 3l9 7.5"/><path d="M5 10v10h14V10"/></svg>'
ICON_HEART = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M19 14c1.5-1.5 3-3.2 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.8 0-3 .5-4.5 2-1.5-1.5-2.7-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4 3 5.5l7 7Z"/></svg>'
ICON_CLOCK = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></svg>'
ICON_CAL = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/></svg>'
ICON_SHIELD = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg>'
ICON_SCISSORS = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M20 4 8.12 15.88M14.47 14.48 20 20M8.12 8.12 12 12"/></svg>'
ICON_STETH = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4.8 2.3A.3.3 0 1 0 5 2H4a2 2 0 0 0-2 2v5a6 6 0 0 0 6 6v0a6 6 0 0 0 6-6V4a2 2 0 0 0-2-2h-1"/><path d="M8 15v1a6 6 0 0 0 6 6v0a6 6 0 0 0 6-6v-4"/><circle cx="20" cy="10" r="2"/></svg>'
ICON_PHONE = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>'
ICON_BED = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M2 4v16M2 8h18a2 2 0 0 1 2 2v10M2 17h20M6 8v9"/></svg>'

SHARED_CSS = """
<style>
  @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap');

  :root {
    --canvas: #FBF9F6;
    --surface: #FFFFFF;
    --primary: #0F5C5C;
    --primary-mid: #167373;
    --primary-dark: #0A4646;
    --sage: #E6F2F0;
    --sage-soft: #F1F8F6;
    --accent: #E07A5F;
    --accent-dark: #C96449;
    --accent-soft: #FDF0EC;
    --border: #E8E3D9;
    --ink: #17232A;
    --muted: #5F6F7A;
    --ok: #15803D;
    --ok-bg: #ECFDF5;
    --warn: #B45309;
    --warn-bg: #FFFBEB;
    --danger: #DC2626;
    --danger-bg: #FEF2F2;
    --shadow-sm: 0 4px 14px rgba(15, 92, 92, 0.05);
    --shadow-md: 0 14px 34px rgba(15, 92, 92, 0.09);
  }

  * { box-sizing: border-box; }
  html { scroll-behavior: smooth; }
  html, body {
    margin: 0; padding: 0;
    background-color: var(--canvas);
    background-image:
      radial-gradient(circle at 12% 8%, rgba(230, 242, 240, 0.85) 0%, transparent 38%),
      radial-gradient(circle at 88% 12%, rgba(253, 240, 236, 0.7) 0%, transparent 34%),
      radial-gradient(circle at 50% 96%, rgba(230, 242, 240, 0.5) 0%, transparent 40%);
    background-attachment: fixed;
    color: var(--ink);
    font-family: 'Inter', system-ui, -apple-system, sans-serif;
    font-size: 14px; line-height: 1.55;
  }

  h1, h2, h3, h4 {
    font-family: 'Plus Jakarta Sans', 'Inter', sans-serif;
    letter-spacing: -0.025em; margin: 0;
  }
  a { color: var(--primary); text-decoration: none; }

  @keyframes fadeUp {
    from { opacity: 0; transform: translateY(10px); }
    to { opacity: 1; transform: translateY(0); }
  }
  @keyframes pulseDot {
    0%, 100% { box-shadow: 0 0 0 0 rgba(220, 38, 38, 0.55); }
    50% { box-shadow: 0 0 0 6px rgba(220, 38, 38, 0); }
  }

  /* ===== Glassmorphism Top Header ===== */
  .site-header {
    background: rgba(255, 255, 255, 0.88);
    backdrop-filter: blur(14px);
    -webkit-backdrop-filter: blur(14px);
    border-bottom: 1px solid rgba(232, 227, 217, 0.85);
    position: sticky; top: 0; z-index: 40;
  }
  .header-inner {
    max-width: 1260px; margin: 0 auto;
    padding: 11px 22px;
    display: flex; align-items: center; justify-content: space-between;
    gap: 14px; flex-wrap: wrap;
  }
  .brand {
    display: flex; align-items: center; gap: 10px;
    color: var(--ink); font-family: 'Plus Jakarta Sans', sans-serif;
    font-weight: 800; font-size: 1.08rem;
  }
  .brand small {
    display: block; font-size: 0.68rem; font-weight: 600;
    color: var(--muted); letter-spacing: 0.01em; font-family: 'Inter', sans-serif;
  }
  .brand-icon {
    width: 40px; height: 40px; border-radius: 12px;
    background: linear-gradient(135deg, #0F5C5C, #1B8080);
    color: var(--sage); display: grid; place-items: center;
    box-shadow: 0 6px 14px rgba(15, 92, 92, 0.22);
  }
  .header-nav {
    display: flex; align-items: center; gap: 4px; flex-wrap: wrap;
    background: var(--canvas); padding: 4px; border-radius: 12px;
    border: 1px solid var(--border);
  }
  .nav-btn {
    padding: 7px 13px; border-radius: 9px;
    font-size: 0.84rem; font-weight: 600;
    color: var(--muted); transition: all 0.16s ease;
    white-space: nowrap;
  }
  .nav-btn:hover { color: var(--primary); background: var(--sage-soft); }
  .nav-btn.active {
    background: var(--primary); color: #FFFFFF;
    box-shadow: 0 4px 12px rgba(15, 92, 92, 0.22);
  }
  .header-right { display: flex; align-items: center; gap: 9px; }
  .live-dot-badge {
    display: inline-flex; align-items: center; gap: 6px;
    background: var(--danger-bg); color: var(--danger);
    padding: 5px 10px; border-radius: 999px;
    font-size: 0.72rem; font-weight: 700; border: 1px solid #FECACA;
  }
  .pulse-dot {
    width: 7px; height: 7px; border-radius: 50%;
    background: var(--danger); animation: pulseDot 1.8s infinite;
  }
  .user-chip {
    background: var(--sage); color: var(--primary);
    padding: 6px 12px; border-radius: 999px;
    font-size: 0.78rem; font-weight: 700;
  }

  /* ===== Main Container ===== */
  .container {
    max-width: 1220px; margin: 0 auto; padding: 26px 22px 64px;
    animation: fadeUp 0.35s ease;
  }
  .page-banner {
    background: linear-gradient(120deg, #0F5C5C 0%, #177878 60%, #1E8A84 100%);
    color: #fff; border-radius: 18px; padding: 26px 28px;
    margin-bottom: 22px; display: flex; justify-content: space-between;
    align-items: center; gap: 18px; flex-wrap: wrap;
    box-shadow: 0 14px 32px rgba(15, 92, 92, 0.16);
    position: relative; overflow: hidden;
  }
  .page-banner::after {
    content: ""; position: absolute; right: -40px; top: -40px;
    width: 180px; height: 180px; border-radius: 50%;
    background: rgba(255,255,255,0.08); pointer-events: none;
  }
  .page-banner h1 { font-size: 1.7rem; margin-bottom: 4px; }
  .page-banner p { margin: 0; color: rgba(255,255,255,0.85); font-size: 0.92rem; max-width: 620px; }

  /* ===== Cards & Grids ===== */
  .card {
    background: var(--surface); border: 1px solid var(--border);
    border-radius: 16px; padding: 22px;
    box-shadow: var(--shadow-sm);
    transition: transform 0.2s ease, box-shadow 0.2s ease, border-color 0.2s ease;
  }
  .card-hover:hover {
    transform: translateY(-4px);
    box-shadow: var(--shadow-md);
    border-color: #C7DCD8;
  }
  .card + .card { margin-top: 16px; }
  .card-title {
    font-size: 1.04rem; font-weight: 700; margin-bottom: 14px;
    display: flex; justify-content: space-between; align-items: center;
    gap: 8px; flex-wrap: wrap;
  }
  .icon-box {
    width: 42px; height: 42px; border-radius: 12px;
    display: grid; place-items: center; flex-shrink: 0;
  }
  .icon-teal { background: var(--sage); color: var(--primary); }
  .icon-accent { background: var(--accent-soft); color: var(--accent-dark); }
  .icon-danger { background: var(--danger-bg); color: var(--danger); }
  .icon-ok { background: var(--ok-bg); color: var(--ok); }

  .grid-2 { display: grid; grid-template-columns: repeat(2, 1fr); gap: 18px; }
  .grid-3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 18px; }
  .grid-4 { display: grid; grid-template-columns: repeat(4, 1fr); gap: 16px; }
  .split { display: grid; grid-template-columns: 1.25fr 1fr; gap: 20px; align-items: start; }
  .mt-16 { margin-top: 16px; }
  .mt-24 { margin-top: 24px; }
  .mb-16 { margin-bottom: 16px; }

  /* ===== Buttons ===== */
  .btn {
    display: inline-flex; align-items: center; justify-content: center; gap: 7px;
    padding: 10px 18px; border-radius: 10px; font-weight: 600; font-size: 0.87rem;
    border: 1px solid transparent; cursor: pointer; font-family: inherit;
    transition: transform 0.14s ease, box-shadow 0.14s ease, background 0.14s ease;
  }
  .btn:hover { transform: translateY(-1px); }
  .btn-sm { padding: 7px 12px; font-size: 0.8rem; border-radius: 8px; }
  .btn-primary {
    background: linear-gradient(135deg, #0F5C5C, #167373); color: #fff;
    box-shadow: 0 6px 16px rgba(15, 92, 92, 0.22);
  }
  .btn-primary:hover { background: var(--primary-dark); }
  .btn-accent {
    background: linear-gradient(135deg, #E07A5F, #D4674B); color: #fff;
    box-shadow: 0 6px 16px rgba(224, 122, 95, 0.28);
  }
  .btn-accent:hover { background: var(--accent-dark); }
  .btn-danger {
    background: linear-gradient(135deg, #DC2626, #B91C1C); color: #fff;
    box-shadow: 0 6px 16px rgba(220, 38, 38, 0.24);
  }
  .btn-danger-soft { background: var(--danger-bg); color: var(--danger); border-color: #FECACA; }
  .btn-outline { background: #fff; color: var(--primary); border-color: var(--border); }
  .btn-outline:hover { background: var(--sage); border-color: var(--primary); }

  /* ===== Badges / Pills ===== */
  .pill {
    display: inline-flex; align-items: center; gap: 5px;
    padding: 4px 10px; border-radius: 999px; font-size: 0.72rem; font-weight: 700;
    white-space: nowrap; letter-spacing: 0.01em;
  }
  .pill-ok { background: var(--ok-bg); color: var(--ok); }
  .pill-warn { background: var(--warn-bg); color: var(--warn); }
  .pill-danger { background: var(--danger-bg); color: var(--danger); }
  .pill-teal { background: var(--sage); color: var(--primary); }
  .pill-accent { background: var(--accent-soft); color: var(--accent-dark); }

  /* ===== Alerts ===== */
  .alert {
    padding: 12px 16px; border-radius: 12px; font-size: 0.87rem; font-weight: 500;
    margin-bottom: 16px; border: 1px solid transparent; box-shadow: var(--shadow-sm);
  }
  .alert-success { background: var(--ok-bg); color: var(--ok); border-color: #BBF7D0; }
  .alert-error { background: var(--danger-bg); color: var(--danger); border-color: #FECACA; }
  .alert-warning { background: var(--warn-bg); color: var(--warn); border-color: #FDE68A; }
  .alert-info { background: var(--sage); color: var(--primary); border-color: #C7E0DC; }

  /* ===== Forms ===== */
  .form-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 13px; }
  .full { grid-column: 1 / -1; }
  label.flabel { display: block; font-size: 0.79rem; font-weight: 600; margin-bottom: 5px; color: var(--ink); }
  input[type=text], input[type=email], input[type=password], input[type=number],
  input[type=date], input[type=time], input[type=tel], select, textarea {
    width: 100%; padding: 10px 13px; border: 1px solid var(--border);
    border-radius: 10px; background: #FFFEFC; font-size: 0.9rem; color: var(--ink);
    transition: border-color 0.15s ease, box-shadow 0.15s ease;
  }
  input:focus, select:focus, textarea:focus {
    outline: none; border-color: var(--primary);
    box-shadow: 0 0 0 3px rgba(15,92,92,0.13); background: #fff;
  }
  textarea { min-height: 78px; resize: vertical; }

  /* ===== Tables ===== */
  .table-wrap { overflow-x: auto; }
  table { width: 100%; border-collapse: collapse; font-size: 0.86rem; }
  th {
    text-align: left; font-size: 0.72rem; text-transform: uppercase; letter-spacing: 0.05em;
    color: var(--muted); padding: 11px 10px; border-bottom: 1px solid var(--border); white-space: nowrap;
  }
  td { padding: 12px 10px; border-bottom: 1px solid #F2EEE7; vertical-align: middle; }
  tr:last-child td { border-bottom: none; }
  tbody tr:hover td { background: #FAFDFC; }

  /* ===== Service Photo Cards ===== */
  .srv-card { padding: 0; overflow: hidden; display: flex; flex-direction: column; }
  .srv-photo { width: 100%; height: 158px; object-fit: cover; display: block; transition: transform 0.35s ease; }
  .srv-card:hover .srv-photo { transform: scale(1.04); }
  .srv-photo-wrap { overflow: hidden; position: relative; }
  .srv-photo-tag { position: absolute; top: 12px; left: 12px; box-shadow: 0 4px 12px rgba(0,0,0,0.12); }
  .srv-body { padding: 18px 20px 20px; display: flex; flex-direction: column; gap: 9px; flex: 1; }

  /* ===== Footer ===== */
  .site-footer {
    background: var(--primary); color: rgba(255,255,255,0.88);
    margin-top: 40px; padding: 36px 22px 24px;
  }
  .footer-grid {
    max-width: 1200px; margin: 0 auto;
    display: grid; grid-template-columns: 1.5fr 1fr 1fr; gap: 28px;
  }
  .footer-grid h4 { color: #fff; font-size: 0.96rem; margin-bottom: 10px; }
  .footer-grid p, .footer-grid a { color: rgba(255,255,255,0.78); font-size: 0.85rem; margin: 0 0 6px; display: block; }
  .footer-grid a:hover { color: #fff; }
  .footer-bottom {
    max-width: 1200px; margin: 22px auto 0; padding-top: 16px;
    border-top: 1px solid rgba(255,255,255,0.14);
    display: flex; justify-content: space-between; flex-wrap: wrap; gap: 10px;
    font-size: 0.78rem; color: rgba(255,255,255,0.68);
  }

  /* Custom Scrollbar */
  ::-webkit-scrollbar { width: 9px; height: 9px; }
  ::-webkit-scrollbar-track { background: var(--canvas); }
  ::-webkit-scrollbar-thumb { background: #C8D6D3; border-radius: 999px; }
  ::-webkit-scrollbar-thumb:hover { background: var(--primary); }

  @media print {
    .site-header, .site-footer, .no-print { display: none !important; }
    body { background: #fff !important; }
  }
  @media (max-width: 980px) {
    .grid-4 { grid-template-columns: repeat(2, 1fr); }
    .grid-3, .grid-2, .split, .form-grid, .footer-grid { grid-template-columns: 1fr; }
    .live-dot-badge { display: none; }
  }
</style>
"""


def render_page(active, title, body_html, new_alerts=0, **ctx):
    """Wrap Pages 2-7 (and Doctor Panel) in the elevated glassmorphism top-header layout."""
    is_doctor = session.get("role") == "doctor"
    if is_doctor:
        badge = f' <span class="pill pill-danger" style="padding:2px 7px;font-size:0.68rem;">{new_alerts} NEW</span>' if new_alerts > 0 else ""
        nav_items = [
            ("doctor", "/doctor", f"Doctor Panel{badge}"),
            ("dashboard", "/dashboard", "Home"),
            ("services", "/services", "Services"),
            ("contact", "/contact", "Enquiries"),
        ]
    else:
        nav_items = [
            ("dashboard", "/dashboard", "Home"),
            ("services", "/services", "Services"),
            ("appointments", "/appointments", "Appointment"),
            ("grooming", "/grooming", "Grooming Time"),
            ("pet_record", "/pet-record", "Pet Record"),
            ("contact", "/contact", "Contact"),
        ]
    nav_html = "".join(
        f'<a href="{href}" class="nav-btn {"active" if key == active else ""}">{label}</a>'
        for key, href, label in nav_items
    )
    flash_html = "".join(
        f'<div class="alert alert-{cat}" role="status">{msg}</div>'
        for cat, msg in get_flashed_messages(with_categories=True)
    )
    user_name = session.get("user_name", "Guest")

    template = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title} — PashuMitra Pet Care</title>
  {SHARED_CSS}
</head>
<body>
  <header class="site-header">
    <div class="header-inner">
      <a href="/dashboard" class="brand">
        <span class="brand-icon">{PAW_SVG}</span>
        <span>PashuMitra<small>Pet Care • Ahmedabad</small></span>
      </a>
      <nav class="header-nav" aria-label="Main Menu">
        {nav_html}
      </nav>
      <div class="header-right">
        <span class="live-dot-badge"><span class="pulse-dot"></span>24/7 Care</span>
        <span class="user-chip">{user_name}</span>
        <a href="/logout" class="btn btn-outline btn-sm">Logout</a>
      </div>
    </div>
  </header>

  <main class="container">
    {flash_html}
    {body_html}
  </main>

  <footer class="site-footer">
    <div class="footer-grid">
      <div>
        <div style="display:flex;align-items:center;gap:10px;margin-bottom:10px;">
          <span style="width:34px;height:34px;border-radius:10px;background:var(--sage);color:var(--primary);display:grid;place-items:center;">{PAW_SVG}</span>
          <strong style="font-size:1.05rem;color:#fff;">PashuMitra Pet Care</strong>
        </div>
        <p>Compassionate veterinary care, anxious-safe grooming, and AC overnight boarding in Ahmedabad — powered by digital health records.</p>
      </div>
      <div>
        <h4>Quick Links</h4>
        <a href="/dashboard">Home Dashboard</a>
        <a href="/services">All Services</a>
        <a href="/appointments">Book Appointment</a>
        <a href="/grooming">Grooming Time</a>
        <a href="/pet-record">Pet Records</a>
      </div>
      <div>
        <h4>24/7 Emergency &amp; Hours</h4>
        <p><strong style="color:#FFD9CE;">Helpline: +91 98765 43210</strong></p>
        <p>Regular Clinic: 9:00 AM – 8:00 PM</p>
        <p>Navrangpura, Ahmedabad 380009</p>
        <p>care@pashumitra.care</p>
      </div>
    </div>
    <div class="footer-bottom">
      <span>© 2027 PashuMitra Pet Care • All Rights Reserved</span>
      <span>3 Vets • 4 Groomers • 2 Rooms • 12 AC Kennels (8 Dog / 4 Cat)</span>
    </div>
  </footer>
</body>
</html>"""
    return render_template_string(template, **ctx)
