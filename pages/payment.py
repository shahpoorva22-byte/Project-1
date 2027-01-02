"""
pages/payment.py — Secure-looking UPI (with SVG QR code), Card & Cash Payment Checkout + Printable Receipt.
Every payment is saved in SQLite `payments` table and updates the booking status immediately.
"""

from pages.layout import render_page


def _upi_qr_svg(receipt_seed):
    """Deterministic crisp decorative SVG QR pattern for UPI demo checkout."""
    cells = []
    # Finder corners
    for ox, oy in [(0, 0), (14, 0), (0, 14)]:
        cells.append(f'<rect x="{ox*6}" y="{oy*6}" width="42" height="42" rx="4" fill="#0F5C5C"/>')
        cells.append(f'<rect x="{ox*6+6}" y="{oy*6+6}" width="30" height="30" rx="2" fill="#FFFFFF"/>')
        cells.append(f'<rect x="{ox*6+12}" y="{oy*6+12}" width="18" height="18" rx="2" fill="#0F5C5C"/>')
    # Deterministic data blocks
    for r in range(21):
        for c in range(21):
            in_corner = (r < 7 and c < 7) or (r < 7 and c >= 14) or (r >= 14 and c < 7)
            if in_corner:
                continue
            if ((r * 31 + c * 17 + receipt_seed * 13) % 3) == 0:
                cells.append(f'<rect x="{c*6+1}" y="{r*6+1}" width="5" height="5" rx="1" fill="#0F5C5C"/>')
    return f'<svg width="136" height="136" viewBox="0 0 126 126" aria-label="UPI QR Code">{"".join(cells)}</svg>'


def render_payment_page(booking_type, booking, title_text, amount):
    qr_svg = _upi_qr_svg(booking["id"] + (100 if booking_type == "grooming" else 0))
    gst = round(amount * 0.18, 2) if booking_type == "grooming" else 0.0
    total = round(amount + gst, 2)
    tax_label = "GST (18% Grooming Service)" if booking_type == "grooming" else "GST (0% Medical Consultation)"

    body = f"""
    <div class="page-banner">
      <div>
        <span class="pill" style="background:rgba(255,255,255,0.18); color:#fff; margin-bottom:8px;">Secure Checkout</span>
        <h1>Complete Payment</h1>
        <p>Pay via UPI, Card, or Cash at Clinic — your booking reaches the Doctor's live queue immediately.</p>
      </div>
      <span class="pill" style="background:#FFFBEB; color:#B45309; padding:8px 14px; font-size:0.9rem;">Amount Due: ₹{total:,.2f}</span>
    </div>

    <div class="split">
      <div class="card">
        <div class="card-title"><span>Choose Payment Method</span></div>
        <form method="POST" action="/pay/{booking_type}/{booking['id']}">
          <div style="display:grid; gap:12px; margin-bottom:16px;">
            <label style="border:2px solid var(--primary); background:var(--sage-soft); border-radius:12px; padding:14px; display:flex; align-items:center; justify-content:space-between; cursor:pointer;">
              <span style="display:flex; align-items:center; gap:10px;">
                <input type="radio" name="payment_mode" value="UPI" checked>
                <span><strong>UPI (GPay / PhonePe / Paytm)</strong><br><small style="color:var(--muted);">Instant confirmation • pashumitra@upi</small></span>
              </span>
              <span class="pill pill-ok">Fastest</span>
            </label>

            <label style="border:1px solid var(--border); background:#fff; border-radius:12px; padding:14px; display:flex; align-items:center; gap:10px; cursor:pointer;">
              <input type="radio" name="payment_mode" value="Card">
              <span><strong>Debit / Credit Card</strong><br><small style="color:var(--muted);">Visa, Mastercard, RuPay</small></span>
            </label>

            <label style="border:1px solid var(--border); background:#fff; border-radius:12px; padding:14px; display:flex; align-items:center; gap:10px; cursor:pointer;">
              <input type="radio" name="payment_mode" value="Cash">
              <span><strong>Cash at Clinic Counter</strong><br><small style="color:var(--muted);">Slot is sent to Doctor now, pay on arrival</small></span>
            </label>
          </div>

          <div style="margin-bottom:16px;">
            <label class="flabel">UPI Transaction ID / Reference (Optional)</label>
            <input type="text" name="txn_ref" placeholder="e.g. UPI4021983321 (auto-generated if blank)">
          </div>

          <button type="submit" class="btn btn-accent" style="width:100%; padding:13px; font-size:0.96rem;">
            Confirm Payment of ₹{total:,.2f} →
          </button>
        </form>
      </div>

      <div class="card">
        <div class="card-title"><span>Order Summary &amp; Scan UPI</span></div>
        <div style="text-align:center; padding:12px; background:var(--canvas); border:1px dashed var(--primary); border-radius:12px; margin-bottom:16px;">
          {qr_svg}
          <div style="margin-top:8px; font-weight:700; color:var(--primary); font-size:0.86rem;">pashumitra@upi</div>
          <small style="color:var(--muted);">Demo QR Code for Hackathon Checkout</small>
        </div>

        <div style="display:flex; flex-direction:column; gap:8px; font-size:0.88rem;">
          <div style="display:flex; justify-content:space-between;"><span>Service</span><strong>{title_text}</strong></div>
          <div style="display:flex; justify-content:space-between;"><span>Pet</span><strong>{booking['pet_name']}</strong></div>
          <div style="display:flex; justify-content:space-between;"><span>Base Fee</span><strong>₹{amount:,.2f}</strong></div>
          <div style="display:flex; justify-content:space-between; color:var(--muted);"><span>{tax_label}</span><span>₹{gst:,.2f}</span></div>
          <div style="display:flex; justify-content:space-between; padding-top:10px; border-top:1px solid var(--border); font-size:1.1rem; color:var(--primary);">
            <strong>Total Payable</strong><strong>₹{total:,.2f}</strong>
          </div>
        </div>
      </div>
    </div>
    """
    return render_page("appointments" if booking_type == "appointment" else "grooming", "Payment Checkout", body)


