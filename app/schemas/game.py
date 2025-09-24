from pydantic import BaseModel, Field

class GameCreate(BaseModel):
  title: str = Field(min_length=1, max_length=150)
  year: int
  category: str = Field(min_length=1, max_length=100)
  
class GameRead(BaseModel):
  id: int
  title: str
  year: int
  category: str
