from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import jwt, JWTError
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.core import security
from app.core.config import settings
from app.db.session import get_db
from app.models.user import User

reusable_oauth2 = OAuth2PasswordBearer(tokenUrl=f"{settings.API_V1_STR}/login/access-token")

def unauthorized():
    return HTTPException(status_code=401, detail="Could not validate credentials", headers={"WWW-Authenticate": "Bearer"})

async def get_current_user(db: AsyncSession = Depends(get_db), token: str = Depends(reusable_oauth2)) -> User:
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[security.ALGORITHM],
                             options={"require_exp": True, "require_sub": True})
        sub = payload["sub"]
        if not isinstance(sub, str) or not sub.isdecimal() or len(sub) > 10 or not 0 < int(sub) <= 2147483647:
            raise ValueError("Invalid subject")
    except (JWTError, ValueError, KeyError, TypeError):
        raise unauthorized()
    user = (await db.execute(select(User).where(User.id == int(sub)))).scalar_one_or_none()
    if user is None:
        raise unauthorized()
    if not user.is_active:
        raise HTTPException(status_code=403, detail="Account inactive")
    return user

async def get_current_active_user(user: User = Depends(get_current_user)) -> User:
    return user
