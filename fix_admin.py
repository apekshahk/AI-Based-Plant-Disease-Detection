"""Fix admin accounts."""
from database import get_db
from auth import hash_password

db = get_db()

# Remove Admin from farmers (case insensitive)
r1 = db.farmers.delete_many({"username": {"$regex": "^admin$", "$options": "i"}})
r2 = db.users.delete_many({"username": {"$regex": "^admin$", "$options": "i"}})
print(f"Removed Admin from farmers: {r1.deleted_count}, users: {r2.deleted_count}")

# Recreate admin in admins collection
db.admins.delete_many({})
db.admins.insert_one({
    "email"        : "admin",
    "password_hash": hash_password("admin123"),
    "full_name"    : "Administrator",
    "created_at"   : "2024-01-01 00:00:00",
})
print("Admin recreated correctly.")
print("farmers now:", list(db.farmers.find({}, {"username": 1, "_id": 0})))
print("admins now:", list(db.admins.find({}, {"email": 1, "_id": 0})))
