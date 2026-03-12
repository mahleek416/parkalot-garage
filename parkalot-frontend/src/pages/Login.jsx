import { Link, useNavigate } from "react-router-dom";
import { useState } from "react";

export default function Login() {
  const nav = useNavigate();
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");

  function submit(e) {
    e.preventDefault();

    // TEMP: fake login (we’ll wire backend later)
    localStorage.setItem("parkalot_token", "demo-token");
    localStorage.setItem("parkalot_user", JSON.stringify({ email }));

    nav("/");
  }

  return (
    <div style={{ minHeight: "100vh", display: "grid", placeItems: "center", fontFamily: "Arial" }}>
      <div style={{ width: 380, padding: 24, border: "1px solid #eee", borderRadius: 12, boxShadow: "0 10px 30px rgba(0,0,0,0.06)" }}>
        <h1 style={{ margin: 0, textAlign: "center" }}>Welcome back!</h1>
        <p style={{ textAlign: "center", marginTop: 8 }}>
          Do not have an account yet? <Link to="/register">Create account</Link>
        </p>

        <form onSubmit={submit} style={{ marginTop: 18, display: "grid", gap: 12 }}>
          <div>
            <label>Email *</label>
            <input
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              style={{ width: "100%", padding: 10, borderRadius: 8, border: "1px solid #ddd" }}
              placeholder="wale@gmail.com"
              required
            />
          </div>

          <div>
            <label>Password *</label>
            <input
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              type="password"
              style={{ width: "100%", padding: 10, borderRadius: 8, border: "1px solid #ddd" }}
              placeholder="********"
              required
            />
          </div>

          <button
            type="submit"
            style={{ padding: 12, borderRadius: 8, border: "none", background: "#1f73ff", color: "white", fontWeight: 700, cursor: "pointer" }}
          >
            Sign in
          </button>
        </form>
      </div>
    </div>
  );
}