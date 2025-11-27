from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy import text  # Для SQL-запросов
from . import models   # ← ЭТО ГЛАВНОЕ! Должна быть именно такая!

DATABASE_URL = "sqlite:///./court_cases.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},
    echo=True  # Включи для логов создания, потом выключи
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

# Импорт моделей (КЛЮЧЕВОЙ МОМЕНТ!)
from . import models


def init_db():
    # Создаём таблицы
    Base.metadata.create_all(bind=engine)

    # Заполняем тестовыми данными SQL-запросами (как в лекции)
    with SessionLocal() as db:
        # Вставка адвокатов
        db.execute(text(
            "INSERT INTO advocates (name, license_number, specialization) VALUES ('Иван Иванов', '123', 'Уголовное право')"))
        db.execute(text(
            "INSERT INTO advocates (name, license_number, specialization) VALUES ('Мария Петрова', '456', 'Гражданское право')"))

        # Вставка дел
        db.execute(text(
            "INSERT INTO cases (case_number, title, status, description, date_opened) VALUES ('A-001', 'Дело 1', 'Открыто', 'Описание 1', '2025-01-01')"))
        db.execute(text(
            "INSERT INTO cases (case_number, title, status, description, date_opened) VALUES ('A-002', 'Дело 2', 'Закрыто', 'Описание 2', '2025-02-01')"))

        # Вставка связей
        db.execute(text("INSERT INTO case_advocates (case_id, advocate_id, role) VALUES (1, 1, 'Защитник')"))
        db.execute(text("INSERT INTO case_advocates (case_id, advocate_id, role) VALUES (2, 2, 'Прокурор')"))

        db.commit()
    print("База данных инициализирована и заполнена!")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()