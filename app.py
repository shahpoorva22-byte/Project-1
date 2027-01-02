"""
app.py — PashuMitra Pet Care (100% REAL User Data + Doctor Live Panel + Payment Flow).
Pages:
  1. /login            — Login & Sign Up (+ Login email notification)
  2. /dashboard        — Home Dashboard (real counts, 24/7 highlights & services)
  3. /services         — All Services & pricing
  4. /appointments     — Vet Appointment Booking (zero double-booking -> redirects to Payment)
  5. /grooming         — Grooming Time (60-min slots, anxious -> Priya M. -> redirects to Payment)
  6. /pet-record       — Pet Health & Disease Record (linked automatically to Doctor panel!)
  7. /contact          — 24/7 Helpline & Enquiry form
  +  /pay/<type>/<id>  — UPI QR / Card / Cash Payment Checkout & Printable Receipt
  +  /doctor           — Live Doctor / Admin Panel (sees EVERY user's bookings, disease status, payments & notes!)
"""

import os
import secrets
import smtplib
from datetime import datetime
from email.message import EmailMessage
from functools import wraps
from flask import Flask, flash, redirect, request, session, url_for
from werkzeug.security import check_password_hash, generate_password_hash

from database import DB_PATH, SERVICE_PRICES, get_db, init_db
from pages.appointment import render_appointment_page
from pages.auth_page import render_auth_page
from pages.contact import render_contact_page
from pages.dashboard import render_dashboard
from pages.doctor import render_doctor_panel
from pages.grooming import render_grooming_page
from pages.payment import render_payment_page, render_receipt_page
from pages.pet_record import render_pet_record_page
from pages.services import render_services_page

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "pashumitra-real-app-secret-2027")


def load_env_file():
    """Auto-load KEY=VALUE pairs from .env if present."""
    env_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env")
    if not os.path.exists(env_path):
        return
    with open(env_path, "r", encoding="utf-8") as fh:
        for raw in fh:
            line = raw.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, val = line.split("=", 1)
            key, val = key.strip(), val.strip().strip('"').strip("'")
            if key and key not in os.environ:
                os.environ[key] = val


load_env_file()
init_db()


# ------------------------------------------------------------------
# Email Notification Helper (Login + Doctor Booking Alert)
# ------------------------------------------------------------------

def send_email_alert(to_email, subject, body):
    """Send real email via SMTP if configured; otherwise save safely to email_logs & terminal."""
    smtp_host = os.environ.get("SMTP_HOST", "smtp.gmail.com").strip()
    smtp_port = int(os.environ.get("SMTP_PORT", "587").strip())
    smtp_user = os.environ.get("SMTP_USER", "").strip()
    smtp_pass = os.environ.get("SMTP_PASS", "").replace(" ", "").strip()

    delivery_status = "simulated"
    if smtp_user and smtp_pass:
        try:
            msg = EmailMessage()
            msg["Subject"] = subject
            msg["From"] = smtp_user
            msg["To"] = to_email
            msg.set_content(body)
            with smtplib.SMTP(smtp_host, smtp_port, timeout=12) as server:
                server.starttls()
                server.login(smtp_user, smtp_pass)
                server.send_message(msg)
            delivery_status = "sent"
        except Exception as exc:
            delivery_status = "error"
            print(f"[EMAIL ERROR] Could not send to {to_email}: {exc}")

    conn = get_db()
    conn.execute(
        "INSERT INTO email_logs (to_email, subject, body, delivery_status) VALUES (?, ?, ?, ?)",
        (to_email, subject, body, delivery_status),
    )
    conn.commit()
    conn.close()
    print(f"[EMAIL - {delivery_status.upper()}] To: {to_email} | {subject}")
    return delivery_status


def notify_doctor_booking(owner_name, pet_name, service_title, when_str, payment_note):
    """Notify the Doctor account whenever a real user books or pays for a slot."""
    send_email_alert(
        "doctor@pashumitra.care",
        f"New Booking: {pet_name} — {service_title}",
        f"New booking received from {owner_name}.\nPet: {pet_name}\nService: {service_title}\nSlot: {when_str}\nPayment: {payment_note}\nOpen Doctor Panel: http://127.0.0.1:5000/doctor",
    )


