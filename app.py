"""
app.py
------
AI-Based Plant Disease Detection — Flask application.

Separate routes for:
  /admin/*   → Admin (email-based login, full dashboard)
  /farmer/*  → Farmer (username-based login, detection)
"""

import os
import uuid
from flask import (Flask, render_template, request, redirect,
                   url_for, flash, jsonify, session)
from werkzeug.utils import secure_filename
from PIL import Image

try:
    import numpy as np
    import tensorflow as tf
    TF_AVAILABLE = True
except ImportError:
    TF_AVAILABLE = False

from database import (
    init_db,
    # admin
    get_admin_by_email, get_admin_by_id,
    update_admin_profile, update_admin_password,
    # farmer
    get_farmer_by_username, get_farmer_by_id,
    get_all_farmers, create_farmer,
    delete_farmer, toggle_farmer_status,
    get_farmer_count, get_active_farmer_count,
    # predictions
    save_prediction, get_all_predictions,
    get_predictions_by_farmer, get_prediction_count,
    delete_prediction, clear_all_predictions,
    get_disease_stats, get_plant_stats,
    get_recent_predictions, get_daily_stats,
    # disease info
    get_all_disease_info, get_disease_info_by_id,
    create_disease_info, update_disease_info,
    delete_disease_info,
)
from disease_info import get_disease_info
from auth import (
    check_password, login_admin, login_farmer, logout_user,
    is_logged_in, is_admin, is_farmer,
    admin_required, farmer_required, login_required,
)

# ── Configuration ─────────────────────────────────────────────────────────────
BASE_DIR             = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER        = os.path.join(BASE_DIR, "static", "uploads")
MODEL_PATH           = os.path.join(BASE_DIR, "model", "plant_disease_model.h5")
CLASS_PATH           = os.path.join(BASE_DIR, "model", "class_names.txt")
ALLOWED_EXT          = {"png", "jpg", "jpeg", "webp"}
IMG_SIZE             = (224, 224)
MAX_CONTENT_MB       = 10
CONFIDENCE_THRESHOLD = 40.0

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "plantdisease-secret-key-2024")
app.config["UPLOAD_FOLDER"]      = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = MAX_CONTENT_MB * 1024 * 1024

# ── Model ─────────────────────────────────────────────────────────────────────
model       = None
class_names = []

def load_model_and_classes():
    global model, class_names
    if not TF_AVAILABLE:
        print("⚠  TensorFlow not installed.")
        return
    if os.path.exists(MODEL_PATH) and os.path.exists(CLASS_PATH):
        print("Loading model …")
        model = tf.keras.models.load_model(MODEL_PATH)
        with open(CLASS_PATH, "r") as f:
            class_names = [l.strip() for l in f if l.strip()]
        print(f"Model loaded — {len(class_names)} classes.")
    else:
        print("⚠  Model not found. Run python train_model.py first.")

# ── Image helpers ─────────────────────────────────────────────────────────────

def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXT

def auto_crop_green_region(img):
    w, h = img.size
    best_score, best_box = -1, None
    for r in range(3):
        for c in range(3):
            x1,y1 = int(c*w/3), int(r*h/3)
            x2,y2 = int((c+1)*w/3), int((r+1)*h/3)
            tile   = img.crop((x1,y1,x2,y2)).resize((32,32))
            pixels = list(tile.getdata())
            score  = sum(1 for rv,gv,bv in pixels
                         if gv>60 and gv>rv*1.05 and gv>bv*0.95)/len(pixels)
            if score > best_score:
                best_score, best_box = score, (x1,y1,x2,y2)
    if best_score > 0.15 and best_box:
        x1,y1,x2,y2 = best_box
        px,py = int((x2-x1)*0.3), int((y2-y1)*0.3)
        img = img.crop((max(0,x1-px),max(0,y1-py),min(w,x2+px),min(h,y2+py)))
    return img

def preprocess_image(image_path):
    from PIL import ImageEnhance
    img = Image.open(image_path).convert("RGB")
    w,h = img.size
    if max(w,h) > 800:
        ratio = 800/max(w,h)
        img = img.resize((int(w*ratio),int(h*ratio)), Image.LANCZOS)
    img = auto_crop_green_region(img)
    img = ImageEnhance.Contrast(img).enhance(1.3)
    img = ImageEnhance.Sharpness(img).enhance(1.5)
    img = ImageEnhance.Color(img).enhance(1.2)
    img = img.resize(IMG_SIZE, Image.LANCZOS)
    arr = np.array(img, dtype=np.float32)/255.0
    return np.expand_dims(arr, axis=0)

