from fastapi import APIRouter, status, HTTPException, Depends
from backend.database.init_db import init_db
from contextlib import asynccontextmanager
from backend.database.database import get_session
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession
from backend.app.schemas import UserRegister , UserLogin
from backend.app.auth.hash import create_hash , verify_hash
from fastapi.security import OAuth2PasswordBearer , OAuth2PasswordRequestForm
from backend.app.auth.jwt import create_access_token
from backend.app.auth.dependencies import get_current_user
user = APIRouter(
    prefix="/users",
    tags = ["user"]
)
Oauth2_schema = OAuth2PasswordBearer(tokenUrl="/users/login")

@user.post(
    "/register",
    status_code=status.HTTP_201_CREATED,
)
async def user_register(
    payload: UserRegister,
    session: AsyncSession = Depends(get_session),
):
    try:
        # checking if user email exists in database
        query = text("""SELECT * FROM USERS WHERE email = :email""")
        result = await session.execute(query, {"email": payload.email,})
        check_user = result.mappings().first()
        if check_user is None:
            query = text("""Insert into users (first_name,last_name,email,password) 
                         values (:firstname , :lastname ,:email ,:password)""")
            await session.execute(
                query,
                {
                    "firstname": payload.first_name,
                    "lastname": payload.last_name,
                    "email": payload.email,
                    "password": create_hash(payload.password),
                },
            )
            await session.commit()

            return {"status": "User has been created Successfully"}
        else:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="User with this email already exists",
            )
    except Exception:
        raise
    
    except:
        await session.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to create user try again!",
        )


@user.post("/login",status_code = status.HTTP_202_ACCEPTED)
async def login(payload :OAuth2PasswordRequestForm = Depends() , session : AsyncSession=Depends(get_session)):
    
    try:
        query = text("""select * from users 
                     where email = :email""")
        result = await session.execute(query,{"email":payload.username}) # here username is email 
        check_user = result.mappings().first()
        if check_user is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                                detail="user with this email does not exist login is required")
        check_password = verify_hash(payload.password,check_user["password"])
        if check_password is False:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)
        token = create_access_token({
            "sub" : str(check_user["user_id"])
        })
        return {
            "access_token" : token,
            "token_type" : "bearer"
        }

    except HTTPException:
        raise 

    except Exception:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST)
    

@user.get("/about")
async def about(user = Depends(get_current_user)):
    return {"message":user}