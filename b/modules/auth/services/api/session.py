
# ----------------------- libraries -----------------------



# ----------------------- files -----------------------

# types
from modules.auth.schema.db.user import TypeAuthUserGetIn

# types:


# db
from modules.auth.repository.user import _get_user
    
# api: api/session/session.py

def _create_session_api():
    '''
        !!! problem: session create on what? user_crediantial or jwt?
        1. verify user.
        2. if user exist & session don't expired: return session
        3. if not: return null.
    
    '''
    # with get_db_session(r_user) as db:
        verify_user = _get_user(db=db, user=TypeAuthUserGetIn.model_validate(r_user))
        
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