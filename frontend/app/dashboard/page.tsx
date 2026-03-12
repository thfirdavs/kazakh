"use client";
import Nav from "@/components/Nav";
import { api } from "@/lib/api";
import { useEffect, useState } from "react";
export default function Dashboard() {
  const [data, setData] = useState<any>(null);
  const [error, setError] = useState("");
  useEffect(() => { api("/api/dashboard/overview").then(setData).catch(() => setError("Login required")); }, []);
  return <main className="container"><Nav /><h1>Dashboard</h1>{error && <p>{error}</p>}{data && <div className="grid grid-3"><div className="card"><h3>XP</h3><p>{data.xp_points}</p></div><div className="card"><h3>Level</h3><p>{data.level}</p></div><div className="card"><h3>Streak</h3><p>{data.streak} days</p></div><div className="card"><h3>Saved Words</h3><p>{data.saved_words}</p></div><div className="card"><h3>Completed Lessons</h3><p>{data.completed_lessons}</p></div><div className="card"><h3>Level Progress</h3><div className="progress"><span style={{ width: `${data.xp_points % 100}%` }} /></div></div></div>}</main>;
}
