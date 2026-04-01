from pydantic import BaseModel, Field


class PostBase(BaseModel):
    title: str = Field(max_length=200)
    content: str


class PostCreate(PostBase):
    pass


class PostOut(PostBase):
    id: int = Field(ge=1)


class PostUpdate(PostBase):
    pass