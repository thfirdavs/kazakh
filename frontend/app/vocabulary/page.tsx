"use client";
import Nav from "@/components/Nav";
import { api } from "@/lib/api";
import { useEffect, useState } from "react";
export default function VocabularyPage() {
  const [words, setWords] = useState<any[]>([]); const [q, setQ] = useState("");
  async function load() { setWords(await api(`/api/vocab/words?q=${encodeURIComponent(q)}&limit=30`)); }
  useEffect(() => { load(); }, []);
  return <main className="container"><Nav /><h1>Vocabulary Dictionary</h1><input placeholder="Search Kazakh / Uzbek" value={q} onChange={(e) => setQ(e.target.value)} /><button onClick={load}>Search</button><div className="grid" style={{ marginTop: 16 }}>{words.map((w) => <div className="card" key={w.id}><h3>{w.kazakh_word} — {w.transcription}</h3><p><b>Uzbek:</b> {w.uzbek_translation}</p><p><b>Example:</b> {w.example_sentence}</p><p><b>Translation:</b> {w.example_translation}</p><small>{w.category} · {w.difficulty_level}</small></div>)}</div></main>;
}
