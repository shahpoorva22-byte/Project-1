"""
pages/dashboard.py — Page 2: Stunning Editorial Home / Dashboard.
"""

from database import SERVICES
from pages.layout import (
    ICON_BED, ICON_CAL, ICON_CLOCK, ICON_HEART, ICON_SCISSORS,
    ICON_SHIELD, ICON_STETH, render_page,
)

SERVICE_PHOTOS = {
    "emergency": "https://images.unsplash.com/photo-1576201836106-db1758fd1c97?auto=format&fit=crop&w=700&q=80",
    "health_check": "https://images.unsplash.com/photo-1628009368231-7bb7cfcb0def?auto=format&fit=crop&w=700&q=80",
    "general": "https://images.unsplash.com/photo-1583511655857-d19b40a7a54e?auto=format&fit=crop&w=700&q=80",
    "puppy_pack": "https://images.unsplash.com/photo-1591160690555-5debfba289f0?auto=format&fit=crop&w=700&q=80",
    "grooming": "https://images.unsplash.com/photo-1516734212186-a967f81ad0d7?auto=format&fit=crop&w=700&q=80",
    "wellness": "https://images.unsplash.com/photo-1587300003388-59208cc962cb?auto=format&fit=crop&w=700&q=80",
    "boarding": "https://images.unsplash.com/photo-1601758228041-f3b2795255f1?auto=format&fit=crop&w=700&q=80",
}