def unread_doctor_alerts(conn):
    a = conn.execute("SELECT COUNT(*) FROM appointments WHERE doctor_seen=0 AND status!='Cancelled'").fetchone()[0]
    g = conn.execute("SELECT COUNT(*) FROM grooming_bookings WHERE doctor_seen=0 AND status!='Cancelled'").fetchone()[0]
    return a + g


# ------------------------------------------------------------------
# Auth Guards
# ------------------------------------------------------------------

def login_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if "user_id" not in session:
            return redirect(url_for("login"))
        return fn(*args, **kwargs)
    return wrapper


def doctor_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if "user_id" not in session:
            return redirect(url_for("login"))
        if session.get("role") != "doctor":
            flash("Doctor Panel is restricted to the clinic Doctor account.", "warning")
            return redirect(url_for("dashboard"))
        return fn(*args, **kwargs)
    return wrapper


# ------------------------------------------------------------------
# Page 1: Login & Sign Up
# ------------------------------------------------------------------

@app.route("/")
def root():
    if "user_id" not in session:
        return redirect(url_for("login"))
    return redirect(url_for("doctor_panel" if session.get("role") == "doctor" else "dashboard"))


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        conn = get_db()
        user = conn.execute("SELECT * FROM users WHERE lower(email)=?", (email,)).fetchone()
        conn.close()

        if not user or not check_password_hash(user["password_hash"], password):
            flash("Wrong email or password. Sign up as a new Pet Parent or use Doctor demo login.", "error")
            return render_auth_page("login")

        session["user_id"] = user["id"]
        session["user_name"] = user["full_name"]
        session["user_email"] = user["email"]
        session["role"] = user["role"]

        now_str = datetime.now().strftime("%d %b %Y, %I:%M %p")
        send_email_alert(
            user["email"],
            "PashuMitra Pet Care — Login Successfully!",
            f"Hello {user['full_name']},\n\nYou logged in successfully to PashuMitra Pet Care on {now_str}.",
        )
        flash(f"Welcome, {user['full_name']}! Login successful.", "success")
        return redirect(url_for("doctor_panel" if user["role"] == "doctor" else "dashboard"))

    return render_auth_page("login")


@app.route("/signup", methods=["POST"])
def signup():
    full_name = request.form.get("full_name", "").strip()
    email = request.form.get("email", "").strip().lower()
    phone = request.form.get("phone", "").strip()
    password = request.form.get("password", "")

    conn = get_db()
    if conn.execute("SELECT 1 FROM users WHERE lower(email)=?", (email,)).fetchone():
        conn.close()
        flash("This email is already registered. Please login instead.", "error")
        return render_auth_page("signup")

    conn.execute(
        "INSERT INTO users (full_name, email, phone, password_hash, role) VALUES (?, ?, ?, ?, 'user')",
        (full_name, email, phone, generate_password_hash(password)),
    )
    conn.commit()
    conn.close()
    flash("Real account created! Login now — your dashboard starts fresh with 0 records.", "success")
    return redirect(url_for("login"))


@app.route("/logout")
def logout():
    session.clear()
    flash("Logged out successfully.", "info")
    return redirect(url_for("login"))


# ------------------------------------------------------------------
# Page 2: Dashboard (Home) — Real Counts Only
# ------------------------------------------------------------------

