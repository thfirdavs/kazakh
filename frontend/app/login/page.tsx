"use client";
import Nav from "@/components/Nav";
import { api } from "@/lib/api";
import { useState } from "react";
export default function LoginPage() {
  const [email, setEmail] = useState(""); const [password, setPassword] = useState(""); const [msg, setMsg] = useState("");
  async function login() { try { const res = await api("/api/auth/login", { method: "POST", body: JSON.stringify({ email, password }) }); localStorage.setItem("token", res.access_token); setMsg("Logged in"); } catch { setMsg("Invalid credentials"); } }
  return <main className="container"><Nav /><h1>Login</h1><input placeholder="Email" value={email} onChange={(e) => setEmail(e.target.value)} /><input placeholder="Password" type="password" value={password} onChange={(e) => setPassword(e.target.value)} /><button onClick={login}>Login</button><p>{msg}</p></main>;
}
