from fastapi import FastAPI
# ✅ Явные импорты роутеров с алиасами
from routers.student import router as student_router
from routers.auth import router as auth_router
# ✅ Импорт моделей
from database.engine import engine, Base
from models import user, student

# Создаём таблицы
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Student CRUD API with Authentication",
    description="ДЗ 5: Сервис аутентификации",
    version="1.0.0"
)

# ✅ Подключаем роутеры через алиасы
app.include_router(auth_router)
app.include_router(student_router)

@app.get("/")
def root():
    return {
        "message": "Welcome to Student CRUD API with Auth",
        "docs": "/docs",
        "auth_endpoints": [
            "POST /auth/register - Регистрация",
            "POST /auth/login - Вход",
            "POST /auth/logout - Выход",
            "GET /auth/me - Информация о пользователе"
        ]
    }

@app.get("/health")
def health_check():
    return {"status": "ok"}