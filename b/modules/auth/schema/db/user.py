
# libraries

from pydantic import BaseModel
from datetime import datetime


# files

# from modules.auth.schema.api.register

# --------------------------- user ---------------------------

# create user:
class TypeAuthUserCreateIn(BaseModel):
    email: str
    country_code: int
    phone: int
    username: str
    
    password_hash: str
    
    status: str = 'ACTIVE'
    role: str = 'USER'
    
    email_verified: int
    phone_verified: int
    



# Get user:
class TypeAuthUserGetIn(BaseModel):
    id: int | None
    email: str | None
    phone: str | None
    username: str | None
    
    
class TypeAuthUserGetOut(BaseModel):
    id: int
    email: str
    phone: int
    username: str
    
    status: str
    role: str
    
    email_verified: int
    phone_verified: int
    
    created_at: datetime
    
    
class TypeAuthUserOut(BaseModel):
    user: TypeAuthUserGetOut | None
    password_verified: bool | None
    message: str
    status: bool | False
    
    
    
class TypeAuthUserVerifyIn(BaseModel):
    id: int | None
    email: str | None
    country_code: int  | None
    phone: str | None
    username: str | None
    
    password: str
    
    
    
class TypeAuthUserVerifyOut(BaseModel):
    user: TypeAuthUserCreateOut | None
    password_verified: bool | None
    

    
# user Login:
class TypeAuthUserLoginOut(BaseModel):
    user: dict | None
    session: dict | None
    

class TypeAuthUserLoginIn(BaseModel):
    email: str | None
    country_code: int  | None
    phone: int | None
    username: str  | None
    
    password: str