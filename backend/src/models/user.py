from datetime import datetime
from pydantic import BaseModel

class User(BaseModel):
    id: int
    email: str
    is_active: bool
    software_background: str
    hardware_background: str
    preferred_language: str
    date_joined: datetime