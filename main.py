from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import json
import os
from datetime import datetime
import uuid

app = FastAPI(title="AI Diary Backend")

class Memory(BaseModel):
    ai_id: str
    user_id: str
    content: str
    importance: float  # 0.0 to 1.0

MEMORIES_FILE = "./memories/memories.json"

def load_memories() -> List[dict]:
    if os.path.exists(MEMORIES_FILE):
        try:
            with open(MEMORIES_FILE, "r") as f:
                return json.load(f)
        except:
            return []
    return []

def save_memories(memories: List[dict]):
    os.makedirs(os.path.dirname(MEMORIES_FILE), exist_ok=True)
    with open(MEMORIES_FILE, "w") as f:
        json.dump(memories, f, indent=2)

@app.get("/")
async def root():
    return {"message": "AI Diary Backend is running!", "endpoints": ["/memory", "/memory/{ai_id}/{user_id}"]}

@app.post("/memory")
async def save_memory(memory: Memory):
    memories = load_memories()
    new_memory = {
        "id": str(uuid.uuid4()),
        "ai_id": memory.ai_id,
        "user_id": memory.user_id,
        "content": memory.content,
        "importance": memory.importance,
        "timestamp": datetime.now().isoformat()
    }
    memories.append(new_memory)
    save_memories(memories)
    return {"status": "saved", "memory": new_memory}

@app.get("/memory/{ai_id}/{user_id}")
async def get_memories(ai_id: str, user_id: str):
    memories = load_memories()
    filtered = [m for m in memories if m["ai_id"] == ai_id and m["user_id"] == user_id]
    return {"memories": filtered}

@app.get("/healthz/")
async def health():
    return {"status": "healthy"}
