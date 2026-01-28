# 📚 Bookly - Book Review REST API

A REST API for a book review web service built with **FastAPI** and **PostgreSQL**.

---

## 🚀 Features

- ✅ RESTful API with FastAPI
- ✅ PostgreSQL database with async support
- ✅ SQLModel ORM (SQLAlchemy + Pydantic)
- ✅ Environment configuration with pydantic-settings
- ✅ Auto-generated API documentation (Swagger UI)
- ✅ Modular project structure
- ✅ UUID primary keys
- ✅ Automatic table creation on startup

---

## 🏗️ Project Structure

```
bookly/
├── .env                    # Environment variables (DATABASE_URL)
├── .gitignore              # Git ignore rules
├── requirements.txt        # Python dependencies
├── venv/                   # Virtual environment
└── src/                    # Source code
    ├── __init__.py         # FastAPI app + lifespan events
    ├── config.py           # Environment configuration
    ├── db/
    │   ├── __init__.py
    │   └── main.py         # Database engine + initialization
    └── books/
        ├── __init__.py
        ├── book_data.py    # In-memory mock data
        ├── models.py       # SQLModel database models
        ├── schemas.py      # Pydantic validation schemas
        ├── routes.py       # API endpoints
        └── server.py       # Service layer (TODO)
```

---

## 🌐 API Endpoints

| Method | Endpoint                  | Description       |
| ------ | ------------------------- | ----------------- |
| GET    | `/api/v1/books/`          | Get all books     |
| POST   | `/api/v1/books/`          | Create a new book |
| GET    | `/api/v1/books/{book_id}` | Get a book by ID  |
| PUT    | `/api/v1/books/{book_id}` | Update a book     |
| DELETE | `/api/v1/books/{book_id}` | Delete a book     |

---

## 🗄️ Database Schema

### Books Table

| Column           | Type      | Description                  |
| ---------------- | --------- | ---------------------------- |
| `uid`            | UUID      | Primary key (auto-generated) |
| `title`          | VARCHAR   | Book title                   |
| `author`         | VARCHAR   | Author name                  |
| `publisher`      | VARCHAR   | Publisher name               |
| `published_date` | VARCHAR   | Publication date             |
| `page_count`     | INTEGER   | Number of pages              |
| `language`       | VARCHAR   | Book language                |
| `created_at`     | TIMESTAMP | Record creation time         |
| `updated_at`     | TIMESTAMP | Record update time           |

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone <repository-url>
cd bookly
```

### 2. Create virtual environment

```bash
python -m venv venv
```

### 3. Activate virtual environment

```powershell
# Windows PowerShell
.\venv\Scripts\Activate.ps1

# Windows CMD
.\venv\Scripts\activate.bat

# Linux/Mac
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment

Create a `.env` file in the root directory:

```env
DATABASE_URL=postgresql+asyncpg://username:password@host:port/database
```

### 6. Run the server

```bash
uvicorn src:app --reload
```

---

## 📖 API Documentation

Once the server is running, visit:

- **Swagger UI**: http://127.0.0.1:8000/docs
- **ReDoc**: http://127.0.0.1:8000/redoc

---

## 🛠️ Tech Stack

| Technology            | Purpose                     |
| --------------------- | --------------------------- |
| **FastAPI**           | Web framework               |
| **Uvicorn**           | ASGI server                 |
| **SQLModel**          | ORM (SQLAlchemy + Pydantic) |
| **PostgreSQL**        | Database                    |
| **asyncpg**           | Async PostgreSQL driver     |
| **Pydantic**          | Data validation             |
| **pydantic-settings** | Environment configuration   |

---

## 📝 TODO

- [ ] Implement database CRUD service layer
- [ ] Connect routes to real database (replace mock data)
- [ ] Add dependency injection for database sessions
- [ ] User authentication (JWT)
- [ ] Book reviews feature
- [ ] Pagination for list endpoints
- [ ] Search and filtering

---

## 📄 License

MIT License
