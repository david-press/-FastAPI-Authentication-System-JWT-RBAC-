from fastapi.security import OAuth2PasswordBearer

Oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")