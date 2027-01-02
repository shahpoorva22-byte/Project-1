"""
pages/grooming.py — Page 5: Elevated Grooming Time Scheduler.
"""

from datetime import date
from database import GROOMERS
from pages.layout import ICON_SCISSORS, render_page

TIME_SLOTS = [
    "09:00 AM - 10:00 AM",
    "10:00 AM - 11:00 AM",
    "11:00 AM - 12:00 PM",
    "12:00 PM - 01:00 PM",
    "02:00 PM - 03:00 PM",
    "03:00 PM - 04:00 PM",
    "04:00 PM - 05:00 PM",
    "05:00 PM - 06:00 PM",
    "06:00 PM - 07:00 PM",
    "07:00 PM - 08:00 PM",
]


def render_grooming_page(bookings, pet_names):
    groomer_cards = "".join(
        f"""<div class="card card-hover" style="padding:16px; display:flex; gap:12px; align-items:center;">
              <div style="width:44px;height:44px;border-radius:50%;background:{'#FFFBEB' if g['senior'] else 'var(--sage)'};color:{'var(--warn)' if g['senior'] else 'var(--primary)'};display:grid;place-items:center;font-weight:800;font-size:1rem;flex-shrink:0;">{g['name'][0]}</div>
              <div>
                <div style="display:flex; align-items:center; gap:6px; flex-wrap:wrap;">
                  <strong>{g['name']}</strong>
                  {'<span class="pill pill-warn">Senior</span>' if g['senior'] else '<span class="pill pill-teal">Groomer</span>'}
                </div>
                <small style="color:var(--muted); display:block; margin-top:2px;">{g['note']}</small>
              </div>
            </div>"""
        for g in GROOMERS
    )

    slot_opts = "".join(f'<option value="{t}">{t}</option>' for t in TIME_SLOTS)
    groomer_opts = "".join(
        f'<option value="{g["name"]}">{g["name"]}{" (Senior — Anxious Dogs)" if g["senior"] else ""}</option>'
        for g in GROOMERS
    )
    pet_list = "".join(f'<option value="{p}">' for p in pet_names)

    rows = ""
    for b in bookings:
        anx = '<span class="pill pill-warn">Anxious • Senior Only</span>' if b["is_anxious"] else ""
        pay_cls = "pill-ok" if b["payment_status"] == "Paid" else ("pill-warn" if b["payment_status"] == "Pay at Clinic" else "pill-danger")
        pay_action = (
            f'<a href="/pay/grooming/{b["id"]}" class="btn btn-accent btn-sm">Pay ₹1,770</a>'
            if b["payment_status"] == "Pending"
            else f'<span class="pill {pay_cls}">{b["payment_status"]}</span>'
        )
        rows += f"""
        <tr>
          <td><strong>{b['groom_date']}</strong><br><small style="color:var(--muted);">{b['time_slot']}</small></td>
          <td><strong>{b['pet_name']}</strong> {anx}</td>
          <td>{b['groomer_name']}</td>
          <td>{pay_action}</td>
          <td><span class="pill {'pill-ok' if b['status']=='Booked' else 'pill-warn'}">{b['status']}</span></td>
          <td>
            <form method="POST" action="/grooming/{b['id']}/cancel" style="margin:0;">
              <button class="btn btn-danger-soft btn-sm">Cancel</button>
            </form>
          </td>
        </tr>"""

    body = f"""
    <div class="page-banner" style="background:linear-gradient(120deg, #0F5C5C 0%, #246F6B 55%, #C96449 100%);">
      <div>
        <span class="pill" style="background:rgba(255,255,255,0.18); color:#fff; margin-bottom:8px;">₹1,500 • 60 Min Full Session</span>
        <h1>Grooming Time</h1>
        <p>Warm bath, haircut, nail trim &amp; ear cleaning — open 9:00 AM to 8:00 PM.</p>
      </div>
      <span class="pill" style="background:#FFFBEB; color:#B45309; padding:7px 14px; font-size:0.8rem;">Anxious dogs → Senior Groomer Priya M.</span>
    </div>

    <div class="grid-4 mb-16">{groomer_cards}</div>

    <div class="split">
      <div class="card">
        <div class="card-title">
          <span style="display:flex;align-items:center;gap:10px;"><span class="icon-box icon-accent">{ICON_SCISSORS}</span> Scheduled Sessions ({len(bookings)})</span>
        </div>
        <div class="table-wrap">
          <table>
            <thead><tr><th>Date &amp; Slot</th><th>Pet</th><th>Groomer</th><th>Payment</th><th>Status</th><th>Action</th></tr></thead>
            <tbody>{rows or '<tr><td colspan="6" style="text-align:center;color:var(--muted);padding:24px;">No grooming bookings yet — pick your first slot on the right!</td></tr>'}</tbody>
          </table>
        </div>
      </div>

      <div class="card">
        <div class="card-title"><span>+ Book Grooming Time</span></div>
        <form method="POST" action="/grooming" class="form-grid">
          <div class="full">
            <label class="flabel">Pet Name</label>
            <input type="text" name="pet_name" list="groom-pets" placeholder="e.g. Bella" required>
            <datalist id="groom-pets">{pet_list}</datalist>
          </div>
          <div>
            <label class="flabel">Date</label>
            <input type="date" name="groom_date" value="{date.today().isoformat()}" required>
          </div>
          <div>
            <label class="flabel">60-Min Time Slot</label>
            <select name="time_slot">{slot_opts}</select>
          </div>
          <div class="full">
            <label class="flabel">Preferred Groomer</label>
            <select name="groomer_name">{groomer_opts}</select>
          </div>
          <div class="full" style="background:var(--warn-bg); border:1px solid #FDE68A; padding:10px 12px; border-radius:10px;">
            <label style="display:flex; gap:8px; align-items:center; font-size:0.85rem; font-weight:600; color:var(--warn); cursor:pointer;">
              <input type="checkbox" name="is_anxious" value="1">
              My pet is anxious or reactive (auto-assign Priya M.)
            </label>
          </div>
          <div class="full">
            <label class="flabel">Special Notes</label>
            <input type="text" name="notes" placeholder="e.g. Sensitive ears, trim paws lightly">
          </div>
          <div class="full">
            <button type="submit" class="btn btn-accent" style="width:100%; padding:11px;">Book Grooming Slot →</button>
          </div>
        </form>
      </div>
    </div>
    """
    return render_page("grooming", "Grooming Time", body)
