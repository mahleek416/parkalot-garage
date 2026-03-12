import { Link, useNavigate } from "react-router-dom";
import { useState } from "react";

export default function Register() {
  const nav = useNavigate();
  const [form, setForm] = useState({
    firstName: "",
    lastName: "",
    phone: "",
    email: "",
    password: "",
    confirm: "",
  });

  function set(k, v) {
    setForm((p) => ({ ...p, [k]: v }));
  }

  function submit(e) {
    e.preventDefault();
    if (form.password !== form.confirm) {
      alert("Passwords do not match");
      return;
    }

    // TEMP: after register, send to login
    nav("/login");
  }

  return (
    <div style={{ minHeight: "100vh", display: "grid", placeItems: "center", fontFamily: "Arial" }}>
      <div style={{ width: 380, padding: 24, border: "1px solid #eee", borderRadius: 12, boxShadow: "0 10px 30px rgba(0,0,0,0.06)" }}>
        <h1 style={{ margin: 0, textAlign: "center" }}>Welcome back!</h1>
        <p style={{ textAlign: "center", marginTop: 8 }}>
          Have an account? <Link to="/login">Login</Link>
        </p>

        <form onSubmit={submit} style={{ marginTop: 18, display: "grid", gap: 12 }}>
          <div>
            <label>First Name *</label>
            <input value={form.firstName} onChange={(e) => set("firstName", e.target.value)}
              style={{ width: "100%", padding: 10, borderRadius: 8, border: "1px solid #ddd" }} required />
          </div>

          <div>
            <label>Last Name *</label>
            <input value={form.lastName} onChange={(e) => set("lastName", e.target.value)}
              style={{ width: "100%", padding: 10, borderRadius: 8, border: "1px solid #ddd" }} required />
          </div>

          <div>
            <label>Phone Number *</label>
            <input value={form.phone} onChange={(e) => set("phone", e.target.value)}
              style={{ width: "100%", padding: 10, borderRadius: 8, border: "1px solid #ddd" }} required />
          </div>

          <div>
            <label>Email *</label>
            <input value={form.email} onChange={(e) => set("email", e.target.value)}
              style={{ width: "100%", padding: 10, borderRadius: 8, border: "1px solid #ddd" }} required />
          </div>

          <div>
            <label>Password *</label>
            <input type="password" value={form.password} onChange={(e) => set("password", e.target.value)}
              style={{ width: "100%", padding: 10, borderRadius: 8, border: "1px solid #ddd" }} required />
          </div>

          <div>
            <label>Confirm Password *</label>
            <input type="password" value={form.confirm} onChange={(e) => set("confirm", e.target.value)}
              style={{ width: "100%", padding: 10, borderRadius: 8, border: "1px solid #ddd" }} required />
          </div>

          <button
            type="submit"
            style={{ padding: 12, borderRadius: 8, border: "none", background: "#1f73ff", color: "white", fontWeight: 700, cursor: "pointer" }}
          >
            Register
          </button>
        </form>
      </div>
    </div>
  );
}