# 🔄 FastAPI for Node.js Developers

A quick reference guide for developers transitioning from Node.js/Express to FastAPI.

---

## 🆚 Quick Comparison

| Concept         | Node.js/Express          | FastAPI/Python        |
| --------------- | ------------------------ | --------------------- |
| Runtime         | Node.js                  | Python + Uvicorn      |
| Package Manager | npm/yarn                 | pip                   |
| Package File    | package.json             | requirements.txt      |
| Framework       | Express.js               | FastAPI               |
| ORM             | Prisma/Sequelize/TypeORM | SQLAlchemy/SQLModel   |
| Validation      | Joi/Zod/Yup              | Pydantic (built-in)   |
| Environment     | dotenv                   | pydantic-settings     |
| Type System     | TypeScript               | Type Hints (built-in) |
| Async           | Promises, async/await    | async/await           |
| Hot Reload      | nodemon                  | uvicorn --reload      |

---

## 📁 Project Structure Comparison

### Express.js Structure

```
my-app/
├── node_modules/
├── src/
│   ├── routes/
│   │   └── books.js
│   ├── controllers/
│   │   └── bookController.js
│   ├── models/
│   │   └── Book.js
│   ├── middleware/
│   └── app.js
├── package.json
└── .env
```

### FastAPI Structure

```
my-app/
├── venv/                    # Like node_modules
├── src/
│   ├── books/
│   │   ├── routes.py        # Routes + Controller combined
│   │   ├── service.py       # Business logic (like controller)
│   │   ├── models.py        # Database model
│   │   └── schemas.py       # Validation (like Joi/Zod)
│   ├── db/
│   │   └── main.py          # Database connection
│   ├── config.py            # Environment config
│   └── __init__.py          # App entry (like app.js)
├── requirements.txt         # Like package.json
└── .env
```

---

## 🚀 Running the App

### Express

```bash
# Install dependencies
npm install

# Run with hot reload
npm run dev  # or: nodemon src/app.js
```

### FastAPI

```bash
# Create virtual environment
python -m venv venv

# Activate it
.\venv\Scripts\Activate.ps1  # Windows
source venv/bin/activate      # Linux/Mac

# Install dependencies
pip install -r requirements.txt

# Run with hot reload
uvicorn src:app --reload
```

---

## 📝 Code Comparisons

### 1. Basic App Setup

**Express:**

```javascript
const express = require("express");
const app = express();

app.use(express.json());

app.listen(3000, () => {
  console.log("Server running on port 3000");
});
```

**FastAPI:**

```python
from fastapi import FastAPI

app = FastAPI()

# Run with: uvicorn main:app --reload
# Server runs on port 8000 by default
```

---

### 2. Routes (GET, POST, PUT, DELETE)

**Express:**

```javascript
// GET all
app.get("/books", async (req, res) => {
  const books = await Book.findAll();
  res.json(books);
});

// GET one
app.get("/books/:id", async (req, res) => {
  const book = await Book.findById(req.params.id);
  if (!book) {
    return res.status(404).json({ message: "Not found" });
  }
  res.json(book);
});

// POST
app.post("/books", async (req, res) => {
  const book = await Book.create(req.body);
  res.status(201).json(book);
});

// PUT
app.put("/books/:id", async (req, res) => {
  const book = await Book.findByIdAndUpdate(req.params.id, req.body);
  res.json(book);
});

// DELETE
app.delete("/books/:id", async (req, res) => {
  await Book.findByIdAndDelete(req.params.id);
  res.status(204).send();
});
```

**FastAPI:**

```python
from fastapi import FastAPI, HTTPException, status

app = FastAPI()

# GET all
@app.get("/books")
async def get_all_books():
    books = await get_books_from_db()
    return books

# GET one
@app.get("/books/{book_id}")
async def get_book(book_id: str):
    book = await get_book_from_db(book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Not found")
    return book

# POST
@app.post("/books", status_code=status.HTTP_201_CREATED)
async def create_book(book_data: BookCreate):
    book = await create_book_in_db(book_data)
    return book

# PUT
@app.put("/books/{book_id}")
async def update_book(book_id: str, book_data: BookUpdate):
    book = await update_book_in_db(book_id, book_data)
    return book

# DELETE
@app.delete("/books/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(book_id: str):
    await delete_book_from_db(book_id)
    return None
```

