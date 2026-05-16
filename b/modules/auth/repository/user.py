# ----------------------- libraries -----------------------
from sqlalchemy.orm import Session


# ----------------------- files -----------------------


# types
from modules.auth.schema.db.user import (
    TypeAuthUserCreateIn,
    TypeAuthUserGetIn,
    TypeAuthUserGetOut,
    TypeAuthUserOut,
    TypeAuthUserVerifyIn
)

# models
from modules.auth.models.user import User

# utils: hash
from shared.utils.crypto import _password_hash, _verify_password_hash




# db: user ->

# get
def _get_user(db: Session, user: TypeAuthUserGetIn, instance: bool=False) -> User | TypeAuthUserOut:
    result_user = db.query(User).where(
        User.id == user.id if user.id else
        User.email == user.email if user.email else
        User.phone == user.phone if user.phone else
        User.username == user.username
    ).one_or_none()
    
    return result_user if instance else TypeAuthUserOut(
        user=TypeAuthUserGetOut.model_validate(result_user),
        password_verified=None,
        message='User Found',
        status=True
    ) if result_user else TypeAuthUserOut(
        user=None,
        password_verified=None,
        message='User Not Found',
        status=False
    )


# create
def _add_user(db: Session, user: TypeAuthUserCreateIn):
    new_user = User(
        email=user.email,
        country_code=user.country_code,
        phone=user.phone,
        username=user.username,
        
        password_hash=_password_hash(password=user.password_hash),
        
        status=user.status,
        role=user.role,
        
        email_verified=user.email_verified,
        phone_verified=user.phone_verified
    )
    
    db.add(new_user)
    
    db.commit()
    db.refresh(new_user)
    
    return TypeAuthUserOut(
        user=TypeAuthUserGetOut.model_validate(new_user),
        password_verified=True,
        message='New User Created.',
        status=True
    )


# verify
def _verify_user(db: Session, user: TypeAuthUserVerifyIn):
    # get the user
    result_user = _get_user(db=db, user=TypeAuthUserGetIn.model_validate(user))
    
    if result_user:
        ''' if valid user '''
        
        matched_password = _verify_password_hash(password=user.password, hashed=result_user.password_hash)
        
        if matched_password: # if password matched
            return TypeAuthUserOut(
                user=result_user,
                password_verified=True,
                message='Password Verified.',
                status=True
            )
            
        else:
            return TypeAuthUserOut(
                user=result_user,
                password_verified=False,
                message='Incorrect Password.',
                status=True
            )

    else:
        return TypeAuthUserOut(
                user=result_user,
                password_verified=False,
                message='No User Found.',
                status=False
            )
        
    
