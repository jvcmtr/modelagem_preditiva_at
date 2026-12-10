from pathlib import Path
from datetime import datetime
from pydantic import BaseModel, Field
import json
from topics_classifier import TopicosEnum
import sqlite3

from constants import CONTEXT_DB_PATH

class TrocaDeMensagens(BaseModel):
    id: int | None = Field(default=None)
    session_key: str = Field()
    pergunta: str = Field()
    resposta: str = Field()
    topicos: list[TopicosEnum] = Field(default=[])
    criado_em: datetime = Field(default_factory=datetime.now)


class ContextDB():
    def __init__(self, db_path: Path = CONTEXT_DB_PATH):
        self.db_path = Path(db_path)
        self._init_db()

    def _connect(self) -> sqlite3.Connection:
        return sqlite3.connect(self.db_path)

    def _init_db(self) -> None:
        with self._connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS trocas_msg (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    session_key TEXT NOT NULL,
                    pergunta TEXT NOT NULL,
                    resposta TEXT NOT NULL,
                    topicos TEXT NOT NULL,
                    criado_em TEXT NOT NULL
                )
                """
            )
            conn.commit()

    def get_by_session(self, session_key:str, limit=10) -> list[TrocaDeMensagens]:
        data = []
        with self._connect() as conn:
            data = conn.execute("""
                SELECT id, session_key, pergunta, resposta, topicos, criado_em FROM trocas_msg 
                WHERE session_key=? 
                ORDER BY criado_em DESC LIMIT ?
                """, (session_key, limit) 
            ).fetchall()
        
        return [ TrocaDeMensagens(
                id=dt[0],
                session_key=dt[1],
                pergunta=dt[2],
                resposta=dt[3],
                topicos=json.loads(dt[4]),
                criado_em=dt[5]
            ) for dt in data
        ]

    def save_exchange(self, data : TrocaDeMensagens) -> None:
        topicos = json.dumps([t.value for t in data.topicos])
        with self._connect() as conn:
            conn.execute(
                "INSERT INTO trocas_msg (session_key, pergunta, resposta, topicos, criado_em) VALUES (?, ?, ?, ?, ?)",
                (data.session_key, data.pergunta, data.resposta, topicos, data.criado_em)
            )
            conn.commit()