---

### 3. Path & Query Parameters

**Express:**

```javascript
// Path params: /books/123
app.get("/books/:id", (req, res) => {
  const id = req.params.id;
});

// Query params: /books?page=1&limit=10
app.get("/books", (req, res) => {
  const page = req.query.page || 1;
  const limit = req.query.limit || 10;
});
```

**FastAPI:**

```python
# Path params: /books/123
@app.get("/books/{book_id}")
async def get_book(book_id: str):  # Automatically extracted
    pass

# Query params: /books?page=1&limit=10
@app.get("/books")
async def get_books(page: int = 1, limit: int = 10):  # Auto extracted with defaults
    pass
```

---

### 4. Request Body Validation

**Express + Joi:**

```javascript
const Joi = require("joi");

const bookSchema = Joi.object({
  title: Joi.string().required(),
  author: Joi.string().required(),
  pages: Joi.number().integer().required(),
});

app.post("/books", async (req, res) => {
  const { error, value } = bookSchema.validate(req.body);
  if (error) {
    return res.status(400).json({ error: error.details });
  }
  // use validated value
});
```

**FastAPI + Pydantic (Built-in!):**

```python
from pydantic import BaseModel

class BookCreate(BaseModel):
    title: str
    author: str
    pages: int

@app.post("/books")
async def create_book(book_data: BookCreate):  # Auto-validated!
    # book_data is already validated
    # Returns 422 automatically if validation fails
    pass
```

---

### 5. Router / Controller Organization

**Express:**

```javascript
// routes/books.js
const express = require("express");
const router = express.Router();

router.get("/", getAllBooks);
router.post("/", createBook);
router.get("/:id", getBook);

module.exports = router;

// app.js
const bookRoutes = require("./routes/books");
app.use("/api/v1/books", bookRoutes);
```

**FastAPI:**

```python
# books/routes.py
from fastapi import APIRouter

book_router = APIRouter()

@book_router.get("/")
async def get_all_books():
    pass

@book_router.post("/")
async def create_book():
    pass

# __init__.py (main app)
from fastapi import FastAPI
from books.routes import book_router

app = FastAPI()
app.include_router(book_router, prefix="/api/v1/books", tags=["books"])
```

---

### 6. Middleware

**Express:**

```javascript
// Global middleware
app.use((req, res, next) => {
  console.log(`${req.method} ${req.path}`);
  next();
});

// Route-specific middleware
app.get("/protected", authMiddleware, (req, res) => {
  res.json({ message: "Protected route" });
});
```

**FastAPI:**

```python
from fastapi import Request, Depends

# Global middleware
@app.middleware("http")
async def log_requests(request: Request, call_next):
    print(f"{request.method} {request.url.path}")
    response = await call_next(request)
    return response

# Route-specific (using Depends)
async def auth_middleware(request: Request):
    token = request.headers.get("Authorization")
    if not token:
        raise HTTPException(status_code=401, detail="Unauthorized")
    return token

@app.get("/protected")
async def protected_route(token: str = Depends(auth_middleware)):
    return {"message": "Protected route"}
```

---

### 7. Database Connection

**Express + Prisma:**

```javascript
// prisma/schema.prisma
model Book {
    id    String @id @default(uuid())
    title String
}

// db.js
const { PrismaClient } = require('@prisma/client');
const prisma = new PrismaClient();

module.exports = prisma;
```

**FastAPI + SQLModel:**

```python
# models.py
from sqlmodel import SQLModel, Field
import uuid

class Book(SQLModel, table=True):
    uid: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    title: str

# db/main.py
from sqlmodel import create_engine
from sqlalchemy.ext.asyncio import AsyncEngine

engine = AsyncEngine(create_engine(DATABASE_URL))
```

