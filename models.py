from pydantic import BaseModel

class User(BaseModel):
    name: str
    email: str
    password: str
    role: str  # company or applicant

class Job(BaseModel):
    title: str
    description: str
    company_id: str