@app.route("/dashboard")
@login_required
def dashboard():
    uid = session["user_id"]
    conn = get_db()
    stats = {
        "pets": conn.execute("SELECT COUNT(*) FROM pets WHERE user_id=?", (uid,)).fetchone()[0],
        "appts": conn.execute("SELECT COUNT(*) FROM appointments WHERE user_id=? AND status!='Cancelled'", (uid,)).fetchone()[0],
        "grooming": conn.execute("SELECT COUNT(*) FROM grooming_bookings WHERE user_id=? AND status!='Cancelled'", (uid,)).fetchone()[0],
        "diseases": conn.execute("SELECT COUNT(*) FROM pets WHERE user_id=? AND has_disease='Yes'", (uid,)).fetchone()[0],
    }
    last_email = conn.execute(
        "SELECT * FROM email_logs WHERE to_email=? ORDER BY id DESC LIMIT 1",
        (session.get("user_email", ""),),
    ).fetchone()
    new_alerts = unread_doctor_alerts(conn) if session.get("role") == "doctor" else 0
    conn.close()
    return render_dashboard(stats, last_email)


# ------------------------------------------------------------------
# Page 3: Services
# ------------------------------------------------------------------

@app.route("/services")
@login_required
def services():
    return render_services_page()


# ------------------------------------------------------------------
# Page 4: Appointment (Creates real row -> redirects to Payment!)
# ------------------------------------------------------------------

@app.route("/appointments", methods=["GET", "POST"])
@login_required
def appointments():
    uid = session["user_id"]
    conn = get_db()

    if request.method == "POST":
        vet_name = request.form["vet_name"]
        appt_date = request.form["appt_date"]
        appt_time = request.form["appt_time"]
        service_name = request.form["service_name"]
        amount = SERVICE_PRICES.get(service_name, 500)

        clash = conn.execute(
            "SELECT pet_name FROM appointments WHERE vet_name=? AND appt_date=? AND appt_time=? AND status!='Cancelled'",
            (vet_name, appt_date, appt_time),
        ).fetchone()
        if clash:
            conn.close()
            flash(f"Double-booking blocked! {vet_name} already has a booking at {appt_time}.", "error")
            return redirect(url_for("appointments"))

        cur = conn.cursor()
        cur.execute(
            """INSERT INTO appointments (user_id, pet_name, service_name, vet_name, appt_date, appt_time, is_emergency, notes, amount, payment_status, status, doctor_seen)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 'Pending', 'Pending Payment', 0)""",
            (
                uid,
                request.form["pet_name"].strip(),
                service_name,
                vet_name,
                appt_date,
                appt_time,
                1 if request.form.get("is_emergency") else 0,
                request.form.get("notes", "").strip(),
                amount,
            ),
        )
        appt_id = cur.lastrowid
        conn.commit()
        conn.close()
        flash("Slot held! Complete payment below to confirm & notify the Doctor.", "info")
        return redirect(url_for("pay_booking", booking_type="appointment", booking_id=appt_id))

    rows = conn.execute(
        "SELECT * FROM appointments WHERE user_id=? AND status!='Cancelled' ORDER BY id DESC",
        (uid,),
    ).fetchall()
    pet_names = [r["name"] for r in conn.execute("SELECT name FROM pets WHERE user_id=?", (uid,)).fetchall()]
    conn.close()
    return render_appointment_page(
        rows, pet_names,
        request.args.get("service", ""),
        request.args.get("emergency") == "1",
    )


@app.route("/appointments/<int:appt_id>/cancel", methods=["POST"])
@login_required
def cancel_appointment(appt_id):
    conn = get_db()
    conn.execute("UPDATE appointments SET status='Cancelled' WHERE id=? AND user_id=?", (appt_id, session["user_id"]))
    conn.commit()
    conn.close()
    flash("Appointment cancelled.", "info")
    return redirect(url_for("appointments"))


# ------------------------------------------------------------------
# Page 5: Grooming Time (Creates real row -> redirects to Payment!)
# ------------------------------------------------------------------

