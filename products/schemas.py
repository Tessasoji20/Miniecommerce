from pydantic import BaseModel,Field

class ProductCreate(BaseModel):
    name: str
    price: float = Field(gt=0)
    stock: int = Field(ge=0)

class OrderCreate(BaseModel):
    product_id: int
    quantity: int = Field(gt=0)
    customer_name: str