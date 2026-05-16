# ----------------------- libraries -----------------------
from sqlalchemy.orm import Session
from datetime import datetime, timezone, timedelta

# ----------------------- files -----------------------


# types
from modules.auth.schema.db.session import (
    TypeAuthSessionGetIn,
    TypeAuthSessionGetOut,
    TypeAuthSessionGetOut,
    TypeAuthSessionCreateIn,
    TypeAuthSessionOut
)

# models
from modules.auth.models.session import Session as SessionModel

# config
from modules.auth.config.auth import APP_CONFIG

# utils
from shared.utils.crypto import _create_random_hash

# app:




# add_session:

def _get_session(db: Session, ss: TypeAuthSessionGetIn):
    result_ss = db.query(SessionModel).where(
        SessionModel.id == ss.id if ss.id else
        SessionModel.user_id == ss.user_id if ss.user_id else
        SessionModel.token_hash == ss.token_hash
    ).one_or_none()
    
    if result_ss:
        '''
            if session exist: check if valid or not:
                - if valid: return it
                - if not valid: remove it and return null
        '''
        
        if datetime.now(timezone.utc) < result_ss.expired_at.timestamp():
            return TypeAuthSessionOut(
                session=TypeAuthSessionGetOut.model_validate(result_ss),
                expired_in=result_ss.expired_at - datetime.now(timezone.utc),
                message=f'Session Exist & Valid for {result_ss.expired_at - datetime.now(timezone.utc)}',
                status=True
            )
            
        else:
            ''' remove the session& return null '''
            _ = _remove_session(db=db, ss=TypeAuthSessionGetIn.model_validate(result_ss))
            
            return TypeAuthSessionOut(
            session=None,
            expired_in=None,
            message="Session Doesn't Exist",
            status=False
        )
    else:
        return TypeAuthSessionOut(
            session=None,
            expired_in=None,
            message="Session Doesn't Exist",
            status=False
        )




def _remove_session(db: Session, ss: TypeAuthSessionGetIn):
    _ss = db.query(SessionModel).where(
        SessionModel.id == ss.id if ss.id else
        SessionModel.user_id == ss.user_id if ss.user_id else
        SessionModel.token_hash == ss.token_hash
    ).one_or_none()
    
    if _ss:
        db.delete(_ss)
        db.commit()
        
        return TypeAuthSessionOut(
            session=None,
            expired_in=None,
            message="Session Removed successfully.",
            status=True
        )
    else:
        return TypeAuthSessionOut(
            session=None,
            expired_in=None,
            message="No Session Found.",
            status=False
        )



def _create_session(db: Session, session: TypeAuthSessionCreateIn):
    
    new_ss = SessionModel(
        user_id=session.user_id,
        token_hash=_create_random_hash(32),
    
        device_name=session.device_name,
        user_agent=session.user_agent,
        ip_address=session.ip_address
    )
    
    db.add(new_ss)
    db.commit()
    db.refresh(new_ss)
    
    return TypeAuthSessionOut(
        session=TypeAuthSessionGetOut.model_validate(new_ss),
        expired_in=new_ss.expired_at - datetime.now(timezone.utc),
        message='Session Created.',
        status=True
    )


    




