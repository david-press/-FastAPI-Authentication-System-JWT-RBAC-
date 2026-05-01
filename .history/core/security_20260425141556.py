from passlib.context import CryptContext # this handles hashing
from jose import jwt # creates JWT tokens
from datetime import datetime , timedelta


# this is the secret key to encode and decode the JWT token
SECRET_KEY 