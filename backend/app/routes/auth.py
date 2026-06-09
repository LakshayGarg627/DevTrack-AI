from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.user import (UserCreate,UserResponse,UserLogin)
from app.models.user import User
from app.utils.hashing import (hash_password,verify_password)
from app.utils.jwt import create_access_token
from fastapi.security import OAuth2PasswordBearer
from app.utils.jwt import verify_token


# Creating the router object
router=APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

oauth2_scheme=OAuth2PasswordBearer(
    tokenUrl="/auth/login"
)

@router.post("/register",response_model=UserResponse)
def register(
    user:UserCreate,
    db:Session=Depends(get_db)  # The meaning of this line is FastAPI, please call get_db(), give me a PostgreSQL database session, and automatically close it after the request finishes.
):
    existing_user=(db.query(User).filter(User.email==user.email).first())

    if(existing_user):
        raise HTTPException(
            status_code=400,
            detail="Email Already registered"
        )
    hashed_password=hash_password(user.password)
    new_user=User(
        name=user.name,
        email=user.email,
        password=hashed_password
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.post("/login")
def login(
    user:UserLogin,
    db:Session=Depends(get_db)
):
    # Finding user by email
    db_user=(db.query(User).filter(User.email==user.email).first())

    if not db_user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    if not verify_password(
        user.password,db_user.password
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid Password"
        )
    
    access_token=create_access_token(
        {
            "sub":db_user.email
        }
    )
    return {
        "access_token":access_token,
        # Token type is the type of token  that should be sent in authorization header.
        "token_type":"bearer"
    }

def get_current_user(
        db:Session=Depends(get_db)
):
    user=db.query(User).first()
    return user

@router.get("/me",response_model=UserResponse)
def get_me(
    current_user:User=Depends(get_current_user)
):
    return current_user
    
