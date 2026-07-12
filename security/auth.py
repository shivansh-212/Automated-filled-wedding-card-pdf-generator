from pwdlib import PasswordHash
from jose import jwt
from datetime import datetime, timedelta, timezone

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








    


