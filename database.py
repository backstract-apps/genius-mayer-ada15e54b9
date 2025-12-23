

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-119c2de5b1a84ecbac0b94ee8ab4c166-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjY0ODg0OTYsInAiOnsicm9hIjp7Im5zIjpbImE3ZTBjNDZjLWVjODYtNGFmNC1hNGE0LTg0NTcwYmJhODZlZSJdfSwicnciOnsibnMiOlsiYTdlMGM0NmMtZWM4Ni00YWY0LWE0YTQtODQ1NzBiYmE4NmVlIl19fSwicmlkIjoiYjc3NWM0MzEtZmI0ZS00YjQwLTg4NjEtYzBhNjUxNzA5OWI0In0.tn9iYbx0SFr-3HborhTT0dqFhX6jZ8ea7uLwDZuGdBAefv0IFTxwls8gkCKuFdZwK6ai-GTXYE6WAGVtVdqgAw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

