import { initializeApp } from "firebase/app";
import {getAuth, inMemoryPersistence, setPersistence} from "firebase/auth"
import dotenv from "dotenv"
const firebaseConfig = {
  apiKey: import.meta.env.VITE_FIREBASE_API_KEY,
  authDomain: import.meta.env.VITE_FIREBASE_AUTH_DOMAIN,
  projectId: import.meta.env.VITE_FIREBASE_PROJECT_ID,
  storageBucket: "cross-system-auth.firebasestorage.app",
  messagingSenderId: "456572480677",
  appId: "1:456572480677:web:8ca0855fa9169ac840b14c"
};

const app = initializeApp(firebaseConfig);
export const auth = getAuth(app);
setPersistence(auth, inMemoryPersistence);