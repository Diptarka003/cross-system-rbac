import React, { useState } from "react";
import axios from "axios";
import { useUser } from "../context/UserContext";

const Dashboard = () => {
  const { user, role } = useUser();
  const [message, setMessage] = useState("");

  const callProtectedAPI = async (endpoint) => {
    try {
      if (!user) {
        setMessage("You must be logged in to access this API.");
        return;
      }

      const token = await user.getIdToken();

      const response = await axios.get(`${import.meta.env.VITE_BASE_URL}${endpoint}`, {
        headers: {
          Authorization: `Bearer ${token}`,
          "Content-Type": "application/json",
        },
      });

      setMessage(` ${response.data.message || "Success!"}`);
    } 
    catch (error) {
      console.error("API call failed:", error);
      if (error.response) {
        setMessage(`${error.response.data.error || "Access denied"}`);
      } else {
        setMessage("Network or server error occurred.");
      }
    }
  };

  return (
    <div className="dashboard" style={{ textAlign: "center", marginTop: "40px" }}>
      <h2>Welcome, {user?.email || "Guest"}</h2>
      <p><strong>Role:</strong> {role || "N/A"}</p>

      <div style={{ marginTop: "30px", display: "flex", justifyContent: "center", gap: "15px" }}>
        <button onClick={() => callProtectedAPI("admin")}>Admin API</button>
        <button onClick={() => callProtectedAPI("editor")}>Editor API</button>
        <button onClick={() => callProtectedAPI("public")}>Public API</button>
      </div>

      {message && (
        <p style={{ marginTop: "30px", fontWeight: "bold" }}>{message}</p>
      )}
    </div>
  );
};

export default Dashboard;
