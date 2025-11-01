# Cross-System Authentication with Firebase and RBAC

A full-stack application demonstrating cross-system authentication using Firebase with Role-Based Access Control (RBAC). The project includes a Node.js backend, Python FastAPI backend, and React frontend - all sharing the same authentication system.

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Prerequisites](#prerequisites)
- [Project Structure](#project-structure)
- [Firebase Setup](#firebase-setup)
- [Installation & Configuration](#installation--configuration)
  - [Node.js Backend Setup](#1-nodejs-backend-setup)
  - [Python FastAPI Backend Setup](#2-python-fastapi-backend-setup)
  - [React Frontend Setup](#3-react-frontend-setup)
- [Setting User Roles](#setting-user-roles)
- [Running the Application](#running-the-application)
- [API Endpoints](#api-endpoints)
- [Usage Examples](#usage-examples)
- [Testing the System](#testing-the-system)
- [Troubleshooting](#troubleshooting)

## 🎯 Overview

This project demonstrates how to implement a unified authentication system across different backend technologies:

- **Node.js (Express)** - Backend API on port 8000
- **Python (FastAPI)** - Backend API on port 4000  
- **React (Vite)** - Frontend on port 5173

All three components share the **same Firebase authentication**, meaning:
- ✅ A user logs in once on the frontend
- ✅ The same token works with both Node.js and Python backends
- ✅ Roles assigned once work everywhere

## 🚀 Features

- 🔐 **Firebase Authentication** - Email/Password authentication
- 🎭 **Role-Based Access Control** - Admin, Editor, Viewer roles
- 🔄 **Cross-System Token Verification** - Same token works on both backends
- 🌐 **Modern Frontend** - React with Firebase SDK
- 🛡️ **Protected Routes** - Frontend and backend route protection
- 📱 **Responsive UI** - Login, Signup, and Dashboard
- ✅ **Custom Claims** - Server-side role assignment
- 🧪 **Unit Tests** - Test coverage for both backends

## 📋 Prerequisites

- **Node.js** (v14 or higher) - [Download](https://nodejs.org/)
- **Python** (3.8 or higher) - [Download](https://www.python.org/downloads/)
- **npm** (comes with Node.js)
- **pip** (comes with Python)
- **Firebase Account** - [Create Account](https://firebase.google.com/)

## 📂 Project Structure

```
cross-system-auth/
│
├── node-app/                          # Node.js Express Backend
│   ├── src/
│   │   ├── middleware/
│   │   │   ├── auth.js                # Token verification
│   │   │   └── roleCheck.js           # RBAC logic
│   │   ├── routes/
│   │   │   └── api.js                 # API endpoints
│   │   ├── scripts/
│   │   │   └── customClaims.js        # Set user roles
│   │   ├── firebaseAdmin.js           # Firebase init
│   │   └── index.js                   # Express app
│   ├── tests/
│   │   └── auth.test.js               # Unit tests
│   ├── .env                           # Environment variables
│   ├── firebase-adminsdk.json         # Firebase credentials
│   └── package.json
│
├── python-app/                        # Python FastAPI Backend
│   ├── app/
│   │   ├── middleware/
│   │   │   └── auth.py                # Token verification
│   │   ├── routes/
│   │   │   └── api.py                 # API endpoints
│   │   ├── scripts/
│   │   │   └── set_custom_claims.py   # Set user roles
│   │   ├── config.py                  # Configuration
│   │   ├── firebase_admin.py          # Firebase init
│   │   └── main.py                    # FastAPI app
│   ├── tests/
│   │   └── test_auth.py               # Unit tests
│   ├── .env                           # Environment variables
│   ├── firebase-adminsdk.json         # Firebase credentials
│   └── requirements.txt
│
├── frontend/                          # React Frontend
│   ├── src/
│   │   ├── components/
│   │   │   ├── Dashboard.jsx          # Main dashboard
│   │   │   ├── Login.jsx              # Login page
│   │   │   └── Signup.jsx             # Signup page
│   │   ├── context/
│   │   │   └── UserContext.jsx        # User state management
│   │   ├── firebase.js                # Firebase client config
│   │   ├── App.jsx                    # Main app component
│   │   └── main.jsx                   # Entry point
│   ├── .env                           # Environment variables
│   └── package.json
│
└── README.md                          # This file
```

## 🔥 Firebase Setup

### Step 1: Create Firebase Project

1. Go to [Firebase Console](https://console.firebase.google.com/)
2. Click **"Add Project"**
3. Enter project name: `cross-system-auth`
4. Disable Google Analytics (optional)
5. Click **"Create Project"**

### Step 2: Enable Authentication

1. Navigate to **Build** → **Authentication**
2. Click **"Get Started"**
3. Go to **"Sign-in method"** tab
4. Enable **"Email/Password"** provider
5. Click **"Save"**

### Step 3: Get Firebase Configuration

#### For Backend (Admin SDK):

1. Go to **Project Settings** (⚙️ icon) → **Service Accounts**
2. Click **"Generate New Private Key"**
3. Download the JSON file
4. Rename it to `firebase-adminsdk.json`
5. Copy this file to:
   - `node-app/firebase-adminsdk.json`
   - `python-app/firebase-adminsdk.json`

⚠️ **Important:** Add to `.gitignore` - never commit this file!

#### For Frontend (Web SDK):

1. Go to **Project Settings** → **General**
2. Scroll to "Your apps" → Click Web icon (`</>`)
3. Register app with nickname: `cross-auth-frontend`
4. Copy the Firebase config values:
   - `apiKey`
   - `authDomain`
   - `projectId`

You'll use these in the frontend `.env` file.

### Step 4: Create Test Users

1. Go to **Authentication** → **Users**
2. Click **"Add User"**
3. Create test users:
   - `admin@test.com` / `Admin@123`
   - `editor@test.com` / `Editor@123`
   - `viewer@test.com` / `Viewer@123`
4. **Note the UIDs** - you'll need them to assign roles

## 🔧 Installation & Configuration

### 1. Node.js Backend Setup

#### Navigate to Node.js app:
```bash
cd node-app
```

#### Install dependencies:
```bash
npm install
```

#### Create `.env` file:
```env
# Firebase Admin SDK path
FIREBASE_SERVICE_ACCOUNT=./firebase-adminsdk.json

# Server port
PORT=8000
```

#### Place Firebase credentials:
- Copy `firebase-adminsdk.json` to `node-app/` folder

#### Verify setup:
```bash
npm run dev
```

Expected output:
```
Server running on port 8000
```

---

### 2. Python FastAPI Backend Setup

#### Navigate to Python app:
```bash
cd python-app
```

#### Create virtual environment:

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

#### Install dependencies:
```bash
pip install -r requirements.txt
```

#### Create `.env` file:
```env
# Server port
PORT=4000

# Environment
ENVIRONMENT=development

# Firebase Admin SDK path
FIREBASE_SERVICE_ACCOUNT=./firebase-adminsdk.json
```

#### Place Firebase credentials:
- Copy `firebase-adminsdk.json` to `python-app/` folder

#### Verify setup:
```bash
uvicorn app.main:app --reload --port 4000
```

Expected output:
```
INFO: Uvicorn running on http://0.0.0.0:4000
```

---

### 3. React Frontend Setup

#### Navigate to frontend:
```bash
cd frontend
```

#### Install dependencies:
```bash
npm install
```

#### Create `.env` file:
```env
# Firebase Configuration (from Firebase Console)
VITE_FIREBASE_API_KEY=your-api-key-here
VITE_FIREBASE_AUTH_DOMAIN=your-project.firebaseapp.com
VITE_FIREBASE_PROJECT_ID=your-project-id

# Backend API URL (Node.js or Python)
VITE_BASE_URL=http://localhost:4000/api/
```

**Note:** You can switch between Node.js (`http://localhost:8000/api/`) and Python (`http://localhost:4000/api/`) by changing `VITE_BASE_URL`.

#### Verify setup:
```bash
npm run dev
```

Expected output:
```
VITE ready in 500 ms
➜  Local:   http://localhost:5173/
```

## 🎭 Setting User Roles

After creating users in Firebase, assign them roles using custom claims.

### Using Node.js:

```bash
cd node-app
node src/scripts/customClaims.js <USER_UID> <ROLE>
```

**Examples:**
```bash
node src/scripts/customClaims.js abc123xyz admin
node src/scripts/customClaims.js def456uvw editor
node src/scripts/customClaims.js ghi789rst viewer
```

### Using Python:

```bash
cd python-app
python -m app.scripts.set_custom_claims <USER_UID> <ROLE>
```

**Examples:**
```bash
python -m app.scripts.set_custom_claims abc123xyz admin
python -m app.scripts.set_custom_claims def456uvw editor
python -m app.scripts.set_custom_claims ghi789rst viewer
```

**Valid Roles:** `admin`, `editor`, `viewer`

### Getting User UIDs:

1. Go to Firebase Console → Authentication → Users
2. Copy the UID of the user
3. Use it in the commands above

⚠️ **Important:** Users must **log out and log back in** after role assignment to get updated tokens with the new role!

## 🚀 Running the Application

### Start All Services

**Terminal 1 - Node.js Backend:**
```bash
cd node-app
npm run dev
# Running on http://localhost:8000
```

**Terminal 2 - Python Backend:**
```bash
cd python-app
source venv/bin/activate  # or venv\Scripts\activate on Windows
uvicorn app.main:app --reload --port 4000
# Running on http://localhost:4000
```

**Terminal 3 - React Frontend:**
```bash
cd frontend
npm run dev
# Running on http://localhost:5173
```

### Access the Application

1. Open browser: `http://localhost:5173`
2. Sign up or login with test credentials
3. Access protected routes based on your role

## 📡 API Endpoints

Both backends expose identical endpoints:

### Node.js Base URL: `http://localhost:8000/api`
### Python Base URL: `http://localhost:4000/api`

### Public Endpoints

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| GET | `/public` | Public route | ❌ No |

### Protected Endpoints

| Method | Endpoint | Description | Required Role |
|--------|----------|-------------|---------------|
| GET | `/protected` | Basic auth test | Any authenticated |
| GET | `/editor` | Editor access | `editor` or `admin` |
| GET | `/admin` | Admin access | `admin` only |

## 💡 Usage Examples

### 1. Frontend - Login Flow

1. Navigate to `http://localhost:5173`
2. Click **"Login"**
3. Enter credentials: `admin@test.com` / `Admin@123`
4. After login, you'll be redirected to Dashboard
5. Dashboard will show your role and available actions

### 2. Frontend - Testing Protected Routes

The Dashboard component automatically:
- Gets the Firebase ID token
- Makes API calls to backend
- Shows different UI based on role

**Example: Admin user sees:**
- ✅ Access to viewer routes
- ✅ Access to editor routes
- ✅ Access to admin routes

**Example: Viewer user sees:**
- ✅ Access to viewer routes
- ❌ Access to editor routes (blocked)
- ❌ Access to admin routes (blocked)

### 3. API Testing with Postman

#### Step 1: Get Firebase Token in Postman

1. **Create New Request** in Postman
2. **Set Method:** `POST`
3. **Enter URL:**
   ```
   https://identitytoolkit.googleapis.com/v1/accounts:signInWithPassword?key=YOUR_WEB_API_KEY
   ```
   Replace `YOUR_WEB_API_KEY` with your Firebase Web API Key from Firebase Console

4. **Set Headers:**
   - Key: `Content-Type`
   - Value: `application/json`

5. **Set Body** (select `raw` and `JSON`):
   ```json
   {
     "email": "admin@test.com",
     "password": "Admin@123",
     "returnSecureToken": true
   }
   ```

6. **Click Send**

7. **Copy the `idToken`** from the response:
   ```json
   {
     "idToken": "eyJhbGciOiJSUzI1NiIsImtpZCI6IjFkYzBmMTc...",
     "email": "admin@test.com",
     "localId": "PKhH21RTZ2ZsVn1xCZc9q1Ey5UJ2",
     "expiresIn": "3600"
   }
   ```

#### Step 2: Test Node.js Backend

**Test Public Route (No Auth):**
- Method: `GET`
- URL: `http://localhost:8000/api/public`
- Click Send

**Test Protected Route:**
- Method: `GET`
- URL: `http://localhost:8000/api/protected`
- Headers: `Authorization: Bearer YOUR_ID_TOKEN`
- Click Send

**Test Admin Route:**
- Method: `GET`
- URL: `http://localhost:8000/api/admin`
- Headers: `Authorization: Bearer ADMIN_TOKEN`
- Click Send

#### Step 3: Test Python Backend

Use the same token on Python backend (demonstrates cross-system auth):

**Test Protected Route:**
- Method: `GET`
- URL: `http://localhost:4000/api/protected`
- Headers: `Authorization: Bearer YOUR_ID_TOKEN`
- Click Send

**Test Editor Route:**
- Method: `GET`
- URL: `http://localhost:4000/api/editor`
- Headers: `Authorization: Bearer EDITOR_TOKEN`
- Click Send

**Expected Response (Success):**
```json
{
  "message": "Editor access granted.",
  "user": {
    "uid": "PKhH21RTZ2ZsVn1xCZc9q1Ey5UJ2",
    "email": "editor@test.com",
    "role": "editor"
  }
}
```

**Expected Response (Forbidden):**
```json
{
  "detail": "Forbidden: Insufficient role. Required: admin, Your role: viewer"
}
```

### 4. Switching Between Backends

You can test the same token on both backends to verify cross-system authentication:

1. Get token from Firebase (Step 1 above)
2. Test with Node.js: `http://localhost:8000/api/protected`
3. Test with Python: `http://localhost:4000/api/protected`

Both should return success with the same token! ✅

You can also switch backends in frontend by changing `.env`:
```env
# Use Node.js
VITE_BASE_URL=http://localhost:8000/api/

# Or use Python
VITE_BASE_URL=http://localhost:4000/api/
```

## 🧪 Testing the System

### Complete Workflow Test

1. **Create users in Firebase Console**
2. **Assign roles using custom claims script**
3. **Login via frontend** with each user
4. **Test access levels:**
   - Admin: Can access all routes
   - Editor: Can access editor and viewer routes
   - Viewer: Can only access viewer routes

### Role-Based Access Matrix

| Route | Viewer | Editor | Admin |
|-------|--------|--------|-------|
| `/api/public` | ✅ | ✅ | ✅ |
| `/api/protected` | ✅ | ✅ | ✅ |
| `/api/editor` | ❌ | ✅ | ✅ |
| `/api/admin` | ❌ | ❌ | ✅ |

### Running Unit Tests

Both backends include comprehensive unit tests for token validation and role-based access control.

#### Node.js Tests

**Navigate and run:**
```bash
cd node-app
npm test
```

**Expected output:**
```
 PASS  tests/auth.test.js
  ✓ should return 401 if token is missing
  ✓ should call next if token is valid
  ✓ should return 401 if Firebase verification fails
  ✓ should call next if user has allowed role
  ✓ should return 403 if user role is not allowed
  ✓ should return 403 if user has no role

Tests: 6 passed, 6 total
```

#### Python Tests

**Setup test dependencies:**
```bash
cd python-app
source venv/bin/activate  # Mac/Linux
venv\Scripts\activate     # Windows

pip install pytest pytest-asyncio httpx
```

**Run tests:**
```bash
pytest -v
```

**Expected output:**
```
tests/test_auth.py::TestAuthMiddleware::test_should_return_401_if_token_is_missing PASSED
tests/test_auth.py::TestAuthMiddleware::test_should_authenticate_if_token_is_valid PASSED
tests/test_auth.py::TestAuthMiddleware::test_should_return_401_if_firebase_verification_fails PASSED
tests/test_auth.py::TestAuthMiddleware::test_should_allow_access_if_user_has_allowed_role PASSED
tests/test_auth.py::TestAuthMiddleware::test_should_return_403_if_user_role_is_not_allowed PASSED
tests/test_auth.py::TestAuthMiddleware::test_should_return_403_if_user_has_no_role PASSED

6 passed in 0.45s
```

**Run with coverage:**
```bash
pytest --cov=app --cov-report=term-missing
```

### Test Coverage

Both test suites cover:
1. ✅ Token validation (missing, invalid, valid tokens)
2. ✅ Firebase verification failures
3. ✅ Role-based access control
4. ✅ Insufficient permissions handling
5. ✅ Missing role scenarios

## 🐛 Troubleshooting

### Frontend Issues

**Issue: "Cannot connect to backend"**
- ✅ Check if backend is running (`npm run dev` or `uvicorn app.main:app`)
- ✅ Verify `VITE_BASE_URL` in `.env` matches backend URL
- ✅ Check CORS configuration in backend

**Issue: "Firebase authentication failed"**
- ✅ Verify Firebase config in `.env` is correct
- ✅ Check if Email/Password auth is enabled in Firebase Console
- ✅ Ensure user exists in Firebase Authentication

**Issue: "Role not showing"**
- ✅ Run custom claims script to assign role
- ✅ User must **logout and login again** after role assignment
- ✅ Check browser console for token payload

### Backend Issues

**Issue: "Firebase initialization failed"**
- ✅ Verify `firebase-adminsdk.json` file exists
- ✅ Check `FIREBASE_SERVICE_ACCOUNT` path in `.env`
- ✅ Ensure file permissions are correct

**Issue: "Token verification failed"**
- ✅ Ensure token format: `Bearer <token>` (with space)
- ✅ Token expires after 1 hour - get fresh token
- ✅ Verify Firebase project ID matches

**Issue: "Port already in use"**
```bash
# Change port in .env file or kill process:

# Windows:
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Mac/Linux:
lsof -ti:8000 | xargs kill -9
```

**Issue: "CORS error"**
- ✅ Add frontend URL to CORS allowed origins in backend
- ✅ Node.js: Update `cors` middleware in `index.js`
- ✅ Python: Update `CORS_ORIGINS` in `config.py`

### Python-Specific Issues

**Issue: "Module not found"**
```bash
# Activate virtual environment first
source venv/bin/activate  # Mac/Linux
venv\Scripts\activate      # Windows

# Reinstall dependencies
pip install -r requirements.txt
```

## 🔒 Security Best Practices

- ✅ Never commit `.env` files or `firebase-adminsdk.json`
- ✅ Add sensitive files to `.gitignore`
- ✅ Use environment variables for all sensitive data
- ✅ Use HTTPS in production
- ✅ Tokens expire after 1 hour (automatic)
- ✅ Validate all user input on backend
- ✅ Implement rate limiting in production
- ✅ Keep Firebase SDK and dependencies updated

## 📚 Technologies Used

### Backend
- **Node.js** - Express, Firebase Admin SDK, Jest
- **Python** - FastAPI, Firebase Admin SDK, Uvicorn, Pytest

### Frontend
- **React** - Vite, Firebase Client SDK, React Router, Context API

### Authentication
- **Firebase Authentication** - Email/Password auth, Custom Claims

## 📝 Key Concepts Demonstrated

1. **Cross-Platform Token Verification** - Same Firebase token works on Node.js and Python
2. **Role-Based Access Control** - Granular permission control
3. **Custom Claims** - Server-side role management
4. **Protected Routes** - Frontend and backend route protection
5. **Modern Web Stack** - React + Node.js + Python
6. **RESTful API Design** - Consistent API across platforms
7. **Environment Configuration** - `.env` file management
8. **Unit Testing** - Comprehensive test coverage for both backends

## 📖 Additional Resources

- [Firebase Documentation](https://firebase.google.com/docs)
- [Express.js Documentation](https://expressjs.com/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [React Documentation](https://react.dev/)
- [Custom Claims Guide](https://firebase.google.com/docs/auth/admin/custom-claims)



**🎉 Congratulations!** You now have a fully functional cross-system authentication system with Firebase and RBAC!