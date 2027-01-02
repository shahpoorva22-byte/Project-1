"""
pages/doctor.py — Live Doctor / Clinic Admin Panel.
Shows EVERY real user's booked slots in real time, highlights NEW bookings with notification badges,
pulls the pet's Disease status automatically, shows Payment status & Revenue,
and lets the Doctor Mark Seen / Complete & write a Doctor Note back to the user!
"""

from pages.layout import ICON_CAL, ICON_SCISSORS, ICON_STETH, render_page


def render_doctor_panel(kpis, appointments, grooming_rows, payments, user_stats, new_alerts):
    appt_rows = ""
    for a in appointments:
        is_new = a["doctor_seen"] == 0
        em_badge = '<span class="pill pill-danger">EMERGENCY</span> ' if a["is_emergency"] else ""
        new_badge = '<span class="pill pill-accent">🔔 NEW</span> ' if is_new else ""
        dis_badge = (
            f'<span class="pill pill-danger">Disease: YES ({a["disease_details"] or "Check"})</span>'
            if (a["has_disease"] or "").lower() == "yes"
            else '<span class="pill pill-ok">No Disease</span>'
        )
        pay_cls = "pill-ok" if a["payment_status"] == "Paid" else ("pill-warn" if a["payment_status"] == "Pay at Clinic" else "pill-danger")
        appt_rows += f"""
        <tr style="{'background:#FFF7F4;' if is_new else ('background:#FEF2F2;' if a['is_emergency'] else '')}">
          <td>
            {new_badge}{em_badge}<strong>{a['appt_date']}</strong><br>
            <small style="color:var(--muted);">{a['appt_time']}</small>
          </td>
          <td>
            <strong>{a['owner_name']}</strong><br>
            <small style="color:var(--muted);">{a['owner_email']} • {a['owner_phone'] or '—'}</small>
          </td>
          <td>
            <strong>{a['pet_name']}</strong><br>
            {dis_badge}
          </td>
          <td>{a['service_name']}<br><small style="color:var(--muted);">{a['vet_name']}</small></td>
          <td>
            <span class="pill {pay_cls}">{a['payment_status']}</span><br>
            <small>₹{a['amount']:,.0f}</small>
          </td>
          <td style="min-width:210px;">
            <form method="POST" action="/doctor/appointment/{a['id']}/update" style="display:flex; flex-direction:column; gap:5px;">
              <input type="text" name="doctor_note" value="{a['doctor_note'] or ''}" placeholder="Doctor note / Rx..." style="padding:5px 8px; font-size:0.78rem;">
              <div style="display:flex; gap:5px; flex-wrap:wrap;">
                <select name="status" style="padding:4px 6px; font-size:0.76rem; flex:1;">
                  <option {'selected' if a['status']=='Confirmed' else ''}>Confirmed</option>
                  <option {'selected' if a['status']=='Completed' else ''}>Completed</option>
                  <option {'selected' if a['status']=='Pending Payment' else ''}>Pending Payment</option>
                  <option {'selected' if a['status']=='Cancelled' else ''}>Cancelled</option>
                </select>
                <button class="btn btn-primary btn-sm">Update</button>
              </div>
            </form>
          </td>
        </tr>"""

    groom_html = ""
    for g in grooming_rows:
        new_badge = '<span class="pill pill-accent">🔔 NEW</span> ' if g["doctor_seen"] == 0 else ""
        anx = '<span class="pill pill-warn">Anxious</span>' if g["is_anxious"] else ""
        pay_cls = "pill-ok" if g["payment_status"] == "Paid" else ("pill-warn" if g["payment_status"] == "Pay at Clinic" else "pill-danger")
        groom_html += f"""
        <tr style="{'background:#FFF7F4;' if g['doctor_seen']==0 else ''}">
          <td>{new_badge}<strong>{g['groom_date']}</strong><br><small>{g['time_slot']}</small></td>
          <td><strong>{g['owner_name']}</strong><br><small style="color:var(--muted);">{g['owner_phone'] or ''}</small></td>
          <td><strong>{g['pet_name']}</strong> {anx}</td>
          <td>{g['groomer_name']}</td>
          <td><span class="pill {pay_cls}">{g['payment_status']}</span><br><small>₹{g['amount']:,.0f}</small></td>
          <td>
            <form method="POST" action="/doctor/grooming/{g['id']}/seen" style="margin:0;">
              <button class="btn btn-sm {'btn-outline' if g['doctor_seen'] else 'btn-primary'}">
                {'Seen ✓' if g['doctor_seen'] else 'Acknowledge'}
              </button>
            </form>
          </td>
        </tr>"""

    user_rows = "".join(
        f"""<tr>
              <td><strong>{u['full_name']}</strong><br><small style="color:var(--muted);">{u['email']}</small></td>
              <td>{u['phone'] or '—'}</td>
              <td><strong>{u['pet_count']}</strong></td>
              <td><strong>{u['appt_count']}</strong> time(s)</td>
              <td><strong>{u['groom_count']}</strong> time(s)</td>
              <td><strong style="color:var(--ok);">₹{u['paid_total']:,.0f}</strong></td>
            </tr>"""
        for u in user_stats
    ) or '<tr><td colspan="6" style="text-align:center;color:var(--muted);padding:18px;">No registered users yet.</td></tr>'

    pay_rows = "".join(
        f"""<tr>
              <td><strong>{p['receipt_no']}</strong><br><small style="color:var(--muted);">{p['paid_at']}</small></td>
              <td>{p['owner_name']}</td>
              <td>{p['service_title']}</td>
              <td>{p['payment_mode']}</td>
              <td><strong>₹{p['amount']:,.2f}</strong></td>
              <td><span class="pill {'pill-ok' if p['payment_status']=='Paid' else 'pill-warn'}">{p['payment_status']}</span></td>
            </tr>"""
        for p in payments
    ) or '<tr><td colspan="6" style="text-align:center;color:var(--muted);padding:18px;">No payments received yet.</td></tr>'

    body = f"""
    <div class="page-banner" style="background:linear-gradient(120deg, #0A4646 0%, #0F5C5C 60%, #D4674B 100%);">
      <div>
        <span class="pill" style="background:rgba(255,255,255,0.2); color:#fff; margin-bottom:8px;">LIVE CLINIC &amp; DOCTOR QUEUE</span>
        <h1>Doctor Dashboard &amp; Real Bookings</h1>
        <p>Every time a user books an appointment, grooming slot, or pays online, it appears right here instantly.</p>
      </div>
      <span class="pill" style="background:{'#FEF2F2' if new_alerts > 0 else '#ECFDF5'}; color:{'#DC2626' if new_alerts > 0 else '#15803D'}; padding:8px 14px; font-size:0.86rem;">
        {'🔔 ' + str(new_alerts) + ' New Unseen Booking(s)!' if new_alerts > 0 else '✓ All Bookings Reviewed'}
      </span>
    </div>

    <div class="grid-4 mb-16">
      <div class="card">
        <div style="font-size:0.78rem; color:var(--muted); font-weight:600;">Total Registered Users</div>
        <div style="font-size:1.75rem; font-weight:800; color:var(--primary);">{kpis['users']}</div>
      </div>
      <div class="card">
        <div style="font-size:0.78rem; color:var(--muted); font-weight:600;">Total Appointments</div>
        <div style="font-size:1.75rem; font-weight:800; color:var(--accent-dark);">{kpis['appts']}</div>
      </div>
      <div class="card">
        <div style="font-size:0.78rem; color:var(--muted); font-weight:600;">Unseen Alerts (New)</div>
        <div style="font-size:1.75rem; font-weight:800; color:var(--danger);">{new_alerts}</div>
      </div>
      <div class="card">
        <div style="font-size:0.78rem; color:var(--muted); font-weight:600;">Total Payments Received</div>
        <div style="font-size:1.75rem; font-weight:800; color:var(--ok);">₹{kpis['revenue']:,.0f}</div>
      </div>
    </div>

    <div class="card">
      <div class="card-title">
        <span style="display:flex;align-items:center;gap:10px;"><span class="icon-box icon-teal">{ICON_CAL}</span> Incoming Vet Appointments (All Users)</span>
      </div>
      <div class="table-wrap">
        <table>
          <thead><tr><th>Date &amp; Time</th><th>Pet Parent</th><th>Pet &amp; Disease</th><th>Service &amp; Vet</th><th>Payment</th><th>Doctor Action / Note</th></tr></thead>
          <tbody>{appt_rows or '<tr><td colspan="6" style="text-align:center;color:var(--muted);padding:22px;">No user has booked an appointment yet.</td></tr>'}</tbody>
        </table>
      </div>
    </div>

    <div class="card">
      <div class="card-title">
        <span style="display:flex;align-items:center;gap:10px;"><span class="icon-box icon-accent">{ICON_SCISSORS}</span> Incoming Grooming Slots</span>
      </div>
      <div class="table-wrap">
        <table>
          <thead><tr><th>Date &amp; Slot</th><th>Pet Parent</th><th>Pet</th><th>Groomer</th><th>Payment</th><th>Acknowledge</th></tr></thead>
          <tbody>{groom_html or '<tr><td colspan="6" style="text-align:center;color:var(--muted);padding:22px;">No grooming slots booked yet.</td></tr>'}</tbody>
        </table>
      </div>
    </div>

    <div class="grid-2 mt-16">
      <div class="card">
        <div class="card-title">
          <span style="display:flex;align-items:center;gap:10px;"><span class="icon-box icon-danger">{ICON_STETH}</span> Real User Activity (How Many Times Applied)</span>
        </div>
        <div class="table-wrap">
          <table>
            <thead><tr><th>User</th><th>Phone</th><th>Pets</th><th>Vet Appts</th><th>Grooming</th><th>Paid</th></tr></thead>
            <tbody>{user_rows}</tbody>
          </table>
        </div>
      </div>

      <div class="card">
        <div class="card-title"><span>Payment Transactions</span></div>
        <div class="table-wrap">
          <table>
            <thead><tr><th>Receipt</th><th>User</th><th>Service</th><th>Mode</th><th>Amount</th><th>Status</th></tr></thead>
            <tbody>{pay_rows}</tbody>
          </table>
        </div>
      </div>
    </div>
    """
    return render_page("doctor", "Doctor Panel", body, new_alerts=new_alerts)
