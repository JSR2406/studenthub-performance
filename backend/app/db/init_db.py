from sqlalchemy.ext.asyncio import AsyncSession
from app.core.security import get_password_hash
from app.models.user import User
from app.core.config import settings
import logging

logger = logging.getLogger(__name__)

async def init_db(db: AsyncSession) -> None:
    """
    Initialize database with default admin user.
    """
    from sqlalchemy import select
    
    # Check if admin user exists
    result = await db.execute(select(User).filter(User.email == "admin@studenthub.com"))
    user = result.scalar_one_or_none()
    
    if not user:
        logger.info("Creating default admin user...")
        admin_user = User(
            email="admin@studenthub.com",
            hashed_password=get_password_hash("admin123"),
            is_active=True,
            is_superuser=True
        )
        db.add(admin_user)
        await db.commit()
        await db.refresh(admin_user)
        logger.info(f"Admin user created with email: admin@studenthub.com")
    else:
        logger.info("Admin user already exists")
