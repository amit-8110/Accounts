
# ----------------------- libraries -----------------------



# ----------------------- files -----------------------

# types
from modules.auth.schema.api.register import TypeAuthRegisterUserIn, TypeAuthRegisterUserOut
from modules.auth.schema.api.login import TypeAuthLogOutIn, TypeAuthLogoutOut

# types:
from modules.auth.schema.db.user import TypeAuthUserCreateIn, TypeAuthUserGetIn, TypeAuthUserVerifyIn
from modules.auth.schema.db.session import TypeAuthSessionCreateIn, TypeAuthSessionGetIn

# from modules.auth.schema.api.login import TypeAuthLoginIn

# db
from shared.database import get_db_session
from modules.auth.repository.user import _add_user, _get_user, _verify_user
from modules.auth.repository.session import _create_session, _get_session, _remove_session


# api: api/authentication/register.py

def _register_user_api(r_user: TypeAuthRegisterUserIn, request):
    
    '''
        1. check if user present or not.
        2. if present: return None.
        3. if not present: add new user.
        4. create new session.
        5. create access token (exclude for now).
        6. return both.
    '''
    
    with get_db_session() as db:
        # check if user already present or not:
        user_present = _get_user(db=db, user=TypeAuthUserGetIn.model_validate(r_user))
        
        
        if user_present: # user already present
            return TypeAuthRegisterUserOut(
                user=None,
                session=None,
                user_exist=True,
                message='User Already Present',
                status=False
            )
        
        new_user = _add_user(db=db, user=TypeAuthUserCreateIn.model_validate(r_user))
        
        # get new session:
        new_session = _create_session(db=db, session=TypeAuthSessionCreateIn(
            user_id=new_user.user.id,
            device_name='',
            user_agent=request.headers.get("user-agent"),
            ip_address=request.client.host
        ))
        
        # get access token:
        # access_token = get_access_token()
        
        return TypeAuthRegisterUserOut(
            user=new_user,
            session=new_session,
            user_exist=True,
            message='User & Session Created Successfully.',
            status=True
        )
        
    
# api: api/authentication/login.py
def _login_user_api(user: TypeAuthUserVerifyIn, request):
    
    '''
        1. verify user.
        2. if user exist & password verified: get session
        3. if not: return null.
    
    '''
    with get_db_session() as db:
        verify_user = _verify_user(db=db, user=TypeAuthUserVerifyIn.model_validate(user))
        
        # (if user exist & password valid:)
        if verify_user.status and verify_user.password_verified:
            # get session by user_id
            verify_session = _get_session(db=db, ss=TypeAuthSessionGetIn(user_id=verify_user.user.id))
            
            # if valid session:
            if verify_session.status:
                return TypeAuthRegisterUserOut(
                    user=verify_user,
                    session=verify_session,
                    user_exist=True,
                    message=verify_user.message,
                    status=True
                )
            
            else:
                # create new session and return
                new_session = _create_session(db=db, session=TypeAuthSessionCreateIn(
                    user_id=verify_user.user.id,
                    device_name='',
                    user_agent=request.headers.get("user-agent"),
                    ip_address=request.client.host
                ))
                
                return TypeAuthRegisterUserOut(
                    user=verify_user,
                    session=new_session,
                    user_exist=True,
                    message=verify_user.message,
                    status=True
                )
              
        # (if user exist but password false:)  
        elif verify_user.status and verify_user.password_verified == False:
            return TypeAuthRegisterUserOut(
                user=None,
                session=None,
                user_exist=True,
                message=verify_user.message,
                status=False
            )
            
        # (if user doesn't exist)
        else:
            return TypeAuthRegisterUserOut(
                user=None,
                session=None,
                user_exist=False,
                message=verify_user.message,
                status=False
            )
                
        
# api: api/authentication/logout.py
def _logout_user_api(ss: TypeAuthLogOutIn, request):
    with get_db_session() as db:
        verify_ss = _remove_session(db=db, ss=TypeAuthSessionGetIn(token_hash=ss.session_token))
        
        return TypeAuthLogoutOut.model_validate(verify_ss)
        