def is_likely_leaf(image_path):
    img    = Image.open(image_path).convert("RGB").resize((128,128))
    pixels = list(img.getdata())
    green  = sum(1 for r,g,b in pixels if g>50 and g>r*1.05 and g>b*0.9)
    return green/len(pixels) >= 0.08

def predict_disease(image_path):
    if not TF_AVAILABLE:
        return "tf_not_installed", 0.0, {
            "display_name":"TensorFlow Not Installed","plant":"Unknown",
            "description":"TensorFlow not installed.","prevention":[],}
    if model is None or not class_names:
        return "model_not_loaded", 0.0, {
            "display_name":"Model Not Loaded","plant":"Unknown",
            "description":"Run python train_model.py first.","prevention":[],}
    if not is_likely_leaf(image_path):
        return "unknown", 0.0, {
            "display_name":"Not a Plant Leaf","plant":"Unknown",
            "description":"Image does not appear to be a plant leaf.",
            "prevention":["Upload a close-up photo of a single leaf.",
                          "Avoid fruits, seeds, soil, or whole plants."],}
    processed   = preprocess_image(image_path)
    predictions = model.predict(processed, verbose=0)[0]
    idx         = int(np.argmax(predictions))
    confidence  = float(predictions[idx])*100
    class_name  = class_names[idx]
    if confidence < CONFIDENCE_THRESHOLD:
        return "unknown", confidence, {
            "display_name":"Not Recognised","plant":"Unknown",
            "description":"Confidence too low. Upload a clearer image.",
            "prevention":["Upload a clear, close-up photo.",
                          "Make sure the leaf fills most of the frame."],}
    return class_name, confidence, get_disease_info(class_name)


# ═══════════════════════════════════════════════════════════════════
# ROOT
# ═══════════════════════════════════════════════════════════════════

@app.route("/")
def root():
    """Public landing page — always shown first."""
    return render_template("landing.html")


@app.route("/home")
def home():
    """Redirect authenticated users to their dashboard."""
    if is_logged_in():
        return redirect(url_for("admin_dashboard") if is_admin() else url_for("farmer_home"))
    return redirect(url_for("farmer_login"))


# ═══════════════════════════════════════════════════════════════════
# FARMER AUTH
# ═══════════════════════════════════════════════════════════════════

@app.route("/login", methods=["GET","POST"])
def farmer_login():
    if is_logged_in():
        return redirect(url_for("admin_dashboard") if is_admin() else url_for("farmer_home"))
    if request.method == "POST":
        username = request.form.get("username","").strip()
        password = request.form.get("password","")

        # Check admin collection first
        admin = get_admin_by_email(username)
        if admin and check_password(password, admin["password_hash"]):
            login_admin(admin)
            return redirect(url_for("admin_dashboard"))

        # Check farmer collection
        farmer = get_farmer_by_username(username)
        if not farmer or not check_password(password, farmer["password_hash"]):
            flash("Invalid username or password.", "danger")
            return render_template("farmer_login.html", username=username)
        if not farmer.get("is_active", True):
            flash("Your account has been disabled. Contact admin.", "danger")
            return render_template("farmer_login.html", username=username)
        login_farmer(farmer)
        return redirect(url_for("farmer_home"))
    return render_template("farmer_login.html")


@app.route("/register", methods=["GET","POST"])
def farmer_register():
    if is_logged_in():
        return redirect(url_for("admin_dashboard") if is_admin() else url_for("farmer_home"))
    if request.method == "POST":
        full_name = request.form.get("full_name","").strip()
        username  = request.form.get("username","").strip()
        password  = request.form.get("password","")
        confirm   = request.form.get("confirm_password","")
        if not full_name or not username or not password:
            flash("All fields are required.", "danger")
            return render_template("farmer_register.html",
                                   full_name=full_name, username=username)
        if len(password) < 6:
            flash("Password must be at least 6 characters.", "danger")
            return render_template("farmer_register.html",
                                   full_name=full_name, username=username)
        if password != confirm:
            flash("Passwords do not match.", "danger")
            return render_template("farmer_register.html",
                                   full_name=full_name, username=username)
        ok, msg = create_farmer(username, password, full_name)
        if ok:
            flash("Account created! Please login.", "success")
            return redirect(url_for("farmer_login"))
        flash(msg, "danger")
        return render_template("farmer_register.html",
                               full_name=full_name, username=username)
    return render_template("farmer_register.html")


