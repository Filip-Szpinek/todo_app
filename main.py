from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from database import SessionLocal, engine
from models import Base, Task

# Tworzymy wszystkie tabele w bazie (jeśli nie istnieją)
Base.metadata.create_all(bind=engine)

# Inicjalizacja FastAPI
app = FastAPI()

# Szablony HTML w folderze templates
templates = Jinja2Templates(directory="templates")

# Funkcja pomocnicza do pobrania sesji z bazą danych
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Strona główna - lista zadań
@app.get("/", response_class=HTMLResponse)
def read_tasks(request: Request):
    db = next(get_db())            # Pobieramy połączenie z bazą
    tasks = db.query(Task).all()   # Pobieramy wszystkie zadania
    return templates.TemplateResponse("index.html", {"request": request, "tasks": tasks})

# Endpoint do dodawania nowego zadania
from fastapi.responses import RedirectResponse

@app.post("/add")
def add_task(title: str = Form(...)):
    db = next(get_db())
    task = Task(title=title)
    db.add(task)
    db.commit()
    # Po dodaniu przekierowujemy na stronę główną
    return RedirectResponse(url="/", status_code=303)

@app.post("/delete/{task_id}")
def delete_task(task_id: int):
    db = next(get_db())
    task = db.query(Task).filter(Task.id == task_id).first()
    if task:
        db.delete(task)
        db.commit()
    return RedirectResponse(url="/", status_code=303)

#wysyla dane do edit
@app.get("/edit/{task_id}", response_class=HTMLResponse)
def edit_form(request: Request, task_id: int):
    db = next(get_db())
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task:
        return RedirectResponse(url="/", status_code=303)
    return templates.TemplateResponse("edit.html", {"request": request, "task": task})

#nadpisuje dane w edit
@app.post("/edit/{task_id}")
def edit_task(task_id: int, title: str = Form(...)):
    db = next(get_db())
    task = db.query(Task).filter(Task.id == task_id).first()
    if task:
        task.title = title
        db.commit()
    return RedirectResponse(url="/", status_code=303)
