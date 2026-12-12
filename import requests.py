from uuid import uuid4

import uvicorn
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Quest API")

quests: dict[str, int] = {}


class QuestCreate(BaseModel):
    hearts: int = Field(ge=1, le=3, strict=True)


class QuestResponse(BaseModel):
    success: bool
    quest_id: str
    hearts: int


@app.post("/quests", response_model=QuestResponse, status_code=201)
def create_quest(quest: QuestCreate) -> QuestResponse:
    quest_id = uuid4().hex
    quests[quest_id] = quest.hearts
    return QuestResponse(success=True, quest_id=quest_id, hearts=quest.hearts)


@app.get("/quests/{quest_id}", response_model=QuestResponse)
def get_quest(quest_id: str) -> QuestResponse:
    hearts = quests.get(quest_id)
    if hearts is None:
        raise HTTPException(status_code=404, detail="Quest not found")
    return QuestResponse(success=True, quest_id=quest_id, hearts=hearts)


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
