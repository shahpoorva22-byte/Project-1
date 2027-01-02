"""
pages/services.py — Page 3: Elevated Photo-Rich Services Showcase.
"""

from database import SERVICES
from pages.dashboard import SERVICE_PHOTOS
from pages.layout import render_page


def render_services_page():
    cards = ""
    for s in SERVICES:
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
        cards += f"""
        <div class="card card-hover srv-card">
          <div class="srv-photo-wrap">
            <img src="{img}" alt="{s['name']}" class="srv-photo" loading="lazy">
            <span class="pill {pill} srv-photo-tag">{s['tag']}</span>
          </div>
          <div class="srv-body">
            <div style="display:flex; justify-content:space-between; align-items:flex-start; gap:8px;">
              <h3 style="font-size:1.1rem;">{s['name']}</h3>
              <strong style="color:var(--primary); font-size:1.08rem; white-space:nowrap;">{s['price']}</strong>
            </div>
            <p style="margin:0; color:var(--muted); font-size:0.88rem; flex:1;">{s['desc']}</p>
            <a href="{s['action']}" class="btn {btn_cls}" style="width:100%; margin-top:4px;">{s['btn']}</a>
          </div>
        </div>"""

    body = f"""
    <div class="page-banner">
      <div>
        <span class="pill" style="background:rgba(255,255,255,0.18); color:#fff; margin-bottom:8px;">Transparent Pricing</span>
        <h1>Veterinary, Grooming &amp; Boarding Services</h1>
        <p>From 24/7 emergency health checks to calm full grooming and AC overnight kennel stays.</p>
      </div>
      <a href="/appointments" class="btn btn-accent">Book Appointment →</a>
    </div>

    <div class="grid-3">
      {cards}
    </div>
    """
    return render_page("services", "Services", body)
