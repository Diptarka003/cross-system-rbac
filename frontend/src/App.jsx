import React from "react";
import Dashboard from "./components/Dashboard";
import Login from "./components/login";
import Signup from "./components/signup";
import { UserProvider, useUser } from "./context/UserContext";

function AppContent() {
  const { user } = useUser();

  console.log("Current user:", user);

  if (user) {
    return <Dashboard />;
  }

  return (
    <div style={{ textAlign: "center", marginTop: "50px" }}>
      <h2>Welcome to Cross-System Auth</h2>
      <Signup />
      <Login />
    </div>
  );
}

export default function App() {
  return (
    <UserProvider>
      <AppContent />
    </UserProvider>
  );
}
