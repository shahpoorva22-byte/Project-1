"""
database.py — Clean, 100% REAL SQLite Database (ZERO fake/manual pet or booking records!).
Only seeds the single Doctor / Admin login account so the Doctor can receive bookings immediately.
Every pet, appointment, grooming slot, enquiry, and payment is created by real users.
"""

import os
import sqlite3
from werkzeug.security import generate_password_hash

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
DB_PATH = os.path.join(DATA_DIR, "petcare.db")

SERVICES = [
    {
        "code": "emergency",
        "name": "Emergency Health Check",
        "price": "₹800",
        "price_num": 800,
        "tag": "24/7 Priority",
        "desc": "Immediate vet care for injuries, fever, poisoning, breathing trouble or sudden illness.",
        "action": "/appointments?service=Emergency+Health+Check&emergency=1",
        "btn": "Book Emergency",
        "highlight": "danger",
    },
    {
        "code": "health_check",
        "name": "Full Health Checkup",
        "price": "₹600",
        "price_num": 600,
        "tag": "Comprehensive",
        "desc": "Head-to-tail exam: weight, heart, teeth, skin, temperature & preventive screening.",
        "action": "/appointments?service=Full+Health+Checkup",
        "btn": "Book Checkup",
        "highlight": "teal",
    },
    {
        "code": "general",
        "name": "General Checkup",
        "price": "₹500",
        "price_num": 500,
        "tag": "20 Min Slot",
        "desc": "Routine consultation for appetite, digestion, minor skin issues & follow-ups.",
        "action": "/appointments?service=General+Checkup",
        "btn": "Book Visit",
        "highlight": "teal",
    },
    {
        "code": "puppy_pack",
        "name": "Puppy Starter Pack",
        "price": "₹4,500",
        "price_num": 4500,
        "tag": "New Puppies",
        "desc": "3 core vaccinations, deworming, 2 vet check-ups and 1 beginner bath.",
        "action": "/appointments?service=Puppy+Starter+Pack",
        "btn": "Book Package",
        "highlight": "teal",
    },
    {
        "code": "grooming",
        "name": "Full Grooming Session",
        "price": "₹1,500",
        "price_num": 1500,
        "tag": "60 Min Slot",
        "desc": "Warm bath, haircut, nail trim & ear cleaning. Senior groomer available for anxious pets.",
        "action": "/grooming",
        "btn": "Pick Grooming Time",
        "highlight": "accent",
    },
    {
        "code": "wellness",
        "name": "Annual Wellness Plan",
        "price": "₹8,000 / yr",
        "price_num": 8000,
        "tag": "Popular",
        "desc": "Unlimited general consultations, annual booster shots & 10% off pharmacy items.",
        "action": "/appointments?service=Annual+Wellness+Plan",
        "btn": "Enroll Now",
        "highlight": "primary",
    },
    {
        "code": "boarding",
        "name": "Pet Boarding",
        "price": "₹900 / night",
        "price_num": 900,
        "tag": "12 AC Kennels",
        "desc": "8 dog & 4 cat kennels with 2 meals, walks, medications & daily photo updates.",
        "action": "/contact?topic=Pet+Boarding",
        "btn": "Enquire Boarding",
        "highlight": "teal",
    },
]

SERVICE_PRICES = {s["name"]: s["price_num"] for s in SERVICES}

VETS = ["Dr. A. Desai (Room 1)", "Dr. K. Shah (Room 2)", "Dr. R. Patel (On-Call)"]
GROOMERS = [
    {"name": "Priya M.", "senior": True, "note": "Senior Groomer — handles anxious/reactive dogs"},
    {"name": "Ankit V.", "senior": False, "note": "Bath, haircut & styling"},
    {"name": "Sneha K.", "senior": False, "note": "Small breeds & puppies"},
    {"name": "Rahul S.", "senior": False, "note": "Full grooming & nail care"},
]


def get_db():
    os.makedirs(DATA_DIR, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db():
    conn = get_db()
    cur = conn.cursor()

    cur.executescript(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            phone TEXT,
            password_hash TEXT NOT NULL,
            role TEXT NOT NULL DEFAULT 'user', -- user or doctor
            created_at TEXT DEFAULT CURRENT_DATE
        );

        CREATE TABLE IF NOT EXISTS email_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            to_email TEXT NOT NULL,
            subject TEXT NOT NULL,
            body TEXT NOT NULL,
            delivery_status TEXT NOT NULL,
            sent_at TEXT DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS pets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            name TEXT NOT NULL,
            species TEXT NOT NULL,
            breed TEXT NOT NULL,
            age_label TEXT,
            weight_kg REAL DEFAULT 0,
            temperament TEXT DEFAULT 'Friendly',
            has_disease TEXT DEFAULT 'No',
            disease_details TEXT DEFAULT 'Healthy — no disease',
            allergies TEXT DEFAULT 'None',
            next_vaccine TEXT,
            vet_notes TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS appointments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            pet_name TEXT NOT NULL,
            service_name TEXT NOT NULL,
            vet_name TEXT NOT NULL,
            appt_date TEXT NOT NULL,
            appt_time TEXT NOT NULL,
            is_emergency INTEGER DEFAULT 0,
            notes TEXT,
            amount REAL DEFAULT 500,
            payment_status TEXT DEFAULT 'Pending', -- Pending, Paid, Pay at Clinic
            status TEXT DEFAULT 'Pending Payment', -- Pending Payment, Confirmed, Completed, Cancelled
            doctor_seen INTEGER DEFAULT 0,
            doctor_note TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS grooming_bookings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            pet_name TEXT NOT NULL,
            groomer_name TEXT NOT NULL,
            groom_date TEXT NOT NULL,
            time_slot TEXT NOT NULL,
            is_anxious INTEGER DEFAULT 0,
            notes TEXT,
            amount REAL DEFAULT 1500,
            payment_status TEXT DEFAULT 'Pending', -- Pending, Paid, Pay at Clinic
            status TEXT DEFAULT 'Pending Payment', -- Pending Payment, Booked, Completed, Cancelled
            doctor_seen INTEGER DEFAULT 0,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS payments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            receipt_no TEXT UNIQUE NOT NULL,
            user_id INTEGER NOT NULL,
            booking_type TEXT NOT NULL, -- appointment or grooming
            booking_id INTEGER NOT NULL,
            service_title TEXT NOT NULL,
            amount REAL NOT NULL,
            payment_mode TEXT NOT NULL, -- UPI, Card, Cash
            payment_status TEXT NOT NULL, -- Paid or Pending Cash
            txn_ref TEXT,
            paid_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS enquiries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            name TEXT NOT NULL,
            phone TEXT NOT NULL,
            email TEXT,
            topic TEXT,
            message TEXT NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        );
        """
    )

    # Seed ONLY the Doctor / Clinic Admin login account (ZERO fake pet/booking records!)
    if cur.execute("SELECT COUNT(*) FROM users WHERE role='doctor'").fetchone()[0] == 0:
        cur.execute(
            "INSERT INTO users (full_name, email, phone, password_hash, role) VALUES (?, ?, ?, ?, 'doctor')",
            ("Dr. Anand & Clinic Team", "doctor@pashumitra.care", "9876543210", generate_password_hash("doctor123")),
        )

    conn.commit()
    conn.close()