@app.route("/logout")
def logout():
    """Redirect to landing page after logout."""
    logout_user()
    return redirect(url_for("root"))


@app.route("/farmer-logout")
def farmer_logout():
    logout_user()
    flash("Logged out successfully.", "success")
    return redirect(url_for("root"))


# ═══════════════════════════════════════════════════════════════════
# FARMER DASHBOARD
# ═══════════════════════════════════════════════════════════════════

@app.route("/farmer")
@farmer_required
def farmer_home():
    farmer_id      = session["user_id"]
    my_predictions = get_predictions_by_farmer(farmer_id, limit=20)
    disease_count  = sum(1 for p in my_predictions
                         if "healthy" not in p["disease_name"].lower()
                         and "not" not in p["disease_name"].lower())
    healthy_count  = sum(1 for p in my_predictions
                         if "healthy" in p["disease_name"].lower())
    return render_template("farmer_home.html",
                           my_predictions=my_predictions,
                           disease_count=disease_count,
                           healthy_count=healthy_count)


@app.route("/farmer/detect")
@farmer_required
def predict_page():
    model_ready = TF_AVAILABLE and model is not None and len(class_names) > 0
    return render_template("predict_page.html", model_ready=model_ready)


@app.route("/farmer/history")
@farmer_required
def farmer_history():
    farmer_id   = session["user_id"]
    predictions = get_predictions_by_farmer(farmer_id, limit=50)
    return render_template("farmer_history.html", predictions=predictions)


# ═══════════════════════════════════════════════════════════════════
# PREDICT (shared — farmer only)
# ═══════════════════════════════════════════════════════════════════

@app.route("/predict", methods=["POST"])
@farmer_required
def predict():
    if "file" not in request.files:
        flash("No file uploaded.", "danger")
        return redirect(url_for("predict_page"))
    file = request.files["file"]
    if file.filename == "":
        flash("No file selected.", "warning")
        return redirect(url_for("predict_page"))
    if not allowed_file(file.filename):
        flash("Invalid file type. Use PNG, JPG, JPEG or WEBP.", "danger")
        return redirect(url_for("predict_page"))

    ext      = file.filename.rsplit(".",1)[1].lower()
    filename = f"{uuid.uuid4().hex}.{ext}"
    filepath = os.path.join(UPLOAD_FOLDER, filename)
    file.save(filepath)

    class_name, confidence, info = predict_disease(filepath)

    save_prediction(
        filename    = filename,
        disease_name= info.get("display_name", class_name),
        confidence  = confidence,
        plant_name  = info.get("plant",""),
        farmer_id   = session["user_id"],
        farmer_name = session.get("full_name",""),
    )

    return render_template("result.html",
        filename   = filename,
        class_name = class_name,
        confidence = round(confidence,2),
        info       = info,
        is_healthy = "healthy" in class_name.lower(),
        is_unknown = class_name == "unknown",
    )


@app.route("/delete/<string:prediction_id>", methods=["POST"])
@farmer_required
def delete(prediction_id):
    delete_prediction(prediction_id)
    flash("Record deleted.", "success")
    return redirect(url_for("farmer_history"))


# ═══════════════════════════════════════════════════════════════════
# ADMIN AUTH
# ═══════════════════════════════════════════════════════════════════

@app.route("/admin/login", methods=["GET","POST"])
def admin_login():
    if is_logged_in() and is_admin():
        return redirect(url_for("admin_dashboard"))
    if request.method == "POST":
        email    = request.form.get("email","").strip().lower()
        password = request.form.get("password","")
        admin    = get_admin_by_email(email)
        if not admin or not check_password(password, admin["password_hash"]):
            flash("Invalid email or password.", "danger")
            return render_template("admin_login.html", email=email)
        login_admin(admin)
        return redirect(url_for("admin_dashboard"))
    return render_template("admin_login.html")


@app.route("/admin/logout")
def admin_logout():
    logout_user()
    return redirect(url_for("root"))


# ═══════════════════════════════════════════════════════════════════
# ADMIN DASHBOARD
# ═══════════════════════════════════════════════════════════════════

@app.route("/admin")
@admin_required
def admin_dashboard():
    disease_stats = get_disease_stats()
    stats = {
        "total_farmers"    : get_farmer_count(),
        "active_farmers"   : get_active_farmer_count(),
        "total_predictions": get_prediction_count(),
        "disease_classes"  : len(set(d["disease_name"] for d in get_all_predictions(limit=1000))),
        "disease_stats"    : disease_stats,
    }
    return render_template("admin_dashboard.html",
                           stats=stats,
                           recent=get_recent_predictions(5),
                           daily_stats=get_daily_stats(7))


