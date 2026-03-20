"""
order.py
========
Defines the Order SQLAlchemy ORM model that maps to the 'orders' table in the database.
"""

from sqlalchemy import Column, Integer, String, Float
from database import Base

class OrderModel(Base):
    """
    Order database model.
    Represents a delivery order with customer information, status, and location coordinates.
    """
    __tablename__ = "orders"

    # Primary key and auto-increment ID
    id = Column(Integer, primary_key=True, index=True)
    
    # Customer name for the order
    customer_name = Column(String)
    
    # Current status of the order (e.g., 'pending', 'in-transit', 'delivered')
    status = Column(String)
    
    # Delivery address
    address = Column(String)
    
    # Total amount for the order
    total_amount = Column(Float)
    
    # Latitude coordinate for the delivery location
    latitude = Column(Float)
    
    # Longitude coordinate for the delivery location
    longitude = Column(Float)