@app.route("/grooming", methods=["GET", "POST"])
@login_required
def grooming():
    uid = session["user_id"]
    conn = get_db()

    if request.method == "POST":
        is_anxious = 1 if request.form.get("is_anxious") else 0
        groomer = "Priya M." if is_anxious else request.form["groomer_name"]
        g_date = request.form["groom_date"]
        slot = request.form["time_slot"]

        clash = conn.execute(
            "SELECT pet_name FROM grooming_bookings WHERE groomer_name=? AND groom_date=? AND time_slot=? AND status!='Cancelled'",
            (groomer, g_date, slot),
        ).fetchone()
        if clash:
            conn.close()
            flash(f"{groomer} is already booked at {slot}. Please pick another slot.", "error")
            return redirect(url_for("grooming"))

        cur = conn.cursor()
        cur.execute(
            """INSERT INTO grooming_bookings (user_id, pet_name, groomer_name, groom_date, time_slot, is_anxious, notes, amount, payment_status, status, doctor_seen)
               VALUES (?, ?, ?, ?, ?, ?, ?, 1500, 'Pending', 'Pending Payment', 0)""",
            (uid, request.form["pet_name"].strip(), groomer, g_date, slot, is_anxious, request.form.get("notes", "").strip()),
        )
        gid = cur.lastrowid
        conn.commit()
        conn.close()
        flash("Grooming slot held! Complete payment below to confirm.", "info")
        return redirect(url_for("pay_booking", booking_type="grooming", booking_id=gid))

    rows = conn.execute(
        "SELECT * FROM grooming_bookings WHERE user_id=? AND status!='Cancelled' ORDER BY id DESC",
        (uid,),
    ).fetchall()
    pet_names = [r["name"] for r in conn.execute("SELECT name FROM pets WHERE user_id=?", (uid,)).fetchall()]
    conn.close()
    return render_grooming_page(rows, pet_names)


@app.route("/grooming/<int:gid>/cancel", methods=["POST"])
@login_required
def cancel_grooming(gid):
    conn = get_db()
    conn.execute("UPDATE grooming_bookings SET status='Cancelled' WHERE id=? AND user_id=?", (gid, session["user_id"]))
    conn.commit()
    conn.close()
    flash("Grooming slot cancelled.", "info")
    return redirect(url_for("grooming"))


# ------------------------------------------------------------------
# Payment Checkout & Receipt (UPI / Card / Cash)
# ------------------------------------------------------------------

