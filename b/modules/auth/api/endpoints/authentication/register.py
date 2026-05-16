# ----------------------- libraries -----------------------
from fastapi import APIRouter, status, Request


# ----------------------- files -----------------------

# types
from modules.auth.schema.api.register import TypeAuthRegisterUserIn, TypeAuthRegisterUserOut

# services:
from modules.auth.services.api.authentication import _register_user_api

# app:

auth_register_router = APIRouter()


# add user:
@auth_register_router.post('/', status_code=status.HTTP_201_CREATED)
def register(user: TypeAuthRegisterUserIn, request: Request):
    u = _register_user_api(user=user, request=request)
    
    return u