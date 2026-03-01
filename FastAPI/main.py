from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# Modèle Pydantic
class Item(BaseModel):
    text: str
    is_done: bool = False

# Stockage en mémoire
items = []

# Endpoint racine
@app.get("/")
def root():
    return {"message": "Hello World"}

# Créer un item
@app.post("/items")
def create_item(item: Item):
    items.append(item)
    return item

# Récupérer un item par ID
@app.get("/items/{item_id}")
def get_item(item_id: int):
    if 0 <= item_id < len(items):
        return items[item_id]
    else:
        raise HTTPException(status_code=404, detail="Item not found")

# Lister les items avec un paramètre limit (query param)
@app.get("/items")
def list_items(limit: int = 10):
    return items[:limit]

from pydantic import BaseModel

app = FastAPI()

# Modèle Pydantic
class Item(BaseModel):
    text: str
    is_done: bool = False

# Stockage en mémoire
items = []

# Endpoint racine
@app.get("/")
def root():
    return {"message": "Hello World"}

# Créer un item
@app.post("/items")
def create_item(item: Item):
    items.append(item)
    return item

# Récupérer un item par ID
@app.get("/items/{item_id}")
def get_item(item_id: int):
    if 0 <= item_id < len(items):
        return items[item_id]
    else:
        raise HTTPException(status_code=404, detail="Item not found")

# Lister les items avec un paramètre limit (query param)
@app.get("/items")
def list_items(limit: int = 10):
    return items[:limit]