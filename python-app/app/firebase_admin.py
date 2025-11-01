import firebase_admin
from firebase_admin import credentials, auth
import os
from dotenv import load_dotenv
load_dotenv()

# ✅ Initialize Firebase Admin SDK
def initializeFireBase():
    try:
        # Avoid re-initializing if already active
        if firebase_admin._apps:
            print("Firebase already initialized ✅")
            return firebase_admin.get_app()

        # Get absolute path to service account file
        json_path = os.getenv("FIREBASE_SERVICE_ACCOUNT")

        if not json_path:
            raise EnvironmentError("FIREBASE_CREDENTIALS_PATH not set in environment variables")

        if not os.path.exists(json_path):
            raise FileNotFoundError(f"Service account JSON not found at {json_path}")

        cred = credentials.Certificate(json_path)
        firebase_admin.initialize_app(cred)
        print("Firebase initialized successfully ")

        return firebase_admin.get_app()

    except Exception as e:
        print(f" Firebase initialization error: {str(e)}")
        raise Exception("Failed to initialize Firebase Admin SDK")


# Initialize immediately when imported
initializeFireBase()


def verify_token(token: str):
    try:
        decoded = auth.verify_id_token(token)
        return decoded
    except Exception as e:
        raise Exception(f"Token verification failed: {str(e)}")


def set_custom_claims(uid: str, role: str):
    try:
        auth.set_custom_user_claims(uid, {"role": role})
        print(f"Role '{role}' assigned to UID: {uid}")
    except Exception as e:
        raise(f"Error setting custom claim: {str(e)}")