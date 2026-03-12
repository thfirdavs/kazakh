from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import auth, dashboard, dialogues, flashcards, grammar, translator, users, vocab
from app.db.session import Base, engine

app = FastAPI(title="QazaqSpeak API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(dashboard.router)
app.include_router(vocab.router)
app.include_router(translator.router)
app.include_router(grammar.router)
app.include_router(dialogues.router)
app.include_router(flashcards.router)


@app.get("/health")
def health():
    return {"status": "ok"}
