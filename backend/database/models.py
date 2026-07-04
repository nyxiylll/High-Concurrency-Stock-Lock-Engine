from sqlalchemy import Column, Integer, String, ForeignKey, DateTime ,text , BigInteger
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from .database import Base



class User(Base):
    __tablename__ = "users"

    user_id = Column(Integer,primary_key=True)
    first_name = Column(String,nullable=False) 
    last_name = Column(String,nullable=False) 
    email = Column(String,nullable=False)
    password = Column(String,nullable=False)
    balance = Column(BigInteger,nullable=True,server_default=text("0"))
    created_on = Column(DateTime(timezone=True),server_default=func.now())



#class Product(Base):
#    __tablename__ = "products"
#
#    id = Column(Integer, primary_key=True)
#    name = Column(String, nullable=False)
#    stock = Column(Integer, nullable=False)
#    reservations = relationship("Reservation", back_populates="product")
#
#
#class Reservation(Base):
#    __tablename__ = "reservations"
#
#    id = Column(Integer, primary_key=True)
#    user_id = Column(Integer, nullable=False)
#    product_id = Column(
#        Integer,
#        ForeignKey("products.id"),
#        nullable=False,
#    )
#    quantity = Column(Integer, nullable=False)
#    status = Column(String, nullable=False)
#    expires_at = Column(DateTime, nullable=False)
#    created_at = Column(DateTime, nullable=False)
#
#    product = relationship("Product", back_populates="reservations")
#