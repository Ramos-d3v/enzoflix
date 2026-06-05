from pydantic import BaseModel

class Movie(BaseModel):
    title: str
    years: int
    rated: str
    released: str
    runtime: str
    genre: str
