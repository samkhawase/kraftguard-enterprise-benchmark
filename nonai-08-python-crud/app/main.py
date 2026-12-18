"""nonai-08-python-crud: small inventory CRUD service."""
from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session, sessionmaker

from app.models import Base, Item

engine = create_engine("sqlite:///./inventory.db", echo=False)
SessionLocal = sessionmaker(bind=engine, autoflush=False)


@asynccontextmanager
async def lifespan(_: FastAPI):
    Base.metadata.create_all(engine)
    yield


app = FastAPI(title="nonai-08-python-crud", lifespan=lifespan)


def get_session():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/items", response_model=None)
def create_item(name: str, quantity: int = 1, db: Session = Depends(get_session)):
    item = Item(name=name, quantity=quantity)
    db.add(item)
    db.commit()
    db.refresh(item)
    return {"id": item.id, "name": item.name, "quantity": item.quantity}


@app.get("/items")
def list_items(db: Session = Depends(get_session)):
    rows = db.execute(select(Item)).scalars().all()
    return [{"id": r.id, "name": r.name, "quantity": r.quantity} for r in rows]


@app.delete("/items/{item_id}")
def delete_item(item_id: int, db: Session = Depends(get_session)):
    row = db.get(Item, item_id)
    if row is None:
        raise HTTPException(status_code=404, detail="not found")
    db.delete(row)
    db.commit()
    return {"deleted": item_id}
