"""
database.py
-----------
MongoDB helper using pymongo.
Database : plantdoc
Collections : admins, farmers, predictions, disease_info
"""

from pymongo import MongoClient, DESCENDING
from bson import ObjectId
from datetime import datetime

MONGO_URI = "mongodb://localhost:27017/"
DB_NAME   = "plantdoc"

_client = None
_db     = None


def get_db():
    global _client, _db
    if _db is None:
        _client = MongoClient(MONGO_URI)
        _db     = _client[DB_NAME]
    return _db


# ── Init ──────────────────────────────────────────────────────────────────────

def init_db():
    db = get_db()
    db.admins.create_index("email", unique=True)
    db.farmers.create_index("username", unique=True)
    db.predictions.create_index("farmer_id")
    db.disease_info.create_index("class_name", unique=True)
    _seed_admin()
    _seed_disease_info()


def _seed_admin():
    from auth import hash_password
    db = get_db()
    # Remove old email-based admin if exists
    db.admins.delete_many({"email": "admin@plantdoc.com"})
    if not db.admins.find_one({"email": "admin"}):
        db.admins.insert_one({
            "email"        : "admin",
            "password_hash": hash_password("admin123"),
            "full_name"    : "Administrator",
            "created_at"   : datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        })
        print("✔  Default admin created: admin / admin123")


def _seed_disease_info():
    """Seed a few disease info records into MongoDB if empty."""
    db = get_db()
    if db.disease_info.count_documents({}) > 0:
        return
    sample = [
        {
            "class_name"  : "Tomato___Late_blight",
            "display_name": "Tomato – Late Blight",
            "plant"       : "Tomato",
            "description" : "Late blight (Phytophthora infestans) causes large greasy grey-green lesions on leaves and stems that rapidly turn brown.",
            "prevention"  : ["Apply systemic fungicides at first sign.", "Destroy volunteer tomato plants.", "Avoid overhead irrigation."],
            "treatment"   : "Apply metalaxyl-based fungicides immediately.",
            "updated_at"  : datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        },
        {
            "class_name"  : "Potato___Early_blight",
            "display_name": "Potato – Early Blight",
            "plant"       : "Potato",
            "description" : "Early blight (Alternaria solani) produces dark concentric-ringed spots on older leaves.",
            "prevention"  : ["Apply fungicides preventively.", "Ensure adequate potassium.", "Rotate crops."],
            "treatment"   : "Apply chlorothalonil or mancozeb fungicides.",
            "updated_at"  : datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        },
    ]
    db.disease_info.insert_many(sample)


# ═══════════════════════════════════════════════════════════════════
# ADMIN FUNCTIONS
# ═══════════════════════════════════════════════════════════════════

def get_admin_by_email(email: str):
    doc = get_db().admins.find_one({"email": email.lower().strip()})
    return _fix_id(doc) if doc else None


def get_admin_by_id(admin_id: str):
    doc = get_db().admins.find_one({"_id": ObjectId(admin_id)})
    return _fix_id(doc) if doc else None


def update_admin_profile(admin_id: str, full_name: str, email: str):
    get_db().admins.update_one(
        {"_id": ObjectId(admin_id)},
        {"$set": {"full_name": full_name, "email": email.lower().strip()}}
    )


def update_admin_password(admin_id: str, new_password: str):
    from auth import hash_password
    get_db().admins.update_one(
        {"_id": ObjectId(admin_id)},
        {"$set": {"password_hash": hash_password(new_password)}}
    )


# ═══════════════════════════════════════════════════════════════════
# FARMER FUNCTIONS
# ═══════════════════════════════════════════════════════════════════

def get_farmer_by_username(username: str):
    doc = get_db().farmers.find_one({"username": username.strip()})
    return _fix_id(doc) if doc else None


def get_farmer_by_id(farmer_id: str):
    doc = get_db().farmers.find_one({"_id": ObjectId(farmer_id)})
    return _fix_id(doc) if doc else None


def get_all_farmers(search: str = ""):
    db    = get_db()
    query = {}
    if search:
        query = {"$or": [
            {"username" : {"$regex": search, "$options": "i"}},
            {"full_name": {"$regex": search, "$options": "i"}},
        ]}
    docs = db.farmers.find(query, {"password_hash": 0}).sort("_id", DESCENDING)
    return [_fix_id(d) for d in docs]


def create_farmer(username: str, password: str, full_name: str):
    from auth import hash_password
    db = get_db()
    try:
        db.farmers.insert_one({
            "username"     : username.strip(),
            "password_hash": hash_password(password),
            "full_name"    : full_name.strip(),
            "role"         : "farmer",
            "is_active"    : True,
            "created_at"   : datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        })
        return True, "Account created successfully."
    except Exception:
        return False, "Username already exists."


