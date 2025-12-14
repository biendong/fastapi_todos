# 📝 FastAPI To-Do Application

A role-based To-Do management system built with **FastAPI**, **SQLAlchemy**, **Alembic**, **PostgreSQL**, and **JWT authentication (HS256)**.

**Coder**: Hai Tran Dong (SD 4682)

---

## ✨ Features

- JWT Authentication (Login)
- Role-based access:
  - 👑 Admin: manage companies, users, and all tasks
  - 👤 Employee: view own tasks only
- Secure password hashing with bcrypt
- Alembic database migrations
- PostgreSQL database
- Swagger UI documentation

---

## 📁 Project Structure

```
root/
├─ app/
│  ├─ main.py
│  ├─ .env
│  ├─ alembic.ini
│  ├─ config/
│  │  └─ database.py
│  ├─ models/
│  │  ├─ user.py
│  │  ├─ company.py
│  │  └─ task.py
│  ├─ schemas/
│  ├─ routes/
│  │  ├─ auth.py
│  │  ├─ admin.py
│  │  ├─ employee.py
│  │  └─ task.py
│  ├─ services/
│  ├─ security/
│  │  └─ jwt.py
│  ├─ utils/
│  │  └─ password.py
│  └─ alembic/
│     └─ versions/
├─ requirements.txt
└─ README.md
```

---

## ⚙️ Requirements

- Python 3.10+
- PostgreSQL 14+
- Virtualenv (recommended)

---

## 📦 Install Dependencies

```bash
python -m venv venv
source venv/bin/activate   # Linux / macOS
venv\Scripts\activate    # Windows

pip install -r requirements.txt
```

---

## 🔐 Generate JWT SECRET KEY (HS256)

HS256 uses **ONE shared secret** (no public/private keys).

### ✅ Recommended (cross-platform)

```bash
python - <<EOF
import secrets
print(secrets.token_urlsafe(64))
EOF
```

### ✅ OpenSSL (Linux / macOS / WSL)

```bash
openssl rand -base64 64
```

⚠️ The generated value is your **SECRET_KEY**.

---

## 🧾 Environment Variables

Create `app/.env`:

```env
DATABASE_URL=postgresql+psycopg2://todo-dev:password@localhost:5432/tododb

SECRET_KEY=your_generated_secret_here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
```

---

## 🗄 Database & Migrations

### Run migrations

```bash
alembic upgrade head
```

---

## 👑 Default Admin User (if seeded)

```
username: admin
password: admin123!
```

⚠️ Change immediately in production.

---

## 🚀 Run the Application

```bash
uvicorn app.main:app --reload --log-level debug --access-log
```
Or
```bash
python -m uvicorn app.main:app --reload --log-level debug --access-log
```

Application URL:
```
http://127.0.0.1:8000
```

---

## 📘 API Documentation

- Swagger UI → http://127.0.0.1:8000/docs
- OpenAPI JSON → http://127.0.0.1:8000/openapi.json

---

## 🔑 Authentication

1. Login via `/auth/login`
2. Receive JWT token
3. Send token with requests:

```
Authorization: Bearer <token>
```

---

## 🧑‍💼 Roles

### Admin
- View all companies
- View all tasks
- Create / delete tasks

### Employee
- View only own tasks

---

## 🛠 Useful Alembic Commands

```bash
alembic revision --autogenerate -m "message"
alembic upgrade head
alembic downgrade -1
```

---

## 🔒 Security Notes

- Passwords hashed with bcrypt
- JWT signed using HS256
- Tokens expire automatically

Recommended versions:
```
passlib==1.7.4
bcrypt==4.0.1
```

---

## 📌 Production Recommendations

- Use HTTPS
- Store secrets securely
- Add refresh tokens
- Run with Gunicorn + Uvicorn workers

---

## 📄 License

MIT License
