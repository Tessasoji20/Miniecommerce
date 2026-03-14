from fastapi import FastAPI, HTTPException
from products.schemas import ProductCreate,OrderCreate
from products import views

# Create FastAPI instance
app = FastAPI()



@app.post("/products")
def add_product(product: ProductCreate):
    return views.add_product(product)

@app.get("/products")
def get_products():
    return views.get_products()

@app.post("/orders")
def create_order(order: OrderCreate):
    return views.create_order(order)

@app.get("/orders")
def get_orders():
    return views.get_orders()

@app.delete("/orders/{order_id}")
def cancel_order(order_id: int):
    return views.cancel_order(order_id)