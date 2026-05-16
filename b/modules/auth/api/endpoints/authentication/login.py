# ----------------------- libraries -----------------------
from fastapi import APIRouter, status, Request


# ----------------------- files -----------------------

# types
from modules.auth.schema.api.login import TypeAuthLoginIn

# services:
from modules.auth.services.api.authentication import _login_user_api

# app:

auth_login_router = APIRouter()


# add user:
@auth_login_router.post('/', status_code=status.HTTP_200_OK) # auth/login/
def login(user: TypeAuthLoginIn, request: Request):
    u = _login_user_api(user=user, request=request)
    
    return u