# ═══════════════════════════════════════════════════════════════════
# ADMIN — FARMERS
# ═══════════════════════════════════════════════════════════════════

@app.route("/admin/farmers")
@admin_required
def admin_farmers():
    search  = request.args.get("search","").strip()
    farmers = get_all_farmers(search=search)
    # count detections per farmer
    all_preds      = get_all_predictions(limit=10000)
    detection_counts = {}
    for p in all_preds:
        fid = p.get("farmer_id","")
        detection_counts[fid] = detection_counts.get(fid,0)+1
    return render_template("admin_farmers.html",
                           farmers=farmers,
                           search=search,
                           detection_counts=detection_counts)


@app.route("/admin/farmers/view/<farmer_id>")
@admin_required
def admin_view_farmer(farmer_id):
    farmer = get_farmer_by_id(farmer_id)
    if not farmer:
        flash("Farmer not found.", "danger")
        return redirect(url_for("admin_farmers"))
    predictions = get_predictions_by_farmer(farmer_id, limit=100)
    # Attach disease info to each prediction using display name reverse lookup
    from disease_info import DISEASE_INFO
    display_to_info = {v["display_name"]: v for v in DISEASE_INFO.values()}
    for p in predictions:
        p["info"] = display_to_info.get(p.get("disease_name", ""), {})
    return render_template("admin_farmer_detail.html",
                           farmer=farmer,
                           predictions=predictions)


@app.route("/admin/farmers/toggle/<farmer_id>", methods=["POST"])
@admin_required
def admin_toggle_farmer(farmer_id):
    new_status = toggle_farmer_status(farmer_id)
    flash(f"Farmer account {'enabled' if new_status else 'disabled'}.", "success")
    return redirect(url_for("admin_farmers"))


@app.route("/admin/farmers/delete/<farmer_id>", methods=["POST"])
@admin_required
def admin_delete_farmer(farmer_id):
    delete_farmer(farmer_id)
    flash("Farmer account deleted.", "success")
    return redirect(url_for("admin_farmers"))


# ═══════════════════════════════════════════════════════════════════
# ADMIN — RECORDS
# ═══════════════════════════════════════════════════════════════════

@app.route("/admin/records")
@admin_required
def admin_records():
    predictions = get_all_predictions(limit=200)
    return render_template("admin_records.html", predictions=predictions)


@app.route("/admin/records/delete/<prediction_id>", methods=["POST"])
@admin_required
def admin_delete_record(prediction_id):
    delete_prediction(prediction_id)
    flash("Record deleted.", "success")
    return redirect(url_for("admin_records"))


@app.route("/admin/records/clear", methods=["POST"])
@admin_required
def admin_clear_records():
    clear_all_predictions()
    flash("All records cleared.", "success")
    return redirect(url_for("admin_records"))


# ═══════════════════════════════════════════════════════════════════
# ADMIN — STATISTICS
# ═══════════════════════════════════════════════════════════════════

@app.route("/admin/statistics")
@admin_required
def admin_statistics():
    return render_template("admin_statistics.html",
                           disease_stats=get_disease_stats(),
                           plant_stats=get_plant_stats(),
                           total=get_prediction_count())


# ═══════════════════════════════════════════════════════════════════
# ADMIN — DISEASE INFO
# ═══════════════════════════════════════════════════════════════════

@app.route("/admin/disease-info")
@admin_required
def admin_disease_info():
    diseases = get_all_disease_info()
    return render_template("admin_disease_info.html", diseases=diseases)


@app.route("/admin/disease-info/add", methods=["POST"])
@admin_required
def admin_add_disease_info():
    prevention_raw = request.form.get("prevention","")
    prevention     = [l.strip() for l in prevention_raw.split("\n") if l.strip()]
    data = {
        "class_name"  : request.form.get("class_name","").strip(),
        "display_name": request.form.get("display_name","").strip(),
        "plant"       : request.form.get("plant","").strip(),
        "description" : request.form.get("description","").strip(),
        "prevention"  : prevention,
        "treatment"   : request.form.get("treatment","").strip(),
    }
    ok, msg = create_disease_info(data)
    flash(msg, "success" if ok else "danger")
    return redirect(url_for("admin_disease_info"))


