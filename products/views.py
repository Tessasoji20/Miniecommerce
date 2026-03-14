from django.shortcuts import render

from products.schemas import ProductCreate,OrderCreate
from products.models import SessionLocal,Product,Order

from fastapi import HTTPException




# Create your views here.
def add_product(product: ProductCreate):

    db = SessionLocal()
    new_product = Product(
        name=product.name,
        price=product.price,
        stock=product.stock
    )
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product
def get_products():
    db= SessionLocal()

    products = db.query(Product).all()

    return products

def create_order(order: OrderCreate):
    db = SessionLocal()

    product = db.query(Product).filter(Product.id == order.product_id).first()

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    if order.quantity > product.stock:
        raise HTTPException(status_code=400, detail="Not enough stock")

    total_price=product.price*order.quantity
    product.stock -= order.quantity

    new_order = Order(
        product_id=order.product_id,
        quantity=order.quantity,
        customer_name=order.customer_name,
        total_price=total_price
    )
    db.add(new_order)
    db.commit()
    db.refresh(new_order)

    return new_order

def get_orders():
    db = SessionLocal()
    orders = db.query(Order).all()
    return orders

def cancel_order(order_id: int):

    db = SessionLocal()

    order=db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")

    product = db.query(Product).filter(Product.id == order.product_id).first()
    product.stock += order.quantity

    db.delete(order)
    db.commit()

    return {'message': 'Order successfully canceled'}