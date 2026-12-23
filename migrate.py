"""Migrate users collection → farmers collection."""
from database import get_db

db = get_db()

users = list(db.users.find({"role": "farmer"}))
print(f"Found {len(users)} farmers in users collection")

for u in users:
    existing = db.farmers.find_one({"username": u["username"]})
    if not existing:
        u.pop("role", None)
        u["is_active"] = True
        db.farmers.insert_one(u)
        print(f"  Migrated: {u['username']}")
    else:
        print(f"  Already exists: {u['username']}")

print("Done.")