def delete_farmer(farmer_id: str):
    get_db().farmers.delete_one({"_id": ObjectId(farmer_id)})
    get_db().predictions.delete_many({"farmer_id": farmer_id})


def toggle_farmer_status(farmer_id: str):
    db     = get_db()
    farmer = db.farmers.find_one({"_id": ObjectId(farmer_id)})
    if farmer:
        new_status = not farmer.get("is_active", True)
        db.farmers.update_one(
            {"_id": ObjectId(farmer_id)},
            {"$set": {"is_active": new_status}}
        )
        return new_status
    return None


def get_farmer_count():
    return get_db().farmers.count_documents({})


def get_active_farmer_count():
    return get_db().farmers.count_documents({"is_active": True})


# ═══════════════════════════════════════════════════════════════════
# PREDICTION FUNCTIONS
# ═══════════════════════════════════════════════════════════════════

def save_prediction(filename: str, disease_name: str, confidence: float,
                    plant_name: str = "", farmer_id: str = None,
                    farmer_name: str = ""):
    get_db().predictions.insert_one({
        "filename"    : filename,
        "disease_name": disease_name,
        "confidence"  : round(float(confidence), 4),
        "plant_name"  : plant_name,
        "farmer_id"   : farmer_id,
        "farmer_name" : farmer_name,
        "timestamp"   : datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    })


def get_all_predictions(limit: int = 100):
    docs = get_db().predictions.find().sort("_id", DESCENDING).limit(limit)
    return [_fix_id(d) for d in docs]


def get_predictions_by_farmer(farmer_id: str, limit: int = 50):
    docs = get_db().predictions.find(
        {"farmer_id": farmer_id}
    ).sort("_id", DESCENDING).limit(limit)
    return [_fix_id(d) for d in docs]


def get_prediction_count():
    return get_db().predictions.count_documents({})


def delete_prediction(prediction_id: str):
    get_db().predictions.delete_one({"_id": ObjectId(prediction_id)})


def clear_all_predictions():
    get_db().predictions.delete_many({})


def get_disease_stats():
    pipeline = [
        {"$group": {"_id": "$disease_name", "count": {"$sum": 1}}},
        {"$sort": {"count": -1}},
        {"$limit": 10},
        {"$project": {"disease_name": "$_id", "count": 1, "_id": 0}},
    ]
    return list(get_db().predictions.aggregate(pipeline))


def get_plant_stats():
    pipeline = [
        {"$group": {"_id": "$plant_name", "count": {"$sum": 1}}},
        {"$sort": {"count": -1}},
        {"$limit": 8},
        {"$project": {"plant_name": "$_id", "count": 1, "_id": 0}},
    ]
    return list(get_db().predictions.aggregate(pipeline))


def get_recent_predictions(limit: int = 5):
    return get_all_predictions(limit=limit)


def get_daily_stats(days: int = 7):
    """Return prediction count per day for last N days."""
    from datetime import timedelta
    result = []
    for i in range(days - 1, -1, -1):
        day   = (datetime.now() - timedelta(days=i)).strftime("%Y-%m-%d")
        count = get_db().predictions.count_documents(
            {"timestamp": {"$regex": f"^{day}"}}
        )
        result.append({"date": day, "count": count})
    return result


# ═══════════════════════════════════════════════════════════════════
# DISEASE INFO FUNCTIONS
# ═══════════════════════════════════════════════════════════════════

def get_all_disease_info():
    docs = get_db().disease_info.find().sort("plant", 1)
    return [_fix_id(d) for d in docs]


def get_disease_info_by_id(info_id: str):
    doc = get_db().disease_info.find_one({"_id": ObjectId(info_id)})
    return _fix_id(doc) if doc else None


def get_disease_info_by_class(class_name: str):
    doc = get_db().disease_info.find_one({"class_name": class_name})
    return _fix_id(doc) if doc else None


def create_disease_info(data: dict):
    data["updated_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    try:
        get_db().disease_info.insert_one(data)
        return True, "Disease info added."
    except Exception:
        return False, "Class name already exists."


def update_disease_info(info_id: str, data: dict):
    data["updated_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    get_db().disease_info.update_one(
        {"_id": ObjectId(info_id)}, {"$set": data}
    )
    return True, "Disease info updated."


def delete_disease_info(info_id: str):
    get_db().disease_info.delete_one({"_id": ObjectId(info_id)})


# ═══════════════════════════════════════════════════════════════════
# HELPERS
# ═══════════════════════════════════════════════════════════════════

def _fix_id(doc):
    if doc and "_id" in doc:
        doc["id"]  = str(doc["_id"])
        doc["_id"] = str(doc["_id"])
    return doc
