from pydantic import BaseModel, Field

class Marks(BaseModel):
    Mathematics: int = Field(..., ge=0, le=100)
    Physics: int = Field(..., ge=0, le=100)
    Chemistry: int = Field(..., ge=0, le=100)

class StudentCreate(BaseModel):
    name: str
    roll_no: int
    marks: Marks

class StudentUpdate(BaseModel):
    name: str
    marks: Marks

class StudentResponse(BaseModel):
    name: str
    roll_no: int
    marks: Marks
    total: int
    percentage: float
    result: str