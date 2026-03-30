from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

app = FastAPI(title="Sample API", version="1.1.0")

class Item(BaseModel):
    name: str
    price: float
    description: Optional[str] = None

items_db: dict[int, Item] = {}

@app.get("/")
def root():
    return {"message": "Welcome to the FastAPI sample app"}

@app.get("/items")
def get_items():
    return items_db

@app.get("/items/{item_id}")
def get_item(item_id: int):
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    return items_db[item_id]

@app.post("/items/{item_id}")
def create_item(item_id: int, item: Item):
    if item_id in items_db:
        raise HTTPException(status_code=400, detail="Item already exists")
    items_db[item_id] = item
    return {"message": "Item created", "item": item}

@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    del items_db[item_id]
    return {"message": "Item deleted"}

@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item):
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    items_db[item_id] = item
    return {"message": "Item updated", "item": item}

@app.get("/items/search/")
def search_items(min_price: float = 0, max_price: float = float("inf")):
    results = {
        item_id: item for item_id, item in items_db.items()
        if min_price <= item.price <= max_price
    }
    return {"count": len(results), "items": results}
