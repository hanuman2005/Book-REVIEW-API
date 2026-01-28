from sqlmodel import SQLModel,Field,Column
import sqlalchemy.dialects.postgresql as pg
from datetime import datetime,date
import uuid

class Book(SQLModel, table=True):
    __tablename__ = "books"

    uid: uuid.UUID = Field(
        sa_column=Column(
            pg.UUID,              # PostgreSQL native UUID type
            primary_key=True,     # This is the primary key
            nullable=False,       # Cannot be NULL
            default=uuid.uuid4    # Auto-generate UUID if not provided
        )
    )
    
    title: str
    author: str
    publisher: str
    published_date: date
    page_count: int
    language: str
    created_at: datetime = Field(sa_column=Column(pg.TIMESTAMP(timezone=True), default=datetime.now))
    updated_at: datetime = Field(sa_column=Column(pg.TIMESTAMP(timezone=True), default=datetime.now))

    def __repr__(self): #__repr__ defines how the object prints in console/logs (helpful for debugging).
        return f"<Book{self.title}>"