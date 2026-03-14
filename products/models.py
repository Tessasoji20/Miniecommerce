from sqlalchemy import create_engine,Column,Integer,String,Float,ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker


DATABASE_URL = "sqlite:///./ecommercee.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(
    bind=engine
)

Base = declarative_base()

# Create your models here.
class Product(Base):
    __tablename__ = 'products'
    id=Column(Integer, primary_key=True)
    name=Column(String,nullable=False)
    price=Column(Float)
    stock=Column(Integer)
    # name = models.CharField(max_length=100)
    # price = models.FloatField()
    # stock = models.IntegerField()

class Order(Base):
    __tablename__ = 'orders'
    id=Column(Integer, primary_key=True,index=True)
    product_id=Column(Integer, ForeignKey('products.id'))
    quantity=Column(Integer)
    customer_name=Column(String)
    total_price=Column(Float)
    # product_id=models.ForeignKey(Product,on_delete=models.CASCADE)
    # quantity = models.IntegerField()
    # customer_name = models.CharField(max_length=100)

Base.metadata.create_all(engine)
