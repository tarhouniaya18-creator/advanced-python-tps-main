from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import get_db, engine, Base
from models import Item

Base.metadata.create_all(bind=engine)
app = FastAPI()

@app.get("/items")
def get_items(db: Session = Depends(get_db)):
    return db.query(Item).all()

@app.post("/items")
def create_item(name: str, description: str, db: Session = Depends(get_db)):
    item = Item(name=name, description=description)
    db.add(item)
    db.commit()
    db.refresh(item)
    return item