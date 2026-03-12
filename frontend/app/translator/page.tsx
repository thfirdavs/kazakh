"use client";
import Nav from "@/components/Nav";
import { api } from "@/lib/api";
import { useState } from "react";
export default function TranslatorPage() {
  const [text, setText] = useState("Men do'konga boraman"); const [out, setOut] = useState<any>(null);
  async function run() { setOut(await api("/api/translator/translate", { method: "POST", body: JSON.stringify({ text }) })); }
  return <main className="container"><Nav /><h1>Smart Translator (Kazakh ↔ Uzbek)</h1><textarea rows={4} value={text} onChange={(e) => setText(e.target.value)} /><button onClick={run}>Translate</button>{out && <div className="card" style={{ marginTop: 16 }}><p><b>Formal:</b> {out.formal}</p><p><b>Spoken:</b> {out.spoken}</p></div>}</main>;
}
