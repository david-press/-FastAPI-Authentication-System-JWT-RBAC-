from fastapi.security import HTTPBearer

Oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")