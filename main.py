import uuid
from typing import List
from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

import chromadb

import app.models as models
import app.schemas as schemas
from app.database import engine, get_db

# 1. تهيئة تطبيق FastAPI
app = FastAPI(title="Smart AI Engine", version="0.1.0")


# 2. تهيئة ChromaDB client و Collection
chroma_client = chromadb.Client()
collection = chroma_client.get_or_create_collection(name="documents_embeddings")


# 3. حدث البدء لإنشاء الجداول تلقائياً عند التشغيل
@app.on_event("startup")
async def startup_event():
    async with engine.begin() as conn:
        await conn.run_sync(models.Base.metadata.create_all)


# ================================
# User Endpoints
# ================================

@app.post("/users/", response_model=schemas.UserResponse, status_code=status.HTTP_201_CREATED)
async def create_user(
    user: schemas.UserCreate, 
    db: AsyncSession = Depends(get_db)
):
    # التحقق من عدم تكرار البريد الإلكتروني
    result = await db.execute(select(models.User).where(models.User.email == user.email))
    existing_user = result.scalars().first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail="Email already registered"
        )

    db_user = models.User(
        username=user.username,
        email=user.email,
        password=user.password  # يُفضل عمل hashing للكلمة في البيئة الإنتاجية
    )
    db.add(db_user)
    await db.commit()
    await db.refresh(db_user)
    return db_user


# ================================
# Document Endpoints
# ================================

@app.post("/users/{user_id}/documents/", response_model=schemas.DocumentResponse, status_code=status.HTTP_201_CREATED)
async def create_document(
    user_id: int, 
    document: schemas.DocumentCreate, 
    db: AsyncSession = Depends(get_db)
):
    # 1. التأكد من وجود المستخدم
    user = await db.get(models.User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    # 2. توليد UUID فريد للربط مع Vector Store
    vector_id = str(uuid.uuid4())

    # 3. إدراج النص والـ Embeddings في ChromaDB
    collection.add(
        documents=[document.content],
        ids=[vector_id],
        metadatas=[{"title": document.title, "user_id": user_id}]
    )

    # 4. إدراج السجل في داتابيز SQLite مع تمرير الـ vector_id
    db_document = models.Document(
        title=document.title,
        content=document.content,
        user_id=user_id,
        vector_id=vector_id  # هكذا يضمن وصول القيمة إلى قاعدة البيانات
    )

    db.add(db_document)
    await db.commit()
    await db.refresh(db_document)

    return db_document


@app.get("/users/{user_id}/documents/", response_model=List[schemas.DocumentResponse])
async def get_user_documents(
    user_id: int, 
    db: AsyncSession = Depends(get_db)
):
    # التأكد من وجود المستخدم
    user = await db.get(models.User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    # جلب كافة المستندات الخاصة بالمستخدم
    result = await db.execute(
        select(models.Document).where(models.Document.user_id == user_id)
    )
    documents = result.scalars().all()
    return documents