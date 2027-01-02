"""
pages/contact.py — Page 7: Elevated Contact Us & 24/7 Emergency Support Page.
"""

from pages.layout import ICON_CLOCK, ICON_PHONE, render_page


def render_contact_page(enquiries, pre_topic="General Enquiry"):
    topics = ["General Enquiry", "Emergency Care", "Pet Boarding", "Grooming", "Vaccination", "Wellness Plan"]
    topic_opts = "".join(f'<option {"selected" if t == pre_topic else ""}>{t}</option>' for t in topics)

    recent_html = "".join(
        f"""<div style="padding:11px 0; border-bottom:1px solid #F1ECE4;">
              <div style="display:flex; justify-content:space-between; gap:8px; align-items:center;">
                <strong>{e['name']} <small style="color:var(--muted);">({e['phone']})</small></strong>
                <span class="pill pill-teal">{e['topic']}</span>
              </div>
              <div style="font-size:0.85rem; margin-top:4px;">{e['message']}</div>
              <small style="color:var(--muted);">{e['created_at']}</small>
            </div>"""
        for e in enquiries
    ) or '<small style="color:var(--muted);">No enquiries sent yet.</small>'

    body = f"""
    <div class="page-banner">
      <div>
        <span class="pill" style="background:rgba(255,255,255,0.18); color:#fff; margin-bottom:8px;">We Are Here 24/7</span>
        <h1>Contact PashuMitra Pet Care</h1>
        <p>Urgent vet guidance, weekend boarding quotes, grooming queries &amp; fast callbacks.</p>
      </div>
      <span class="pill" style="background:#FEF2F2; color:#DC2626; padding:7px 14px; font-size:0.84rem;">
        <span class="pulse-dot"></span> +91 98765 43210
      </span>
    </div>

    <div class="split">
      <div>
        <div class="card card-hover mb-16" style="border-left:5px solid var(--danger); display:flex; gap:14px; align-items:center;">
          <span class="icon-box icon-danger">{ICON_PHONE}</span>
          <div>
            <span class="pill pill-danger">24/7 Emergency Helpline</span>
            <h2 style="font-size:1.45rem; margin:6px 0 2px;">+91 98765 43210</h2>
            <p style="margin:0; color:var(--muted); font-size:0.85rem;">Immediate guidance for accidents, fever, poisoning &amp; sudden illness.</p>
          </div>
        </div>

        <div class="card mb-16" style="display:flex; gap:14px; align-items:flex-start;">
          <span class="icon-box icon-teal">{ICON_CLOCK}</span>
          <div>
            <h3 style="margin-bottom:8px;">Clinic Location &amp; Hours</h3>
            <p style="margin:0 0 6px;"><strong>Address:</strong> Navrangpura Main Road, Ahmedabad, Gujarat 380009</p>
            <p style="margin:0 0 6px;"><strong>Regular Hours:</strong> 9:00 AM – 8:00 PM (Mon – Sun)</p>
            <p style="margin:0 0 6px;"><strong>Emergency Care:</strong> 24/7 Hours Available</p>
            <p style="margin:0;"><strong>Email:</strong> care@pashumitra.care</p>
          </div>
        </div>

        <div class="card">
          <div class="card-title"><span>Recent Enquiries ({len(enquiries)})</span></div>
          {recent_html}
        </div>
      </div>

      <div class="card">
        <div class="card-title"><span>Send Us a Message / Boarding Quote</span></div>
        <form method="POST" action="/contact" class="form-grid">
          <div><label class="flabel">Your Name</label><input type="text" name="name" placeholder="e.g. Patel Family" required></div>
          <div><label class="flabel">Phone / WhatsApp</label><input type="tel" name="phone" placeholder="9876543210" required></div>
          <div class="full"><label class="flabel">Email (Optional)</label><input type="email" name="email" placeholder="you@gmail.com"></div>
          <div class="full"><label class="flabel">Topic</label><select name="topic">{topic_opts}</select></div>
          <div class="full"><label class="flabel">Message</label><textarea name="message" placeholder="Ask about boarding dates, vaccine cost, grooming slot..." required></textarea></div>
          <div class="full"><button type="submit" class="btn btn-accent" style="width:100%; padding:11px;">Submit Enquiry →</button></div>
        </form>
      </div>
    </div>
    """
    return render_page("contact", "Contact", body)
