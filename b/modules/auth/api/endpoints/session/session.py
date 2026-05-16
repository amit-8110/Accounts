# ----------------------- libraries -----------------------
from fastapi import APIRouter, status


# ----------------------- files -----------------------

# types


# services:
from services.api.session import _create_session_api

# app:

auth_session_router = APIRouter()


# add user:

# POST:   /sessions        -> create session
@auth_session_router.post('/', status_code=status.HTTP_201_CREATED)
def create_session(session):
    u = _create_session_api(user=user)
    
    return u