def render_receipt_page(payment):
    st_cls = "pill-ok" if payment["payment_status"] == "Paid" else "pill-warn"
    body = f"""
    <div class="card" style="max-width:600px; margin:0 auto; border-top:6px solid var(--primary);">
      <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px; margin-bottom:16px;">
        <div>
          <span class="pill {st_cls}">{payment['payment_status']}</span>
          <h1 style="font-size:1.5rem; margin-top:6px; color:var(--primary);">Payment Receipt</h1>
        </div>
        <div style="text-align:right; font-size:0.84rem; color:var(--muted);">
          <strong style="color:var(--ink); display:block;">{payment['receipt_no']}</strong>
          {payment['paid_at']}
        </div>
      </div>

      <div style="background:var(--canvas); border:1px solid var(--border); border-radius:12px; padding:16px; display:flex; flex-direction:column; gap:10px; font-size:0.9rem;">
        <div style="display:flex; justify-content:space-between;"><span>Service</span><strong>{payment['service_title']}</strong></div>
        <div style="display:flex; justify-content:space-between;"><span>Payment Mode</span><strong>{payment['payment_mode']}</strong></div>
        <div style="display:flex; justify-content:space-between;"><span>Reference ID</span><strong>{payment['txn_ref']}</strong></div>
        <div style="display:flex; justify-content:space-between; padding-top:10px; border-top:1px solid var(--border); font-size:1.15rem; color:var(--primary);">
          <strong>Total Amount</strong><strong>₹{payment['amount']:,.2f}</strong>
        </div>
      </div>

      <div class="alert alert-success mt-16">
        <span>Your booking has been sent directly to the <strong>Doctor's live notification queue</strong>!</span>
      </div>

      <div style="display:flex; gap:10px; flex-wrap:wrap; margin-top:16px;" class="no-print">
        <button onclick="window.print()" class="btn btn-outline">Print Receipt</button>
        <a href="/appointments" class="btn btn-primary">My Appointments</a>
        <a href="/dashboard" class="btn btn-accent">Back to Dashboard</a>
      </div>
    </div>
    """
    return render_page("appointments", f"Receipt {payment['receipt_no']}", body)
