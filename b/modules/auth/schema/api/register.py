
# libraries

from pydantic import BaseModel
from datetime import datetime


# files

from modules.auth.schema.db.user import TypeAuthUserOut
from modules.auth.schema.db.session import TypeAuthSessionOut


# --------------------------- api: register ---------------------------
    
    
class TypeAuthRegisterUserIn(BaseModel):
    email: str | None
    country_code: int | None
    phone: int | None
    username: str
    
    password_hash: str
    
    status: str = 'ACTIVE'
    role: str = 'USER'
    
    email_verified: int | False
    phone_verified: int | False
    
    
    
class TypeAuthRegisterUserOut(BaseModel):
    user: TypeAuthUserOut | None
    session: TypeAuthSessionOut | None
    user_exist: bool | None
    message: str
    status: bool | None