@app.route("/pay/<booking_type>/<int:booking_id>", methods=["GET", "POST"])
@login_required
def pay_booking(booking_type, booking_id):
    if booking_type not in ("appointment", "grooming"):
        return redirect(url_for("dashboard"))

    uid = session["user_id"]
    conn = get_db()
    table = "appointments" if booking_type == "appointment" else "grooming_bookings"
    booking = conn.execute(f"SELECT * FROM {table} WHERE id=? AND user_id=?", (booking_id, uid)).fetchone()
    if not booking:
        conn.close()
        flash("Booking not found.", "error")
        return redirect(url_for("dashboard"))

    title_text = booking["service_name"] if booking_type == "appointment" else f"Full Grooming ({booking['groomer_name']})"
    base_amount = float(booking["amount"])
    total_amount = round(base_amount * 1.18, 2) if booking_type == "grooming" else base_amount

    if request.method == "POST":
        mode = request.form.get("payment_mode", "UPI")
        txn_ref = request.form.get("txn_ref", "").strip() or f"{mode}-{secrets.token_hex(3).upper()}"
        pay_status = "Pending Cash" if mode == "Cash" else "Paid"
        book_pay_status = "Pay at Clinic" if mode == "Cash" else "Paid"
        book_status = "Confirmed" if booking_type == "appointment" else "Booked"
        receipt_no = f"PM-PAY-{secrets.token_hex(3).upper()}"

        cur = conn.cursor()
        cur.execute(
            """INSERT INTO payments (receipt_no, user_id, booking_type, booking_id, service_title, amount, payment_mode, payment_status, txn_ref)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (receipt_no, uid, booking_type, booking_id, title_text, total_amount, mode, pay_status, txn_ref),
        )
        pay_id = cur.lastrowid
        cur.execute(
            f"UPDATE {table} SET payment_status=?, status=?, doctor_seen=0 WHERE id=?",
            (book_pay_status, book_status, booking_id),
        )
        conn.commit()
        conn.close()

        when_str = (
            f"{booking['appt_date']} at {booking['appt_time']}"
            if booking_type == "appointment"
            else f"{booking['groom_date']} ({booking['time_slot']})"
        )
        notify_doctor_booking(session["user_name"], booking["pet_name"], title_text, when_str, f"{book_pay_status} ({mode} • ₹{total_amount:,.2f})")
        flash("Payment recorded! Your booking is now live on the Doctor's queue.", "success")
        return redirect(url_for("payment_receipt", payment_id=pay_id))

    conn.close()
    return render_payment_page(booking_type, booking, title_text, base_amount)


@app.route("/receipt/<int:payment_id>")
@login_required
def payment_receipt(payment_id):
    conn = get_db()
    payment = conn.execute("SELECT * FROM payments WHERE id=? AND user_id=?", (payment_id, session["user_id"])).fetchone()
    conn.close()
    if not payment:
        flash("Receipt not found.", "error")
        return redirect(url_for("dashboard"))
    return render_receipt_page(payment)


# ------------------------------------------------------------------
# Live Doctor / Clinic Admin Panel
# ------------------------------------------------------------------

@app.route("/doctor")
@doctor_required
def doctor_panel():
    conn = get_db()
    appointments = conn.execute(
        """SELECT a.*, u.full_name AS owner_name, u.email AS owner_email, u.phone AS owner_phone,
                  (SELECT p.has_disease FROM pets p WHERE p.user_id=a.user_id AND lower(p.name)=lower(a.pet_name) LIMIT 1) AS has_disease,
                  (SELECT p.disease_details FROM pets p WHERE p.user_id=a.user_id AND lower(p.name)=lower(a.pet_name) LIMIT 1) AS disease_details
           FROM appointments a JOIN users u ON u.id=a.user_id
           WHERE a.status != 'Cancelled'
           ORDER BY a.doctor_seen ASC, a.is_emergency DESC, a.id DESC"""
    ).fetchall()

    grooming_rows = conn.execute(
        """SELECT g.*, u.full_name AS owner_name, u.phone AS owner_phone
           FROM grooming_bookings g JOIN users u ON u.id=g.user_id
           WHERE g.status != 'Cancelled'
           ORDER BY g.doctor_seen ASC, g.id DESC"""
    ).fetchall()

    payments = conn.execute(
        """SELECT pay.*, u.full_name AS owner_name
           FROM payments pay JOIN users u ON u.id=pay.user_id
           ORDER BY pay.id DESC"""
    ).fetchall()

    user_stats = conn.execute(
        """SELECT u.full_name, u.email, u.phone,
                  (SELECT COUNT(*) FROM pets p WHERE p.user_id=u.id) AS pet_count,
                  (SELECT COUNT(*) FROM appointments a WHERE a.user_id=u.id AND a.status!='Cancelled') AS appt_count,
                  (SELECT COUNT(*) FROM grooming_bookings g WHERE g.user_id=u.id AND g.status!='Cancelled') AS groom_count,
                  (SELECT COALESCE(SUM(pay.amount),0) FROM payments pay WHERE pay.user_id=u.id AND pay.payment_status='Paid') AS paid_total
           FROM users u WHERE u.role='user' ORDER BY u.id DESC"""
    ).fetchall()

    kpis = {
        "users": len(user_stats),
        "appts": len(appointments),
        "revenue": sum(p["amount"] for p in payments if p["payment_status"] == "Paid"),
    }
    new_alerts = unread_doctor_alerts(conn)
    conn.close()
    return render_doctor_panel(kpis, appointments, grooming_rows, payments, user_stats, new_alerts)


@app.route("/doctor/appointment/<int:appt_id>/update", methods=["POST"])
@doctor_required
def doctor_update_appt(appt_id):
    conn = get_db()
    conn.execute(
        "UPDATE appointments SET status=?, doctor_note=?, doctor_seen=1 WHERE id=?",
        (request.form["status"], request.form.get("doctor_note", "").strip(), appt_id),
    )
    conn.commit()
    conn.close()
    flash("Booking updated & Doctor note sent back to the pet parent!", "success")
    return redirect(url_for("doctor_panel"))


@app.route("/doctor/grooming/<int:gid>/seen", methods=["POST"])
@doctor_required
def doctor_seen_grooming(gid):
    conn = get_db()
    conn.execute("UPDATE grooming_bookings SET doctor_seen=1 WHERE id=?", (gid,))
    conn.commit()
    conn.close()
    flash("Grooming booking acknowledged!", "info")
    return redirect(url_for("doctor_panel"))


# ------------------------------------------------------------------
# Page 6: Pet Record
# ------------------------------------------------------------------

@app.route("/pet-record", methods=["GET", "POST"])
@login_required
def pet_record():
    uid = session["user_id"]
    conn = get_db()

    if request.method == "POST":
        has_disease = request.form.get("has_disease", "No")
        details = request.form.get("disease_details", "").strip()
        if not details:
            details = "Under treatment" if has_disease == "Yes" else "Healthy — no disease"

        conn.execute(
            """INSERT INTO pets (user_id, name, species, breed, age_label, weight_kg, temperament,
                                 has_disease, disease_details, allergies, next_vaccine, vet_notes)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (
                uid,
                request.form["name"].strip(),
                request.form["species"],
                request.form["breed"].strip(),
                request.form.get("age_label", "").strip(),
                float(request.form.get("weight_kg") or 0),
                request.form["temperament"],
                has_disease,
                details,
                request.form.get("allergies", "None").strip() or "None",
                request.form.get("next_vaccine", "").strip(),
                request.form.get("vet_notes", "").strip(),
            ),
        )
        conn.commit()
        conn.close()
        flash("Pet record saved! The Doctor automatically sees this disease status on bookings.", "success")
        return redirect(url_for("pet_record"))

    pets = conn.execute("SELECT * FROM pets WHERE user_id=? ORDER BY id DESC", (uid,)).fetchall()
    conn.close()
    return render_pet_record_page(pets)


