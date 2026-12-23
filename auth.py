"""
auth.py
-------
Authentication helpers for Admin (email-based) and Farmer (username-based).
"""

import hashlib
from functools import wraps
from flask import session, redirect, url_for, flash


def hash_password(password: str) -> str:
    salt = "plantdoc_salt_2024"
    return hashlib.sha256(f"{salt}{password}".encode()).hexdigest()


def check_password(password: str, hashed: str) -> bool:
    return hash_password(password) == hashed


# ── Session helpers ───────────────────────────────────────────────────────────

def login_admin(admin: dict):
    session["user_id"]   = admin["id"]
    session["email"]     = admin["email"]
    session["full_name"] = admin["full_name"]
    session["role"]      = "admin"


def login_farmer(farmer: dict):
    session["user_id"]   = farmer["id"]
    session["username"]  = farmer["username"]
    session["full_name"] = farmer["full_name"]
    session["role"]      = "farmer"


def logout_user():
    session.clear()


def is_logged_in() -> bool:
    return "user_id" in session


def is_admin() -> bool:
    return session.get("role") == "admin"


def is_farmer() -> bool:
    return session.get("role") == "farmer"


# ── Decorators ────────────────────────────────────────────────────────────────

def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if not is_logged_in():
            flash("Please login to access this page.", "warning")
            return redirect(url_for("farmer_login"))
        return f(*args, **kwargs)
    return decorated


def admin_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if not is_logged_in() or not is_admin():
            flash("Admin access required.", "danger")
            return redirect(url_for("admin_login"))
        return f(*args, **kwargs)
    return decorated


def farmer_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if not is_logged_in() or not is_farmer():
            flash("Please login as a farmer.", "warning")
            return redirect(url_for("farmer_login"))
        return f(*args, **kwargs)
    return decorated
