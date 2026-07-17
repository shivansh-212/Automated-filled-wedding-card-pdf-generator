from pwdlib import PasswordHash
from jose import jwt
from datetime import datetime, timedelta, timezone
from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends as depends

hasher = PasswordHash.recommended()


def hash_password(password: str) -> str:
    return hasher.hash(password)



def Verify_password(password: str,user_password:str) -> bool:
    return hasher.verify(password,user_password)


# security jwt written there
secret_key = "OUR SECRET KEY"
ALGO = "HS256"
access_time = 30 


def create_access_token(data : dict):
       #data should be copied in order to change the data without iterference with user_data
    to_encode = data.copy()

    current_time = datetime.now(timezone.utc)
    expiry_time = current_time + timedelta(minutes=access_time)

    to_encode.update({"exp": expiry_time})

    encode_jwt = jwt.encode(to_encode, secret_key, algorithm=ALGO)

    return encode_jwt

def Oauth2_schema():
    return OAuth2PasswordBearer(tokenUrl="register/login")

def get_current_user(token: str = depends(Oauth2_schema)):
    try:
        payload = jwt.decode(token, secret_key, algorithms=[ALGO])
        username = payload.get("sub")
        if username is None:
            raise Exception("Invalid token")
        return username
    except Exception as e:
        raise Exception("Invalid token") from e
    







    


