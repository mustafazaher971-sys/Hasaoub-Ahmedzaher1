from datetime import datetime
from typing import List, Optional
from sqlalchemy import String, Text, ForeignKey, DateTime, func, Index
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    username: Mapped[str] = mapped_column(String(50), unique=True, index=True, nullable=False)
    email: Mapped[str] = mapped_column(String(120), unique=True, index=True, nullable=False)
    hashed_password: Mapped[str] = mapped_column(String(255), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    # العلاقة: المستخدم الواحد يمكنه رفع عدة مستندات (One-to-Many)
    documents: Mapped[List["Document"]] = relationship(
        back_populates="owner", 
        cascade="all, delete-orphan"
    )

    def __repr__(self) -> str:
        return f"<User(id={self.id}, username='{self.username}')>"


class Document(Base):
    __tablename__ = "documents"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    
    # حقل سنخزن فيه المعرف الخارجي في الـ Vector DB لاحقاً عند ربط ChromaDB
    vector_id: Mapped[Optional[str]] = mapped_column(String(100), index=True, nullable=True)
    
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    # العلاقة العكسية مع جدول المستخدمين
    owner: Mapped["User"] = relationship(back_populates="documents")

    # إضافة Index مشترك للبحث السريع برقم المستخدم والتاريخ
    __table_args__ = (
        Index("idx_user_document", "user_id", "created_at"),
    )

    def __repr__(self) -> str:
        return f"<Document(id={self.id}, title='{self.title}')>"