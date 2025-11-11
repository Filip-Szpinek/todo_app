from sqlalchemy import Column, Integer, String
from database import Base

# Tworzymy tabelę "tasks" w PostgreSQL
class Task(Base):
    __tablename__ = "tasks"  # nazwa tabeli w bazie
    id = Column(Integer, primary_key=True, index=True)  # ID zadania
    title = Column(String, index=True)                 # tytuł zadania
