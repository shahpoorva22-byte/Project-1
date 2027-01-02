"""
pages/appointment.py — Page 4: Elevated Appointment Booking Page.
"""

from datetime import date
from database import SERVICES, VETS
from pages.layout import ICON_CAL, render_page


def render_appointment_page(appts, pet_names, pre_service="", pre_emergency=False):
    srv_opts = "".join(
        f'<option value="{s["name"]}" {"selected" if s["name"] == pre_service else ""}>{s["name"]} ({s["price"]})</option>'
        for s in SERVICES if s["code"] not in ("grooming", "boarding")
    )
    vet_opts = "".join(f'<option value="{v}">{v}</option>' for v in VETS)
    pet_list = "".join(f'<option value="{p}">' for p in pet_names)

    rows = ""
    for a in appts:
        em = '<span class="pill pill-danger">EMERGENCY</span> ' if a["is_emergency"] else ""
        pay_cls = "pill-ok" if a["payment_status"] == "Paid" else ("pill-warn" if a["payment_status"] == "Pay at Clinic" else "pill-danger")
        pay_action = (
            f'<a href="/pay/appointment/{a["id"]}" class="btn btn-accent btn-sm">Pay ₹{a["amount"]:,.0f}</a>'
            if a["payment_status"] == "Pending"
            else f'<span class="pill {pay_cls}">{a["payment_status"]}</span>'
        )
        doc_note_html = (
            f'<div style="font-size:0.78rem; color:var(--primary); margin-top:3px;"><strong>Doctor Note:</strong> {a["doctor_note"]}</div>'
            if a["doctor_note"] else ""
        )
        rows += f"""
        <tr style="{'background:#FEF2F2;' if a['is_emergency'] else ''}">
          <td><strong>{a['appt_date']}</strong><br><small style="color:var(--muted);">{a['appt_time']}</small></td>
          <td>{em}<strong>{a['pet_name']}</strong>{doc_note_html}</td>
          <td>{a['service_name']}</td>
          <td>{a['vet_name']}</td>
          <td>{pay_action}</td>
          <td><span class="pill {'pill-ok' if a['status'] in ('Confirmed','Completed') else 'pill-warn'}">{a['status']}</span></td>
          <td>
            <form method="POST" action="/appointments/{a['id']}/cancel" style="margin:0;">
              <button class="btn btn-danger-soft btn-sm">Cancel</button>
            </form>
          </td>
        </tr>"""

    body = f"""
    <div class="page-banner">
      <div>
        <span class="pill" style="background:rgba(255,255,255,0.18); color:#fff; margin-bottom:8px;">20 Min Slots • Zero Double-Booking</span>
        <h1>Vet Appointments</h1>
        <p>Schedule Emergency Health Check, Full Health Checkup, or General Checkup with our 3 expert vets.</p>
      </div>
      <span class="pill" style="background:#ECFDF5; color:#15803D; padding:7px 14px; font-size:0.8rem;">● 24/7 Emergency Priority Active</span>
    </div>

    <div class="split">
      <div class="card">
        <div class="card-title">
          <span style="display:flex;align-items:center;gap:10px;"><span class="icon-box icon-teal">{ICON_CAL}</span> My Booked Appointments ({len(appts)})</span>
        </div>
        <div class="table-wrap">
          <table>
            <thead><tr><th>Date &amp; Time</th><th>Pet &amp; Doctor Note</th><th>Service</th><th>Doctor &amp; Room</th><th>Payment</th><th>Status</th><th>Action</th></tr></thead>
            <tbody>{rows or '<tr><td colspan="7" style="text-align:center;color:var(--muted);padding:24px;">No appointments booked yet — book your first visit on the right!</td></tr>'}</tbody>
          </table>
        </div>
      </div>

      <div class="card">
        <div class="card-title"><span>+ Book New Appointment</span></div>
        <form method="POST" action="/appointments" class="form-grid">
          <div class="full">
            <label class="flabel">Pet Name</label>
            <input type="text" name="pet_name" list="pet-options" placeholder="e.g. Max" required>
            <datalist id="pet-options">{pet_list}</datalist>
          </div>
          <div class="full">
            <label class="flabel">Service</label>
            <select name="service_name">{srv_opts}</select>
          </div>
          <div class="full">
            <label class="flabel">Doctor &amp; Consultation Room</label>
            <select name="vet_name">{vet_opts}</select>
          </div>
          <div>
            <label class="flabel">Date</label>
            <input type="date" name="appt_date" value="{date.today().isoformat()}" required>
          </div>
          <div>
            <label class="flabel">Time (9 AM – 8 PM)</label>
            <input type="time" name="appt_time" value="10:30" required>
          </div>
          <div class="full" style="background:var(--danger-bg); border:1px solid #FECACA; padding:10px 12px; border-radius:10px;">
            <label style="display:flex; gap:8px; align-items:center; font-weight:600; color:var(--danger); font-size:0.85rem; cursor:pointer;">
              <input type="checkbox" name="is_emergency" value="1" {'checked' if pre_emergency else ''}>
              Emergency Walk-In / Urgent Health Check
            </label>
          </div>
          <div class="full">
            <label class="flabel">Notes / Symptoms</label>
            <textarea name="notes" placeholder="Fever, injury, appetite change, vaccination due..."></textarea>
          </div>
          <div class="full">
            <button type="submit" class="btn btn-accent" style="width:100%; padding:11px;">Confirm Appointment →</button>
          </div>
        </form>
      </div>
    </div>
    """
    return render_page("appointments", "Appointment", body)
