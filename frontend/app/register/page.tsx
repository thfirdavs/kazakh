"use client";
import Nav from "@/components/Nav";
import { api } from "@/lib/api";
import { useState } from "react";
export default function RegisterPage() {
  const [username, setUsername] = useState(""); const [email, setEmail] = useState(""); const [password, setPassword] = useState(""); const [msg, setMsg] = useState("");
  async function register() { try { const res = await api("/api/auth/register", { method: "POST", body: JSON.stringify({ username, email, password }) }); localStorage.setItem("token", res.access_token); setMsg("Registered successfully"); } catch { setMsg("Registration failed"); } }
  return <main className="container"><Nav /><h1>Register</h1><input placeholder="Username" value={username} onChange={(e) => setUsername(e.target.value)} /><input placeholder="Email" value={email} onChange={(e) => setEmail(e.target.value)} /><input placeholder="Password" type="password" value={password} onChange={(e) => setPassword(e.target.value)} /><button onClick={register}>Create account</button><p>{msg}</p></main>;
}
