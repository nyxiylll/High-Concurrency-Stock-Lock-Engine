from jose import jwt , JWTError 
from datetime import datetime , timedelta , timezone
from config.settings import settings

SECRET_KEY = settings.SECRET_KEY
ALGORITHM = settings.ALGORITHM
ACCESS_TOKEN_EXPIRE_MINUTES = settings.ACCESS_TOKEN_EXPIRE_MINUTES

def create_access_token(data : dict):
    payload = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)

    payload["exp"] = expire
    return jwt.encode(payload,
                    SECRET_KEY,
                    ALGORITHM)
    

def decode_token(token : str):
    return jwt.decode(token,
                      SECRET_KEY,
                      algorithms=[ALGORITHM])


def verfiy_token(token : str):
    try :
        payload = decode_token(token)
        return payload
    except JWTError:
        return None
    
