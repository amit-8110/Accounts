
# ----------------------- library -----------------------

from fastapi import APIRouter


# ----------------------- files -----------------------

from modules.auth.api.endpoints.authentication.register import auth_register_router
from modules.auth.api.endpoints.authentication.login import auth_login_router
from modules.auth.api.endpoints.session.session import auth_session_router



auth_router = APIRouter()


auth_router.include_router(auth_register_router, prefix='/register') # api/auth/register
auth_router.include_router(auth_login_router, prefix='/login') # api/auth/login
auth_router.include_router(auth_session_router, prefix='/session') # api/auth/session



@auth_router.get('/') # api/auth
def f(ids: str):
    return 'api/auth/: home'