def render_dashboard(stats, last_email):
    srv_cards = ""
    for s in SERVICES[:6]:
        pill = (
            "pill-danger" if s["highlight"] == "danger"
            else ("pill-ok" if s["highlight"] == "primary"
                  else ("pill-accent" if s["highlight"] == "accent" else "pill-teal"))
        )
        btn_cls = (
            "btn-danger" if s["highlight"] == "danger"
            else ("btn-primary" if s["highlight"] == "primary"
                  else ("btn-accent" if s["highlight"] == "accent" else "btn-outline"))
        )
        img = SERVICE_PHOTOS.get(s["code"], SERVICE_PHOTOS["general"])
        srv_cards += f"""
        <div class="card card-hover srv-card">
          <div class="srv-photo-wrap">
            <img src="{img}" alt="{s['name']}" class="srv-photo" loading="lazy">
            <span class="pill {pill} srv-photo-tag">{s['tag']}</span>
          </div>
          <div class="srv-body">
            <div style="display:flex; justify-content:space-between; align-items:flex-start; gap:8px;">
              <h3 style="font-size:1.06rem;">{s['name']}</h3>
              <strong style="color:var(--primary); font-size:1.02rem; white-space:nowrap;">{s['price']}</strong>
            </div>
            <p style="margin:0; color:var(--muted); font-size:0.86rem; flex:1;">{s['desc']}</p>
            <a href="{s['action']}" class="btn {btn_cls} btn-sm" style="margin-top:4px; width:100%;">{s['btn']}</a>
          </div>
        </div>"""

    email_note = ""
    if last_email:
        st_lbl = (
            "Real email sent to your inbox ✓"
            if last_email["delivery_status"] == "sent"
            else ("Email failed — check .env settings" if last_email["delivery_status"] == "error"
                  else "Logged cleanly in database (add Gmail App Password in .env anytime)")
        )
        email_note = f'<div class="alert alert-info"><span><strong>Latest Login Alert:</strong> "{last_email["subject"]}" → <strong>{last_email["to_email"]}</strong> ({st_lbl})</span></div>'

    body = f"""
    {email_note}

    <!-- Editorial Split Hero -->
    <section class="card mb-16" style="padding:0; overflow:hidden; border:none; background:linear-gradient(125deg, #0A4646 0%, #0F5C5C 58%, #187C78 100%); color:#fff; box-shadow:0 18px 42px rgba(15,92,92,0.18);">
      <div class="split" style="gap:0; align-items:stretch;">
        <div style="padding:40px 38px; display:flex; flex-direction:column; justify-content:center;">
          <div style="display:flex; gap:8px; flex-wrap:wrap; margin-bottom:14px;">
            <span class="pill" style="background:rgba(220,38,38,0.28); color:#FFDADA; border:1px solid rgba(255,255,255,0.2);">
              <span class="pulse-dot"></span>24/7 Emergency Available
            </span>
            <span class="pill" style="background:rgba(255,255,255,0.15); color:#fff;">★ 4.9 Rated Clinic</span>
          </div>
          <h1 style="font-size:clamp(1.85rem, 3.1vw, 2.65rem); line-height:1.14; margin-bottom:12px;">
            Complete, Loving Care for Every Paw in Ahmedabad.
          </h1>
          <p style="color:rgba(255,255,255,0.86); font-size:0.97rem; margin:0 0 24px; max-width:520px;">
            Emergency health checks, routine vet visits, calm senior grooming, AC boarding kennels,
            and digital disease &amp; vaccine records — all in one smooth platform.
          </p>
          <div style="display:flex; gap:10px; flex-wrap:wrap;">
            <a href="/appointments?service=Emergency+Health+Check&emergency=1" class="btn btn-danger">Emergency Care</a>
            <a href="/appointments" class="btn btn-accent">Book Appointment</a>
            <a href="/pet-record" class="btn btn-outline" style="background:rgba(255,255,255,0.12); color:#fff; border-color:rgba(255,255,255,0.32);">Pet Records</a>
          </div>
        </div>
        <div style="position:relative; min-height:290px;">
          <img src="https://images.unsplash.com/photo-1587300003388-59208cc962cb?auto=format&fit=crop&w=1000&q=85" alt="Happy dog at PashuMitra" style="width:100%; height:100%; object-fit:cover; display:block;">
          <div style="position:absolute; bottom:18px; left:18px; right:18px; background:rgba(255,255,255,0.92); backdrop-filter:blur(8px); color:var(--ink); border-radius:14px; padding:12px 16px; display:flex; justify-content:space-between; align-items:center; gap:10px; box-shadow:0 10px 24px rgba(0,0,0,0.18);">
            <div><strong style="color:var(--primary); font-size:0.92rem;">Open Daily 9 AM – 8 PM</strong><div style="font-size:0.75rem; color:var(--muted);">24/7 Emergency Helpline: +91 98765 43210</div></div>
            <span class="pill pill-ok">Live Now</span>
          </div>
        </div>
      </div>
    </section>

    <!-- Personal Quick Stats -->
    <div class="grid-4 mb-16">
      <a href="/pet-record" class="card card-hover" style="display:flex; align-items:center; gap:14px; padding:18px;">
        <span class="icon-box icon-teal">{ICON_HEART}</span>
        <div>
          <div style="font-size:1.5rem; font-weight:800; color:var(--primary); line-height:1.1;">{stats['pets']}</div>
          <small style="color:var(--muted); font-weight:600;">My Pet Records</small>
        </div>
      </a>
      <a href="/appointments" class="card card-hover" style="display:flex; align-items:center; gap:14px; padding:18px;">
        <span class="icon-box icon-accent">{ICON_CAL}</span>
        <div>
          <div style="font-size:1.5rem; font-weight:800; color:var(--ink); line-height:1.1;">{stats['appts']}</div>
          <small style="color:var(--muted); font-weight:600;">Appointments</small>
        </div>
      </a>
      <a href="/grooming" class="card card-hover" style="display:flex; align-items:center; gap:14px; padding:18px;">
        <span class="icon-box icon-ok">{ICON_SCISSORS}</span>
        <div>
          <div style="font-size:1.5rem; font-weight:800; color:var(--ok); line-height:1.1;">{stats['grooming']}</div>
          <small style="color:var(--muted); font-weight:600;">Grooming Slots</small>
        </div>
      </a>
      <a href="/pet-record" class="card card-hover" style="display:flex; align-items:center; gap:14px; padding:18px;">
        <span class="icon-box icon-danger">{ICON_STETH}</span>
        <div>
          <div style="font-size:1.5rem; font-weight:800; color:var(--danger); line-height:1.1;">{stats['diseases']}</div>
          <small style="color:var(--muted); font-weight:600;">Pets Under Care</small>
        </div>
      </a>
    </div>

    <!-- Highlights / Website Visesta -->
    <div style="margin:28px 0 14px;">
      <span class="pill pill-teal" style="margin-bottom:6px;">Our Highlights</span>
      <h2 style="font-size:1.45rem;">Why Pet Parents Trust PashuMitra</h2>
    </div>
    <div class="grid-4 mb-16">
      <div class="card card-hover">
        <span class="icon-box icon-danger" style="margin-bottom:12px;">{ICON_CLOCK}</span>
        <h3 style="font-size:1rem; margin-bottom:6px;">24/7 Hours Available</h3>
        <p style="margin:0; color:var(--muted); font-size:0.84rem;">Day &amp; night emergency vet care, fever support &amp; urgent walk-in treatment.</p>
      </div>
      <div class="card card-hover">
        <span class="icon-box icon-teal" style="margin-bottom:12px;">{ICON_STETH}</span>
        <h3 style="font-size:1rem; margin-bottom:6px;">3 Expert Vets &amp; 4 Groomers</h3>
        <p style="margin:0; color:var(--muted); font-size:0.84rem;">Dedicated consultation rooms + calm senior groomer for anxious dogs.</p>
      </div>
      <div class="card card-hover">
        <span class="icon-box icon-ok" style="margin-bottom:12px;">{ICON_SHIELD}</span>
        <h3 style="font-size:1rem; margin-bottom:6px;">Digital Disease Records</h3>
        <p style="margin:0; color:var(--muted); font-size:0.84rem;">Instant access to disease status, allergies, vaccines &amp; vet prescriptions.</p>
      </div>
      <div class="card card-hover">
        <span class="icon-box icon-accent" style="margin-bottom:12px;">{ICON_BED}</span>
        <h3 style="font-size:1rem; margin-bottom:6px;">12 AC Boarding Kennels</h3>
        <p style="margin:0; color:var(--muted); font-size:0.84rem;">8 dog &amp; 4 cat kennels with 2 meals, walks, meds &amp; daily photo updates.</p>
      </div>
    </div>

    <!-- Core Services Section with Real Photography -->
    <div style="display:flex; justify-content:space-between; align-items:flex-end; flex-wrap:wrap; gap:10px; margin:30px 0 14px;">
      <div>
        <span class="pill pill-accent" style="margin-bottom:6px;">Core Care</span>
        <h2 style="font-size:1.45rem;">Emergency, Checkups, Grooming &amp; More</h2>
      </div>
      <a href="/services" class="btn btn-outline btn-sm">Explore All Services →</a>
    </div>
    <div class="grid-3">
      {srv_cards}
    </div>

    <!-- Happy Pets Trust Strip -->
    <div class="card mt-24" style="background:linear-gradient(120deg, #F1F8F6, #FDF0EC); border-color:#DDE9E5;">
      <div class="split" style="align-items:center;">
        <div>
          <span class="pill pill-ok" style="margin-bottom:8px;">150+ Happy Families Every Month</span>
          <h2 style="font-size:1.35rem; margin-bottom:8px;">Gentle hands, clean suites &amp; calm care for anxious pets.</h2>
          <p style="color:var(--muted); margin:0 0 14px; font-size:0.9rem;">From first-time puppy parents to senior dogs — your pet gets unhurried love, transparent care, and digital peace of mind.</p>
          <a href="/contact" class="btn btn-primary btn-sm">Talk to Our Team →</a>
        </div>
        <div class="grid-3" style="gap:10px;">
          <img src="https://images.unsplash.com/photo-1543466835-00a7907e9de1?auto=format&fit=crop&w=400&q=80" alt="Happy Beagle" style="width:100%;height:120px;object-fit:cover;border-radius:12px;">
          <img src="https://images.unsplash.com/photo-1514888286974-6c03e2ca1dba?auto=format&fit=crop&w=400&q=80" alt="Calm Cat" style="width:100%;height:120px;object-fit:cover;border-radius:12px;">
          <img src="https://images.unsplash.com/photo-1552053831-71594a27632d?auto=format&fit=crop&w=400&q=80" alt="Golden Retriever" style="width:100%;height:120px;object-fit:cover;border-radius:12px;">
        </div>
      </div>
    </div>
    """
    return render_page("dashboard", "Home Dashboard", body)
