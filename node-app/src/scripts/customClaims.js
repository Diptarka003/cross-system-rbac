 import admin from "firebase-admin";
 import dotenv from "dotenv";
 
 dotenv.config();
 
 if (!admin.apps.length) {
   admin.initializeApp({
     credential: admin.credential.cert(process.env.FIREBASE_SERVICE_ACCOUNT),
   });
 }
const setcustomClaims=async(uid,role)=>{
    try{
       await admin.auth().setCustomUserClaims(uid,{role})
       console.log(`Role '${role}' assigned to UID: ${uid}`);
    }
    catch(error)
    {
        console.error("Error setting custom claim:", error.message);
    }
}
const [,, uid,role]=process.argv
if (!uid || !role) {
  console.log("Usage: node scripts/customClaims.js <uid> <role>");
  process.exit(1);
}

setcustomClaims(uid,role)