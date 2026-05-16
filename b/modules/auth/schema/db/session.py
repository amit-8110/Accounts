
# libraries

from pydantic import BaseModel
from datetime import datetime



# --------------------------- session ---------------------------


class TypeAuthSessionGetIn(BaseModel):
    id: int | None
    user_id: int | None
    token_hash: str | None
    
 
class TypeAuthSessionGetOut(BaseModel):
    id: int
    user_id: int
    token_hash: str
    
    device_name: str
    user_agent: str
    ip_address: str
    
    created_at: datetime
    expired_at: datetime
    
    expired_in: datetime

class TypeAuthSessionOut(BaseModel):
    session: TypeAuthSessionOut | None
    expired_in: datetime | bool = False | None
    message: str
    status: bool | False
    
    
class TypeAuthSessionCreateIn(BaseModel):
    user_id: int
    
    device_name: str = ""
    user_agent: str = ""
    ip_address: str = ""
    
    

class TypeAuthSessionVerifyOut(BaseModel):
    pass