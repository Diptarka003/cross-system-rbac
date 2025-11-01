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
python scripts/set_custom_claims.py <USER_UID> <ROLE>
```

**Examples:**
```bash
python scripts/set_custom_claims.py abc123xyz admin
python scripts/set_custom_claims.py def456uvw editor
python scripts/set_custom_claims.py ghi789rst viewer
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