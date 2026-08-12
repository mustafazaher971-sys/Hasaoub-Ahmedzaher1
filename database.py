from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase

# مسار الاتصال بقاعدة البيانات (هنستخدم SQLite مؤقتاً وسهل جداً تتغير لـ PostgreSQL)
DATABASE_URL = "sqlite+aiosqlite:///./smart_engine.db"

# إنشاء محرك الاتصال (Engine) بالوضع الـ Async
engine = create_async_engine(DATABASE_URL, echo=True)

# إنشاء الـ SessionMaker لإدارة الجلسات مع قاعدة البيانات
AsyncSessionLocal = async_sessionmaker(
    bind=engine, 
    class_=AsyncSession, 
    expire_on_commit=False
)

# الكلاس الرئيسي اللي هترث منه كل الجداول (Base Model)
class Base(DeclarativeBase):
    pass

# Dependency للحصول على جلسة قاعدة البيانات داخل الـ Endpoints
async def get_db():
    async with AsyncSessionLocal() as session:
        yield session