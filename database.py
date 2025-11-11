# Importujemy bibliotekę do obsługi baz danych w Pythonie
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Tutaj ustaw swoje dane logowania do PostgreSQL
DB_USER = "postgres"
DB_PASSWORD = "Szpinek2008!"
DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "todo_db"

# Tworzymy engine SQLAlchemy - łączy się z bazą PostgreSQL
SQLALCHEMY_DATABASE_URL = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
engine = create_engine(SQLALCHEMY_DATABASE_URL)

# SessionLocal pozwala na komunikację z bazą
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base do tworzenia modeli tabel
Base = declarative_base()
