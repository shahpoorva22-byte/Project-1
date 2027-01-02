# PashuMitra Pet Care — Clean 7-Page Flask Project

All code, templates & styling are cleanly inside **`.py` files** with **SQLite** database (`data/petcare.db`).

## Your 7 Pages

1. **Login & Sign Up** (`/login`) — Login or register; sends **"Login Successfully!"** email alert.
2. **Dashboard / Home** (`/dashboard`) — **24/7 Available** highlights, clinic stats & Services overview (`Emergency Health Check`, `Full Health Checkup`, `General Checkup`, `Grooming`, `Boarding`).
3. **Services** (`/services`) — All services with transparent pricing & direct booking buttons.
4. **Appointment** (`/appointments`) — Book vet appointments (zero double-booking + Emergency priority).
5. **Grooming Time** (`/grooming`) — 60-min grooming slots (`9 AM – 8 PM`), anxious dogs auto-routed to Senior Groomer Priya M.
6. **Pet Record** (`/pet-record`) — Full pet health card with **Disease Status (`Yes/No` + details)**, allergies, vaccines & printable card.
7. **Contact** (`/contact`) — 24/7 Emergency helpline, Ahmedabad address & enquiry form.

## How to Run (PowerShell)

```powershell
cd C:\Users\AYUSHI\Desktop\patcare
.\.venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Open: **`http://127.0.0.1:5000/`**

**Demo Login:** `demo@pashumitra.care` / `pet123`

## Real Gmail Email on Login (Optional)

In PowerShell before running `python app.py`, set your Gmail App Password:

```powershell
$env:SMTP_USER="yourgmail@gmail.com"
$env:SMTP_PASS="your_16_char_app_password"
python app.py
```

Without those env vars, login still works cleanly and logs the email notification safely in SQLite & terminal.
