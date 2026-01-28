from fastapi import HTTPException, status,APIRouter,Depends
from typing import List
from .schemas import Book, BookUpdateModel, BookCreateModel
from src.db.main import get_session
from sqlmodel.ext.asyncio.session import AsyncSession
from .service import BookService
from src.auth.dependencies import TokenBearer

book_router = APIRouter()
book_service = BookService()
access_token_bearer = TokenBearer()

@book_router.get("/",response_model=List[Book])
async def get_all_books(
    session: AsyncSession = Depends(get_session),
    user_details=Depends(access_token_bearer)):

    books = await book_service.get_all_books(session)
    return books

@book_router.post("/", status_code=status.HTTP_201_CREATED, response_model=Book)
async def create_a_book(book_data: BookCreateModel, session: AsyncSession = Depends(get_session),
                        user_details=Depends(access_token_bearer)):
    new_book=await book_service.create_book(book_data,session)
    
    return new_book

@book_router.get("/{book_uid}", response_model=Book)
async def get_a_book(book_uid: str, session: AsyncSession = Depends(get_session),
                     user_details=Depends(access_token_bearer)):
    book=await book_service.get_book(book_uid, session)
    
    if book:
        return book
    else:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found") 

@book_router.patch("/{book_uid}", response_model=Book)
async def updating_a_book(book_uid: str, 
                          update_data: BookUpdateModel,
                          session: AsyncSession = Depends(get_session),
                          user_details=Depends(access_token_bearer))->dict:
    
    updated_book=await book_service.update_book(book_uid, update_data, session)
    if updated_book:
        return updated_book
    else:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")

@book_router.delete("/{book_uid}",status_code=status.HTTP_204_NO_CONTENT)
async def delete_a_book(book_uid: str, session: AsyncSession = Depends(get_session),
                        user_details=Depends(access_token_bearer)):
    deleted = await book_service.delete_book(book_uid, session)
    if deleted is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    else:
        return None