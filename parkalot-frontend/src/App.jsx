import { useEffect, useState } from "react";
import { Routes, Route, Navigate } from "react-router-dom";

import Login from "./pages/Login";
import Register from "./pages/Register";

function Home() {
  const [garages, setGarages] = useState([]);
  const [err, setErr] = useState("");

  useEffect(() => {
    setErr("");
    fetch("http://127.0.0.1:8000/garages/")
      .then((res) => {
        if (!res.ok) throw new Error(`HTTP ${res.status}`);
        return res.json();
      })
      .then((data) => setGarages(data))
      .catch((e) => setErr(e.message || "Failed to fetch garages"));
  }, []);

  function logout() {
    localStorage.removeItem("parkalot_token");
    localStorage.removeItem("parkalot_user");
    window.location.href = "/login";
  }

  return (
    <div style={{ padding: "40px", fontFamily: "Arial" }}>
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
        <h1 style={{ margin: 0 }}>Parkalot Booking System</h1>

        <button
          onClick={logout}
          style={{
            padding: "10px 14px",
            borderRadius: "8px",
            border: "1px solid #ccc",
            background: "white",
            cursor: "pointer",
            fontWeight: 700,
          }}
        >
          Logout
        </button>
      </div>

      <h2 style={{ marginTop: 30 }}>Garages</h2>

      {err && <p style={{ color: "crimson" }}>Error: {err}</p>}

      {garages.length === 0 ? (
        <p>No garages found.</p>
      ) : (
        garages.map((garage) => (
          <div
            key={garage.garage_id}
            style={{
              border: "1px solid #ccc",
              padding: "15px",
              marginBottom: "10px",
              borderRadius: "8px",
            }}
          >
            <h3>{garage.name}</h3>
            <p>Location: {garage.location}</p>
            <p>Capacity: {garage.capacity}</p>
          </div>
        ))
      )}
    </div>
  );
}

function RequireAuth({ children }) {
  const token = localStorage.getItem("parkalot_token");
  return token ? children : <Navigate to="/login" replace />;
}

export default function App() {
  return (
    <Routes>
      <Route path="/login" element={<Login />} />
      <Route path="/register" element={<Register />} />

      <Route
        path="/"
        element={
          <RequireAuth>
            <Home />
          </RequireAuth>
        }
      />

      <Route path="*" element={<Navigate to="/" replace />} />
    </Routes>
  );
}