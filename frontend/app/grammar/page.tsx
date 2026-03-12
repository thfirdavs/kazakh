"use client";
import Nav from "@/components/Nav";
import { api } from "@/lib/api";
import { useEffect, useState } from "react";
export default function GrammarPage() {
  const [items, setItems] = useState<any[]>([]);
  useEffect(() => { api("/api/grammar/lessons").then(setItems); }, []);
  return <main className="container"><Nav /><h1>Grammar Lessons</h1><div className="grid">{items.map((l) => <div className="card" key={l.id}><h3>{l.title}</h3><p>{l.explanation}</p><p><b>Examples:</b> {l.examples}</p><p><b>Exercise:</b> {l.exercises}</p></div>)}</div></main>;
}
