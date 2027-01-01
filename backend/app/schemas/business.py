from pydantic import BaseModel, Field


class BusinessCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    industry: str
    description: str = Field(max_length=500)