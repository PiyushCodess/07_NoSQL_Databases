# firebase_chat.py
import firebase_admin
from firebase_admin import credentials, firestore
from datetime import datetime

# Initialize Firestore
cred = credentials.Certificate("serviceAccountKey.json")
firebase_admin.initialize_app(cred)
db = firestore.client()

# Add chat log
def save_chat(user, message):
    chat_ref = db.collection("chat_logs")
    chat_ref.add({
        "user": user,
        "message": message,
        "timestamp": datetime.now()
    })
    print("✅ Chat saved")

# Example usage
save_chat("Alice", "Hello AI!")
save_chat("AI", "Hello Alice! How can I help?")
