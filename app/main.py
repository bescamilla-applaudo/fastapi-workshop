"""FastAPI Workshop — Starter App.

This is your starting point. It only has a health check.
Your job: build the Ideas API phase by phase using Copilot.
"""

from fastapi import FastAPI, HTTPException, status

app = FastAPI(
    title="Ideas API",
    description="API for managing startup ideas",
    version="0.1.0",
)

ideas: list[dict] = []
_next_id = 1


@app.get("/health")
async def health_check():
    return {"status": "ok"}


@app.post("/ideas", status_code=status.HTTP_201_CREATED)
async def create_idea(title: str, description: str = "", category: str = "general"):
    global _next_id
    idea = {"id": _next_id, "title": title, "description": description, "category": category}
    ideas.append(idea)
    _next_id += 1
    return idea


@app.get("/ideas")
async def list_ideas(category: str | None = None):
    if category is None:
        return ideas
    return [i for i in ideas if i["category"] == category]


@app.get("/ideas/{idea_id}")
async def get_idea(idea_id: int):
    for idea in ideas:
        if idea["id"] == idea_id:
            return idea
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Idea not found")


@app.delete("/ideas/{idea_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_idea(idea_id: int):
    for index, idea in enumerate(ideas):
        if idea["id"] == idea_id:
            ideas.pop(index)
            return
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Idea not found")
