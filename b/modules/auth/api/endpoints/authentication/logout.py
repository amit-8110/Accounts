# ----------------------- libraries -----------------------
from fastapi import APIRouter, status, Request


# ----------------------- files -----------------------

# types
from modules.auth.schema.api.login import TypeAuthLogoutIn

# services:
from modules.auth.services.api.authentication import _logout_user_api

# app:

auth_login_router = APIRouter()


# add user:
@auth_login_router.post('/', status_code=status.HTTP_200_OK) # auth/logout/
def login(ss: TypeAuthLogoutIn, request: Request):
    u = _logout_user_api(ss=ss, request=request)
    
    return u