@app.route("/admin/disease-info/update/<info_id>", methods=["POST"])
@admin_required
def admin_update_disease_info(info_id):
    prevention_raw = request.form.get("prevention","")
    prevention     = [l.strip() for l in prevention_raw.split("\n") if l.strip()]
    data = {
        "display_name": request.form.get("display_name","").strip(),
        "plant"       : request.form.get("plant","").strip(),
        "description" : request.form.get("description","").strip(),
        "prevention"  : prevention,
        "treatment"   : request.form.get("treatment","").strip(),
    }
    ok, msg = update_disease_info(info_id, data)
    flash(msg, "success" if ok else "danger")
    return redirect(url_for("admin_disease_info"))


@app.route("/admin/disease-info/delete/<info_id>", methods=["POST"])
@admin_required
def admin_delete_disease_info(info_id):
    delete_disease_info(info_id)
    flash("Disease info deleted.", "success")
    return redirect(url_for("admin_disease_info"))


# ═══════════════════════════════════════════════════════════════════
# ADMIN — PROFILE
# ═══════════════════════════════════════════════════════════════════

@app.route("/admin/profile")
@admin_required
def admin_profile():
    stats = {
        "total_farmers"    : get_farmer_count(),
        "total_predictions": get_prediction_count(),
    }
    return render_template("admin_profile.html", stats=stats)


@app.route("/admin/profile/update", methods=["POST"])
@admin_required
def admin_update_profile():
    full_name = request.form.get("full_name","").strip()
    email     = request.form.get("email","").strip().lower()
    if not full_name or not email:
        flash("All fields required.", "danger")
        return redirect(url_for("admin_profile"))
    update_admin_profile(session["user_id"], full_name, email)
    session["full_name"] = full_name
    session["email"]     = email
    flash("Profile updated.", "success")
    return redirect(url_for("admin_profile"))


@app.route("/admin/profile/password", methods=["POST"])
@admin_required
def admin_change_password():
    current = request.form.get("current_password","")
    new_pwd = request.form.get("new_password","")
    confirm = request.form.get("confirm_password","")
    admin   = get_admin_by_id(session["user_id"])
    if not check_password(current, admin["password_hash"]):
        flash("Current password is incorrect.", "danger")
        return redirect(url_for("admin_profile"))
    if len(new_pwd) < 6:
        flash("New password must be at least 6 characters.", "danger")
        return redirect(url_for("admin_profile"))
    if new_pwd != confirm:
        flash("New passwords do not match.", "danger")
        return redirect(url_for("admin_profile"))
    update_admin_password(session["user_id"], new_pwd)
    flash("Password changed successfully.", "success")
    return redirect(url_for("admin_profile"))


# ═══════════════════════════════════════════════════════════════════
# REST API
# ═══════════════════════════════════════════════════════════════════

@app.route("/api/chat", methods=["POST"])
@farmer_required
def api_chat():
    """Groq AI chatbot endpoint for farmers."""
    from chatbot import get_chat_response
    data         = request.get_json()
    user_message = data.get("message", "").strip()
    history      = data.get("history", [])
    if not user_message:
        return jsonify({"error": "Empty message"}), 400
    response = get_chat_response(user_message, history)
    return jsonify({"response": response})


@app.route("/api/predict", methods=["POST"])
def api_predict():
    if "file" not in request.files:
        return jsonify({"error":"No file provided"}), 400
    file = request.files["file"]
    if not allowed_file(file.filename):
        return jsonify({"error":"Invalid file type"}), 400
    ext      = file.filename.rsplit(".",1)[1].lower()
    filename = f"{uuid.uuid4().hex}.{ext}"
    filepath = os.path.join(UPLOAD_FOLDER, filename)
    file.save(filepath)
    class_name, confidence, info = predict_disease(filepath)
    return jsonify({
        "class_name"  : class_name,
        "display_name": info.get("display_name"),
        "plant"       : info.get("plant"),
        "confidence"  : round(confidence,2),
        "description" : info.get("description"),
        "prevention"  : info.get("prevention",[]),
        "is_healthy"  : "healthy" in class_name.lower(),
        "image_url"   : url_for("static", filename=f"uploads/{filename}", _external=True),
    })


# ── Error handlers ────────────────────────────────────────────────

@app.errorhandler(413)
def too_large(e):
    flash(f"File too large. Max {MAX_CONTENT_MB} MB.", "danger")
    return redirect(url_for("predict_page"))


@app.errorhandler(404)
def not_found(e):
    return render_template("404.html"), 404


# ── Entry point ───────────────────────────────────────────────────

if __name__ == "__main__":
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)
    init_db()
    load_model_and_classes()
    app.run(debug=True, host="0.0.0.0", port=5000)