---

### 8. Environment Variables

**Express + dotenv:**

```javascript
// npm install dotenv
require("dotenv").config();

const dbUrl = process.env.DATABASE_URL;
const port = process.env.PORT || 3000;
```

**FastAPI + pydantic-settings:**

```python
# pip install pydantic-settings
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str
    PORT: int = 8000

    class Config:
        env_file = ".env"

config = Settings()
# config.DATABASE_URL, config.PORT
```

---

### 9. Error Handling

**Express:**

```javascript
// Throw error
app.get("/books/:id", async (req, res, next) => {
  try {
    const book = await Book.findById(req.params.id);
    if (!book) {
      const error = new Error("Not found");
      error.status = 404;
      throw error;
    }
    res.json(book);
  } catch (error) {
    next(error);
  }
});

// Global error handler
app.use((error, req, res, next) => {
  res.status(error.status || 500).json({
    message: error.message,
  });
});
```

**FastAPI:**

```python
from fastapi import HTTPException

@app.get("/books/{book_id}")
async def get_book(book_id: str):
    book = await get_book_from_db(book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Not found")
    return book

# Global exception handler
@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    return JSONResponse(
        status_code=500,
        content={"message": str(exc)}
    )
```

---

### 10. Response Types

**Express:**

```javascript
// JSON response
res.json({ message: "Success" });

// Status code
res.status(201).json(data);

// No content
res.status(204).send();
```

**FastAPI:**

```python
# JSON response (automatic)
return {"message": "Success"}

# Status code (in decorator)
@app.post("/", status_code=201)
async def create():
    return data

# No content
@app.delete("/", status_code=204)
async def delete():
    return None
```

---

## 🔑 Key Differences to Remember

| Feature                  | Express                | FastAPI                    |
| ------------------------ | ---------------------- | -------------------------- |
| **Validation**           | Manual (Joi/Zod)       | Automatic (Pydantic)       |
| **Type Safety**          | Optional (TypeScript)  | Built-in (Type Hints)      |
| **API Docs**             | Manual (Swagger setup) | Automatic (/docs)          |
| **Async**                | Everything async       | Explicit async/await       |
| **Dependency Injection** | Manual                 | Built-in (Depends)         |
| **Response Model**       | Manual serialization   | Automatic (response_model) |

---

## 💡 FastAPI Advantages Over Express

1. **Auto API Docs** - Visit `/docs` for Swagger UI
2. **Built-in Validation** - Pydantic validates automatically
3. **Type Hints** - Better IDE support, fewer bugs
4. **Faster** - One of the fastest Python frameworks
5. **Less Boilerplate** - Cleaner code
6. **Dependency Injection** - Built-in and elegant

---

## 📚 Quick Reference

### Express to FastAPI Cheat Sheet

| Express           | FastAPI                              |
| ----------------- | ------------------------------------ |
| `require()`       | `from x import y`                    |
| `const`           | `variable: type`                     |
| `req.params.id`   | `book_id: str` (in function params)  |
| `req.query.page`  | `page: int = 1` (in function params) |
| `req.body`        | `data: Model` (Pydantic model)       |
| `res.json()`      | `return {}`                          |
| `res.status(201)` | `status_code=201` (decorator)        |
| `next(error)`     | `raise HTTPException()`              |
| `router.get()`    | `@router.get()`                      |
| `app.use()`       | `@app.middleware()` or `Depends()`   |
| `module.exports`  | Just import the file                 |
| `async/await`     | `async/await` (same!)                |

---

## 🚀 You're Ahead!

Since you already know Node.js:

- ✅ You understand async/await
- ✅ You know REST API concepts
- ✅ You've worked with databases
- ✅ You understand routing
- ✅ You know middleware patterns

**Just learn:**

- Python syntax (2-3 days)
- Pydantic for validation
- SQLModel/SQLAlchemy for ORM
- FastAPI-specific patterns

**You'll pick up FastAPI quickly! 🎉**
