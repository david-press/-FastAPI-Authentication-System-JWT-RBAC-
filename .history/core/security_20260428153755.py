
from passlib.context import CryptContext # this handles hashing
from jose import jwt # creates JWT tokens
from datetime import datetime , timedelta


#password hashing
pwd_context = CryptContext(schemes= ["bcrypt"] , deprecated = "auto")
#print (pwd_context.hash("mysecretpassword")) # example of hashing a password

def hash_password(password : str):
    if len(password.encode("utf-8")) > 72:
        raise ValueError("password too long (max 72 bytes)")
    return pwd_context.hash(password)

#print(hash_password("dellider"))


def verify_password(plain , hashed):
    return pwd_context.verify(plain , hashed)

## JWT CONFIG
SECRET_KEY = "supersecret"
ALGORITHM = "HS256"
ACCESS_TOKEN_MINUTES = 30

#CREATE TOKEN
def create_access_token(data : dict):
    to_encode = data.copy()

    expire = datetime.now(datetime.astimezone.utc) + timedelta(minutes=30)

    to_encode.update({"exp" : expire})

    return jwt.encode(to_encode , SECRET_KEY , algorithm= ALGORITHM)