
# libraries

from pydantic import BaseModel
from datetime import datetime
# --------------------------- register ---------------------------

class TypeAuthLoginIn(BaseModel):
    id: int | None
    email: str | None
    country_code: int  | None
    phone: int | None
    username: str  | None
    
    password: str
    


class TypeAuthLogoutIn(BaseModel):
    session_token: str
    

class TypeAuthLogoutOut(BaseModel):
    message: str
    status: bool
    