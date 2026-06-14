from pydantic import BaseModel, Field, field_validator


class IdeaCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    description: str = ""
    category: str = Field(default="general", max_length=50)
    is_public: bool = False

    @field_validator("title")
    @classmethod
    def title_not_whitespace(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("title must not be blank")
        return v


class IdeaResponse(BaseModel):
    id: int
    title: str
    description: str
    category: str
    is_public: bool
