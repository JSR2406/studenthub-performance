from sqlalchemy.ext.asyncio import AsyncSession

async def init_db(db: AsyncSession) -> None:
    """No default accounts are created; provision administrators out of band."""
    return None
