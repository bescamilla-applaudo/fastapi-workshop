from fastapi import APIRouter, HTTPException, status

from app.schemas.idea import IdeaCreate, IdeaResponse

router = APIRouter(prefix="/ideas", tags=["ideas"])

ideas: list[dict] = []
_next_id = 1


@router.post("", status_code=status.HTTP_201_CREATED, response_model=IdeaResponse)
async def create_idea(body: IdeaCreate):
    global _next_id
    idea = {"id": _next_id, **body.model_dump()}
    ideas.append(idea)
    _next_id += 1
    return idea


@router.get("", response_model=list[IdeaResponse])
async def list_ideas(category: str | None = None):
    if category is None:
        return ideas
    return [i for i in ideas if i["category"] == category]


@router.get("/{idea_id}", response_model=IdeaResponse)
async def get_idea(idea_id: int):
    for idea in ideas:
        if idea["id"] == idea_id:
            return idea
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Idea not found")


@router.delete("/{idea_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_idea(idea_id: int):
    for index, idea in enumerate(ideas):
        if idea["id"] == idea_id:
            ideas.pop(index)
            return
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Idea not found")