@app.route("/pet-record/<int:pet_id>/delete", methods=["POST"])
@login_required
def delete_pet_record(pet_id):
    conn = get_db()
    conn.execute("DELETE FROM pets WHERE id=? AND user_id=?", (pet_id, session["user_id"]))
    conn.commit()
    conn.close()
    flash("Pet record removed.", "info")
    return redirect(url_for("pet_record"))


# ------------------------------------------------------------------
# Page 7: Contact
# ------------------------------------------------------------------

@app.route("/contact", methods=["GET", "POST"])
@login_required
def contact():
    conn = get_db()
    if request.method == "POST":
        conn.execute(
            "INSERT INTO enquiries (user_id, name, phone, email, topic, message) VALUES (?, ?, ?, ?, ?, ?)",
            (
                session["user_id"],
                request.form["name"].strip(),
                request.form["phone"].strip(),
                request.form.get("email", "").strip(),
                request.form.get("topic", "General Enquiry"),
                request.form["message"].strip(),
            ),
        )
        conn.commit()
        conn.close()
        flash("Thank you! Your enquiry has been saved for the clinic team.", "success")
        return redirect(url_for("contact"))

    if session.get("role") == "doctor":
        enquiries = conn.execute("SELECT * FROM enquiries ORDER BY id DESC LIMIT 20").fetchall()
    else:
        enquiries = conn.execute("SELECT * FROM enquiries WHERE user_id=? ORDER BY id DESC LIMIT 10", (session["user_id"],)).fetchall()
    conn.close()
    return render_contact_page(enquiries, request.args.get("topic", "General Enquiry"))


if __name__ == "__main__":
    print("\n  PashuMitra Pet Care — REAL Data + Doctor Live Panel + Payment Flow")
    print("  Database:     ", DB_PATH)
    print("  Open:          http://127.0.0.1:5000/")
    print("  Doctor Login:  doctor@pashumitra.care / doctor123\n")
    app.run(debug=True)
