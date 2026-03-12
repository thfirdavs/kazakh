"use client";

import Link from "next/link";
import { useEffect, useState } from "react";

export default function Nav() {
  const [theme, setTheme] = useState("light");

  useEffect(() => {
    const saved = localStorage.getItem("theme") || "light";
    setTheme(saved);
    document.documentElement.setAttribute("data-theme", saved);
  }, []);

  function toggleTheme() {
    const next = theme === "light" ? "dark" : "light";
    setTheme(next);
    localStorage.setItem("theme", next);
    document.documentElement.setAttribute("data-theme", next);
  }

  return (
    <div className="nav">
      <Link href="/">Home</Link>
      <Link href="/dashboard">Dashboard</Link>
      <Link href="/vocabulary">Vocabulary</Link>
      <Link href="/grammar">Grammar</Link>
      <Link href="/translator">Translator</Link>
      <button onClick={toggleTheme}>{theme === "light" ? "Devil Mode" : "Light Mode"}</button>
    </div>
  );
}
