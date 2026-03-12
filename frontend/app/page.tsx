import Nav from "@/components/Nav";

export default function Home() {
  return (
    <main className="container">
      <Nav />
      <h1>QazaqSpeak</h1>
      <p>Duolingo-style Kazakh learning platform for Uzbek speakers.</p>
      <div className="grid grid-3">
        <div className="card"><h3>Vocabulary</h3><p>5000+ words with examples and pronunciation.</p></div>
        <div className="card"><h3>Real Dialogues</h3><p>Store, restaurant, work, travel, and slang.</p></div>
        <div className="card"><h3>Gamified Progress</h3><p>XP, level, streak, flashcards, and achievements.</p></div>
      </div>
    </main>
  );
}
