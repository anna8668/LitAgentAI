# create_test_user.py — run once, then delete
from app.database import SessionLocal
from app.models.user import User
from app.auth.security import hash_password

db = SessionLocal()
test_user = User(email="test@gmail.com", hashed_password=hash_password("Passw0rd!"))
db.add(test_user)
db.commit()
db.close()
print("Test user created.")